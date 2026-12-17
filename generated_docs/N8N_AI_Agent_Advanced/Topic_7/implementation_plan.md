# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 7: Advanced Planning, Reasoning, and Self-Correction (Step-by-Step Guide)

This step-by-step guide walks you through building an AI Agent that audits and self-corrects its own outputs on the n8n canvas. You will construct a custom JavaScript validation tool, configure a self-reflection prompt envelope, tune iteration ceilings, and test the agent's ability to intercept syntax errors and output verified JSON schemas.

---

### Step 1: Initialize Workflow & Connect Core Nodes
1.  Open your n8n workspace editor and create a new workflow.
2.  Click **Add first node** and select **When Chat Message is received** trigger node.
3.  Add an **AI Agent** node and connect the trigger.
4.  Attach your LLM model node (e.g. OpenAI Chat Model). Set **Temperature** to `0.0`.
5.  Double-click the **AI Agent** node:
    *   In the settings tab, set the **Max Iterations** ceiling to exactly `4`.

---

### Step 2: Build the JavaScript Schema Validator Tool
Create a tool that audits JSON syntax and checks for required keys:
1.  On the **AI Agent** node block, click the **Tools** slot connector.
2.  Search for **Code Tool** and snap it into the canvas.
3.  Double-click the **Code Tool** sub-node to configure:
    *   **Name:** `schema_validator`
    *   **Description:** `Use this tool to validate that your generated draft text is a valid JSON block containing required keys 'order_id' and 'price'.`
4.  Configure the **Properties (JSON Schema)**:
    *   Click **Add Property**:
        *   **Key:** `draft_string`
        *   **Type:** String
        *   **Description:** `The raw JSON string you want to validate.`
        *   **Required:** Enabled (checked).
5.  In the **Code** editor, write the validation logic using a `try-catch` block:
    ```javascript
    try {
        // Attempt to parse the JSON string
        const parsed = JSON.parse($input.draft_string);
        
        // Verify key properties exist
        if (!parsed.order_id || !parsed.price) {
            return "Validation Failed: Missing required keys 'order_id' or 'price'.";
        }
        
        return "Validation Passed: JSON is valid and complete.";
    } catch (err) {
        // Return details of syntax errors
        return `Validation Failed: Invalid JSON syntax. Error details: ${err.message}. Ensure all keys and strings are wrapped in double quotes.`;
    }
    ```

---

### Step 3: Attach the Structured Output Parser
Ensure n8n formats the final response payload structure:
1.  On the **AI Agent** node block, locate the **Output Parser** slot connector.
2.  Click the slot connector, search for **Structured Output Parser**, and add it.
3.  Double-click the **Structured Output Parser** node and add these three properties:
    *   **Property 1:**
        *   **Key:** `json_data`
        *   **Type:** String
        *   **Description:** `The validated JSON string containing order_id and price.`
    *   **Property 2:**
        *   **Key:** `reflection_loops`
        *   **Type:** Number
        *   **Description:** `The count of times you called the schema_validator tool.`
    *   **Property 3:**
        *   **Key:** `validation_status`
        *   **Type:** String
        *   **Description:** `Set to 'Passed' if the validator returned success. Otherwise set to 'Failed'.`

---

### Step 4: Write the Self-Reflection System Prompt
1.  Double-click the **AI Agent** node.
2.  In the **System Message** configuration box, write the following instructions:
    ```text
    You are a data processing assistant. Your job is to summarize order details into a clean JSON string containing keys 'order_id' and 'price'.
    
    ## OPERATIONAL STEPS:
    1. First, generate a draft JSON string based on the user's order details.
    2. Before outputting your answer, call the schema_validator tool passing your draft JSON.
    3. If the tool outputs "Validation Failed", read the error details, write a critique identifying the error, correct your JSON draft, and validate it again.
    4. Once the validator outputs "Validation Passed" (or you run out of iterations), generate your final output matching the parser schema.
    ```
3.  Set the prompt input expression: `{{ $json.chatInput }}`.

---

### Step 5: Execute and Verify Self-Correction Logs
Verify that the agent audits and corrects its own outputs:
1.  Open the Chat Message preview pane.
2.  Type: `"Write a summary for order 102. The customer purchased a phone. The price is 500."`
3.  Click **Send**.
4.  Open n8n **Execution History** and inspect the AI Agent's ReAct logs:
    *   **Thought 1:** The agent drafts a basic JSON block (often outputting `{ order_id: 102, price: 500 }` which lacks double quotes, making it invalid JSON syntax).
    *   **Action 1:** Calls `schema_validator` passing the draft.
    *   **Observation 1:** Returns `"Validation Failed: Invalid JSON syntax..."`
    *   **Thought 2:** Reads the failure details: *"Critique: The draft uses invalid unquoted keys. I must rewrite it with double quotes."*
    *   **Action 2:** Calls `schema_validator` passing the corrected string: `"{ \"order_id\": 102, \"price\": 500 }"`
    *   **Observation 2:** Returns `"Validation Passed: JSON is valid..."`
    *   **Thought 3:** *"Validation passed. I will generate my final response."*
5.  Verify the final parsed output payload:
    ```json
    {
      "json_data": "{\"order_id\":102,\"price\":500}",
      "reflection_loops": 2,
      "validation_status": "Passed"
    }
    ```
