# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 4: Tracing, Logging, and Debugging Agentic Loops (Step-by-Step Guide)

This step-by-step guide walks you through diagnosing, auditing, and repairing a broken agentic loop on the n8n canvas. You will construct an agent with a tool that deliberately returns a server error, trace its reasoning loops in the execution history, inspect raw JSON token metadata, and write error-handling guardrails to resolve runaway loops.

---

### Step 1: Create a Workflow with a Failing Tool
Simulate an external API tool failure:
1.  Open your n8n workspace editor and create a new workflow.
2.  Click **Add first node** and select **When Chat Message is received** trigger node.
3.  Add an **AI Agent** node and connect the trigger.
4.  On the **AI Agent** node, connect your Model node (e.g. OpenAI Chat Model). Set **Temperature** to `0.0`.
5.  On the **AI Agent** node, locate the **Tools** slot. Click the slot connector, search for **HTTP Request**, and add it. This node acts as a custom HTTP tool wrapper.
6.  Double-click the **HTTP Request** tool node to configure:
    *   **Name:** `server_query_tool`
    *   **Method:** `GET`
    *   **URL:** `https://httpstat.us/500` *(This mock URL deliberately returns an HTTP 500 Internal Server Error)*
    *   **Description:** `Use this tool to retrieve records and status info from the primary server database.`

---

### Step 2: Configure Loop Limits & Initial Prompt
1.  Double-click the **AI Agent** node.
2.  In the settings panel, set the **Max Iterations** property to exactly `3`.
3.  In the **System Message** text box, paste the following baseline prompt (which lacks error handling):
    ```text
    You are a technical search assistant. Your job is to fetch record details from the server database using your tool.
    ```
4.  In the prompt input box, map the chat input: `{{ $json.chatInput }}`.

---

### Step 3: Run the Test and Trigger the Loop Crash
1.  Open the Chat Message preview pane.
2.  Type: `"Get my account status from the server."` and click send.
3.  The workflow execution will fail. The **AI Agent** node will turn red, displaying: `Max iterations reached (3/3) without generating a response.`

---

### Step 4: Audit the Execution History and ReAct Logs
Inspect the details of the crash:
1.  Click on the **Executions** tab in the left sidebar menu to view your run history.
2.  Click on the failed execution (marked with a red circle).
3.  Double-click the red **AI Agent** node on the canvas to open the details view.
4.  Click on the **Logs** tab. Trace the steps:
    *   **Thought 1:** `"I need to get account status. I will use server_query_tool."`
    *   **Action 1:** `server_query_tool {}`
    *   **Observation 1:** `Error: 500 Internal Server Error.`
    *   **Thought 2:** `"The server query failed. I will try calling server_query_tool again to retrieve status."`
    *   **Action 2:** `server_query_tool {}`
    *   Notice how the agent gets stuck in a loop, repeatedly calling the broken tool until it hits the Max Iterations limit of 3.

---

### Step 5: Inspect Raw JSON Telemetry and Token Costs
1.  In the node details panel, click on the **JSON** tab (or click **View JSON**).
2.  Scroll down to locate the `responseMetadata.tokenUsage` block.
3.  Notice how the `promptTokens` count grew with each iteration because the entire history was re-sent in every loop.
4.  Examine the `executionTime` field to see the total latency (in milliseconds) of the model's loops.

---

### Step 6: Fix the Prompt with Error Guardrails
Update the instructions to handle tool failures:
1.  Double-click the **AI Agent** node.
2.  Modify the **System Message** to add this error-handling block:
    ```text
    You are a technical search assistant. Your job is to fetch record details from the server database using your tool.
    
    ## ERROR HANDLING GUARDRAILS:
    * If a tool returns an error status code (such as a 500 Internal Server Error), you must NOT call that tool again.
    * Stop iterations immediately, report to the user that the server is currently experiencing downtime, and suggest checking back later.
    ```
3.  Save the node.

---

### Step 7: Run Validation and Verify Successful Termination
1.  Open the Chat Message preview pane again.
2.  Type: `"Get my account status from the server."` and click send.
3.  The workflow execution should now complete successfully (green checkmark).
4.  Double-click the **AI Agent** node and check the logs:
    *   Verify that the agent called `server_query_tool` once, received the `500` error, read the new prompt guardrail, and immediately aborted the loop to output the clean error response to the user in iteration 1.
    *   Verify in the JSON tab that token usage and latency are significantly reduced compared to the crashed run.
