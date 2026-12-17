# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 8: Single-Agent vs. Multi-Agent Systems (Step-by-Step Guide)

This step-by-step guide walks you through designing and orchestrating a multi-agent team on the n8n canvas. You will construct a sequential pipeline containing a specialized **Researcher Agent** equipped with a database search tool, configure a structured context handoff, and route the payload to a specialized **Editor Agent** to generate a polished final report.

---

### Step 1: Place the Trigger and Agent Nodes
1.  Open your n8n workspace editor and create a new workflow.
2.  Click **Add first node** and select **When Chat Message is received** trigger node.
3.  Add two **AI Agent** nodes under Advanced AI to the canvas:
    *   Rename the first agent node to: `Researcher_Agent`.
    *   Rename the second agent node to: `Editor_Agent`.
4.  Connect the output of the trigger node to the input of `Researcher_Agent`.
5.  Connect the output of `Researcher_Agent` to the input of `Editor_Agent`.

---

### Step 2: Configure the Researcher Agent (Node 1)
1.  On `Researcher_Agent`, attach your model node (e.g. OpenAI Chat Model). Set **Temperature** to `0.0`.
2.  On `Researcher_Agent`, click the **Tools** slot connector. Search for **HTTP Request** and snap it in as a tool.
3.  Double-click the **HTTP Request** tool node to configure:
    *   **Name:** `database_search_tool`
    *   **Method:** `GET`
    *   **URL:** `https://jsonplaceholder.typicode.com/posts/{{ $input.record_id }}`
    *   **Properties (JSON Schema):** Add a required property `record_id` (Type: Integer, Description: `The numeric database record ID to search, e.g. 1, 2, or 3.`).
    *   **Description:** `Use this tool ONLY to search the primary database for record logs using a record ID.`
4.  Double-click `Researcher_Agent`. In the **System Message** box, write:
    ```text
    You are a researcher assistant. Your sole job is to gather raw, factual data using the database_search_tool based on the user's request. 
    
    ## RULE:
    * Output ONLY the raw facts retrieved by the tool. Do not write a greeting, summary, or conversational response.
    ```
5.  Set the prompt input expression: `{{ $json.chatInput }}`.

---

### Step 3: Configure the Editor Agent (Node 2)
1.  On `Editor_Agent`, attach your model node. Set **Temperature** to `0.7` (higher temperature allows for creative writing and natural phrasing).
2.  Do NOT connect any tools to `Editor_Agent` (ensures zero tool-calling confusion).
3.  Double-click `Editor_Agent`. In the **System Message** box, write:
    ```text
    You are a professional editor and copywriter. Your job is to take raw research data and write a polished, friendly, and structured news update for the customer.
    
    ## RULES:
    * Rely ONLY on the provided raw research data. Do not make up facts.
    * Do not mention the tools or research process. Speak directly and politely to the customer.
    ```

---

### Step 4: Configure the Context Handoff Payload
Map the outputs from the trigger and the researcher into the editor's prompt:
1.  Double-click `Editor_Agent`.
2.  In the **Prompt / Input** configuration box, click the expression pin and paste this structured template:
    ```text
    Please write a newsletter update based on this information:
    
    * Customer's original request: {{ $('When Chat Message is received').item.json.chatInput }}
    * Raw database findings gathered by the Researcher: {{ $json.output }}
    ```
3.  Save the node.

---

### Step 5: Execute and Verify the Collaborative Run
1.  Open the Chat Message preview pane.
2.  Type: `"Look up database record 3 and write a newsletter update."`
3.  Click **Send**.
4.  Observe the execution path in n8n:
    *   **Researcher_Agent** runs first. It reads the query, calls `database_search_tool` passing `record_id: 3`, gathers the raw post details, and outputs the plain text facts.
    *   **Editor_Agent** runs next. It reads the mapped customer request and the raw facts passed from the researcher, and outputs a beautifully formatted, polite newsletter summary to the chat screen.
5.  Check n8n **Execution History** to verify separate latency and token logs for both nodes.
