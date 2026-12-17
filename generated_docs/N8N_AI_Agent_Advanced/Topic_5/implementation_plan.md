# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 5: Managing Agent State with Advanced Memory Systems (Step-by-Step Guide)

This step-by-step guide walks you through implementing and testing persistent state memory for n8n AI Agents. You will build a chat workflow, isolate conversations using dynamic Session IDs, test session boundaries, and upgrade the workflow by connecting a database-backed PostgreSQL Chat Memory node to store logs permanently.

---

### Step 1: Setup a Blank Chat Canvas & Parent Agent
1.  Open your n8n workspace editor and create a new workflow.
2.  Click **Add first node** and select **When Chat Message is received** trigger node.
3.  Add the **AI Agent** node under Advanced AI and connect the trigger.
4.  Attach your LLM provider model node (e.g. OpenAI Chat Model). Set **Temperature** to `0.0`.
5.  Double-click the **AI Agent** node and write a simple System Prompt:
    ```text
    You are a profile manager assistant. Your job is to remember user preferences (such as names, favorite colors, or hobbies) and refer to them in conversation.
    ```

---

### Step 2: Implement Ephemeral Session Isolation (Window Buffer)
First, configure a temporary local cache memory to test session segmentation:
1.  On the **AI Agent** node block, locate the **Memory** slot.
2.  Click the slot connector, search for **Window Buffer Memory**, and snap it into place.
3.  Double-click the **Window Buffer Memory** node to configure:
    *   **Session ID:** Click the expression pin and map the trigger's session variable:
        `{{ $json.sessionId }}`
    *   **Context Window (Messages):** Set to `3`.

---

### Step 3: Test Session Separation
Verify that users cannot see or access each other's dialogue history:
1.  Click **Listen for test event** on the trigger node to open the Chat preview panel.
2.  In the preview panel parameters (top right settings cog of chat), set **Session ID** to `user_alice_101`.
3.  Type: `"My favorite color is emerald green."` and click send.
4.  Once the response completes, click **Listen for test event** again.
5.  In the chat settings cog, change the **Session ID** to `user_bob_202`.
6.  Type: `"What is my favorite color?"` and click send.
    *   *Result Verification:* The agent should respond that it does not know your favorite color. This confirms that Bob's session has zero access to Alice's memory data.
7.  Change the **Session ID** back to `user_alice_101`.
8.  Type: `"What is my favorite color?"` and click send.
    *   *Result Verification:* The agent should answer "emerald green", proving Alice's memory is active and isolated.

---

### Step 4: Upgrade to Persistent Storage (PostgreSQL Chat Memory)
Ensure chat history survives n8n restarts by migrating to a PostgreSQL database:
1.  Select the **Window Buffer Memory** node on the canvas and delete it.
2.  On the **AI Agent** node, click the **Memory** slot connector.
3.  Search for **Postgres Chat Memory** and place it on the canvas, docking it into the memory port.
4.  Double-click the **Postgres Chat Memory** node to configure:
    *   **Credential Device:** Click Create New Credential. Enter your PostgreSQL connection settings (Host, Database Name, User, Password, Port). Save credentials.
    *   **Session ID:** Set to the dynamic expression: `{{ $json.sessionId }}`
    *   **Table Name:** Type `n8n_chat_history`.
    *   *Note: n8n will automatically create this table in your PostgreSQL database upon the first execution if it does not already exist.*

---

### Step 5: Test and Verify Persistent Database Writes
Confirm that database table inserts are executed:
1.  Open the Chat preview pane. Set **Session ID** to `user_compliance_99`.
2.  Type: `"System test: Requesting connection confirmation."` and click send.
3.  Once completed, open your PostgreSQL database client (or add a temporary n8n Postgres query node to the canvas) and run the following SQL command:
    ```sql
    SELECT * FROM n8n_chat_history WHERE session_id = 'user_compliance_99' ORDER BY id ASC;
    ```
4.  Verify that the database query returns exactly two rows:
    *   **Row 1:** The user message (`"System test: Requesting connection..."`) with role `user`.
    *   **Row 2:** The agent's generated response with role `assistant` or `bot`.
    *   Verify that both rows share the same `session_id` string `"user_compliance_99"`.
