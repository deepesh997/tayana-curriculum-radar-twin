# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 3: Deep Dive into the n8n AI Agent Node & Core Components (Step-by-Step Guide)

This step-by-step guide walks you through building a multi-component AI Agent on the n8n canvas. You will construct an agent utilizing all four core sub-node input slots: attaching a Model node, a Window Buffer Memory node, a Calculator Tool node, and a Structured Output Parser node. Finally, you will test and verify the agent's memory and tool-calling capabilities in a multi-turn execution run.

---

### Step 1: Initialize Workflow Trigger & Parent Agent Node
1.  Open your n8n workspace editor and create a new workflow.
2.  Click **Add first node** and select **When Chat Message is received** trigger node.
3.  Add the **AI Agent** node under Advanced AI and position it on the canvas.
4.  Connect the output of the trigger node to the input of the **AI Agent** node.
5.  Double-click the **AI Agent** node:
    *   Set the **Max Iterations** property in the settings to `5` (to prevent runaway loop costs).

---

### Step 2: Attach and Tune the LLM Model Node
1.  On the **AI Agent** node block, locate the **Model** slot port.
2.  Click the slot connector, search for your provider (e.g. **OpenAI Chat Model**), and add it to the canvas.
3.  Double-click the **OpenAI Chat Model** node to configure:
    *   Select your API credentials.
    *   Set **Model** to `gpt-4o`.
    *   Set **Temperature** to `0.0` (critical for accurate math tool calling).
    *   Set **Max Tokens** to `1000`.

---

### Step 3: Snap in the Window Buffer Memory Node
Give your agent the ability to recall previous messages:
1.  On the **AI Agent** node block, locate the **Memory** slot port.
2.  Click the slot connector, search for **Window Buffer Memory**, and snap it into place.
3.  Double-click the **Window Buffer Memory** node to configure:
    *   Set **Session ID:** `{{ $json.sessionId }}` (to isolate conversations between users).
    *   Set **Context Window (Messages):** `5` (this creates a sliding window of the last 5 messages).

---

### Step 4: Snap in the Calculator Tool Node
Expose mathematical actions to the agent:
1.  On the **AI Agent** node block, locate the **Tools** slot port.
2.  Click the slot connector, search for **Calculator**, and connect it. No additional configuration is required on the Calculator sub-node.

---

### Step 5: Attach the Structured Output Parser
Enforce structured JSON output formatting:
1.  On the **AI Agent** node block, locate the **Output Parser** slot port.
2.  Click the slot connector, search for **Structured Output Parser**, and add it.
3.  Double-click the **Structured Output Parser** node and add these three schema properties:
    *   **Property 1:**
        *   **Key:** `resolved_math_value`
        *   **Type:** Number
        *   **Description:** `The final calculated number. Must be a float or integer.`
    *   **Property 2:**
        *   **Key:** `calculation_steps`
        *   **Type:** String
        *   **Description:** `Briefly describe the calculations performed (e.g., "15 - 3 + 5").`
    *   **Property 3:**
        *   **Key:** `user_feedback`
        *   **Type:** String
        *   **Description:** `A short, friendly sentence addressing the user by their name (e.g., "Here are your apples, John.").`

---

### Step 6: Write the System Prompt Instructions
1.  Double-click the **AI Agent** node.
2.  In the **System Message** configuration box, write the following instructions:
    ```text
    You are a math-capable customer assistant.
    
    ## OPERATIONAL DIRECTIVES:
    * If the user's message contains a math problem, you MUST use the Calculator tool to solve it. Do not attempt mental math.
    * Pay attention to the memory context. Always address the user by their name if they shared it previously.
    * Answer the query and output only the values matching the JSON schema.
    ```
3.  Verify the prompt input maps to the trigger: `{{ $json.chatInput }}`.

---

### Step 7: Test Multi-Turn Memory & Tool Use
Verify memory and tools in the chat preview panel:
1.  Click **Test Step** or **Listen for test event** on the trigger node.
2.  **Turn 1:** In the chat box, type: `"Hi, my name is John. I have 15 apples."` and click send.
    *   *Result:* The agent should register your name and respond.
3.  **Turn 2:** In the chat box, type: `"I give 3 apples to Sarah and buy 5 more. How many do I have left?"` and click send.
    *   *Verification:*
        *   Watch the execution details. You should see the agent trigger the **Calculator Tool** to evaluate the equation.
        *   The final output should print as structured JSON:
            ```json
            {
              "resolved_math_value": 17,
              "calculation_steps": "15 - 3 + 5",
              "user_feedback": "Here are your apples, John."
            }
            ```
        *   Note that the agent successfully retrieved the user's name ("John") and the initial number of apples ("15") from memory.
