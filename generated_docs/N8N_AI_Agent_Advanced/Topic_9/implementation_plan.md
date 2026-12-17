# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 9: Agent Collaboration and Context Passing (Step-by-Step Guide)

This step-by-step guide walks you through building a hierarchical parent-child agent system on the n8n canvas. You will construct a separate **Child Sub-workflow** that validates customer accounts, connect it to a parent **Supervisor Agent** node using n8n's **Execute Workflow** node, define input parameters, manage a state machine (tracking logical states), and test the coordinate loop.

---

### Step 1: Design and Save the Child Sub-workflow
First, build the sub-workflow that performs the account validation logic:
1.  Open your n8n workspace and click **Create new workflow**.
2.  Rename the workflow (double-click title in top left): `Child_Account_Validator`.
3.  Click **Add first node** and search for **Execute Workflow Trigger** (the entry trigger node).
4.  Add an **IF** node, connecting it to the trigger. Configure the condition:
    *   **Value 1:** `{{ $json.account_id }}` (dynamic expression pulling the passed parameter).
    *   **Operator:** `Equal`
    *   **Value 2:** `999` *(This ID simulates a high-risk flagged profile)*
5.  Add two **Set** (or Edit Fields) nodes for the branches:
    *   **True Branch Node:** Rename to `Return_Flagged_Status`. Add fields:
        *   `is_valid` (Boolean): `false`
        *   `risk_score` (Number): `95`
        *   `reason` (String): `"Suspicious payment activity on account 999."`
    *   **False Branch Node:** Rename to `Return_Verified_Status`. Add fields:
        *   `is_valid` (Boolean): `true`
        *   `risk_score` (Number): `10`
        *   `reason` (String): `"Account is active and verified."`
6.  Connect both Set nodes to a final **Respond to Webhook** (or leave it as output outputs if synchronous).
7.  Click **Save** in the top right. Copy the **Workflow ID** from the browser address bar (e.g. the string at the end of the URL: `http://localhost:5678/workflow/w1a2b3c4d5` -> `w1a2b3c4d5`).

---

### Step 2: Initialize the Parent Supervisor Canvas
1.  Create a second blank workflow. Rename it to: `Parent_Account_Supervisor`.
2.  Add **When Chat Message is received** trigger node.
3.  Add the **AI Agent** node under Advanced AI and connect the trigger.
4.  Attach your LLM model node (e.g. OpenAI Chat Model) to the agent. Set **Temperature** to `0.0`.

---

### Step 3: Configure the Execute Workflow Tool
Connect the child sub-workflow as an active tool inside the supervisor:
1.  On the **AI Agent** node, click the **Tools** slot connector.
2.  Search for **Execute Workflow** and snap it in.
3.  Double-click the **Execute Workflow** tool node to configure:
    *   **Name:** `account_validation_workflow`
    *   **Description:** `Use this tool to validate customer accounts and retrieve risk scores. You must pass a JSON block containing account_id and action_type.`
    *   **Properties (JSON Schema):** Add two required properties:
        *   `account_id` (Type: Integer, Description: `The numeric client account ID.`)
        *   `action_type` (Type: String, Description: `Set to 'Audit' or 'Verify'.`)
    *   **Workflow to Execute:** Choose **Select from list** and search for `Child_Account_Validator` (or select **By ID** and paste `w1a2b3c4d5`).

---

### Step 4: Attach the Output Parser Schema
1.  On the **AI Agent** node, click the **Output Parser** slot connector.
2.  Search for **Structured Output Parser** and snap it in.
3.  Double-click the **Structured Output Parser** node and add these properties:
    *   **Property 1:**
        *   **Key:** `current_state`
        *   **Type:** String
        *   **Description:** `Transition states: New, Verifying, Flagged, or Resolved.`
    *   **Property 2:**
        *   **Key:** `validator_output`
        *   **Type:** String
        *   **Description:** `The raw JSON string returned by the validation tool.`
    *   **Property 3:**
        *   **Key:** `user_message`
        *   **Type:** String
        *   **Description:** `Final explanation addressing the user (e.g., warning if flagged, or confirming if verified).`

---

### Step 5: Write the State-Machine System Prompt
1.  Double-click the **AI Agent** node.
2.  In the **System Message** box, write:
    ```text
    You are an account supervisor coordinator. Your job is to audit client accounts.
    
    ## STATE TRANSITION LOGIC:
    * All queries start in state "New".
    * When you receive an account_id, update state to "Verifying" and invoke account_validation_workflow passing the account_id and set action_type to "Verify".
    * Read the tool's JSON observations:
      * If is_valid is false and risk_score > 70, transition state to "Flagged".
      * If is_valid is true and risk_score <= 10, transition state to "Resolved".
    * Output the details matching the parser schema. Do not answer questions outside account checks.
    ```
3.  Set prompt input expression: `{{ $json.chatInput }}`.

---

### Step 6: Test Hierarchical Execution
Verify state changes and child triggers:
1.  Open the Chat Message preview pane.
2.  **Test Run 1 (Flagged State):** Type: `"Check account status for ID 999."` and send.
    *   *Observation:*
        *   Watch the execution details. n8n will run the **Execute Workflow** node.
        *   You can open the run history for `Child_Account_Validator` to confirm it executed the True branch.
        *   The supervisor output should print as:
            ```json
            {
              "current_state": "Flagged",
              "validator_output": "{\"is_valid\":false,\"risk_score\":95,\"reason\":\"Suspicious payment...\"}",
              "user_message": "Warning: Account 999 has been FLAGGED due to high risk scores."
            }
            ```
3.  **Test Run 2 (Resolved State):** Type: `"Check account status for ID 101."` and send.
    *   *Observation:* Confirm the child executes the False branch, the supervisor transitions state to `"Resolved"`, and returns the active confirmation message.
