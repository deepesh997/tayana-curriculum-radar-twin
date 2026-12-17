# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 1: Setting Up the n8n Advanced AI Agent Environment (Step-by-Step Guide)

This step-by-step guide walks you through setting up your n8n workflow environment, acquiring LLM provider credentials, linking credentials securely in n8n, assembling the AI Agent node structure on the canvas, and running a test execution to verify model outputs.

---

### Step 1: Access Your n8n Instance
Ensure you have an active n8n editor workspace running:
1.  **For n8n Cloud:** Log into your dashboard (`https://n8n.cloud/`) and open your active instance.
2.  **For Local Self-Hosted:** Open a terminal and run `n8n start` (or start your Docker container). Open your browser and navigate to `http://localhost:5678`.
3.  Click **Create a Workflow** to open a fresh, blank canvas.

---

### Step 2: Retrieve Your API Key from OpenAI or Anthropic
To connect n8n to an LLM, you must gather API keys from your provider console:
1.  **OpenAI Setup:**
    *   Navigate to the **OpenAI API Platform** (`https://platform.openai.com/`).
    *   Sign in and click **API Keys** in the left sidebar menu.
    *   Click **Create new secret key**, name it `n8n_agent_sandbox`, and copy the generated key string (e.g., `sk-proj-...`).
2.  **Anthropic Setup (Alternative):**
    *   Navigate to the **Anthropic Console** (`https://console.anthropic.com/`).
    *   Click **API Keys**, create a new key named `n8n_agent_sandbox`, and copy the token value (e.g., `sk-ant-...`).

---

### Step 3: Create Secure LLM Credentials in n8n
Save your API key inside n8n's credential manager:
1.  In the n8n sidebar menu, click on **Credentials**.
2.  Click **Add Credential** in the top right.
3.  Search for the provider you selected:
    *   For OpenAI, select **OpenAI API**.
    *   For Anthropic, select **Anthropic API**.
4.  Click **Create**.
5.  In the credential settings panel:
    *   Paste your copied key string into the **ApiKey** field.
6.  Click **Save** (and then close the panel). The credential state should show a green checkmark or "Saved" state.

---

### Step 4: Assemble Node Components on the Canvas
Drag and drop the necessary nodes to build the agent structure:
1.  Click **Add first node** (or the **+** icon on the canvas).
2.  Search for **When Chat Message is received** (the standard chat trigger node) and add it.
3.  Search for **Advanced AI** in the node panel, select **AI Agent**, and place it on the canvas.
4.  Drag a connection line from the **When Chat Message is received** node output to the input side of the **AI Agent** node.
5.  On the **AI Agent** node block, locate the sub-node slots:
    *   Click the **Model** slot connector, search for your provider model (e.g., **OpenAI Chat Model** or **Anthropic Chat Model**), and click to snap it into the canvas.

---

### Step 5: Configure Model Hyperparameters
Set up the model settings to enforce predictable, logic-based responses:
1.  Double-click the **OpenAI Chat Model** (or Anthropic Chat Model) sub-node.
2.  Configure the settings panel:
    *   **Credential Device:** Select the OpenAI/Anthropic credential you saved in Step 3.
    *   **Model:** Select `gpt-4o` (or `claude-3-5-sonnet` if using Anthropic) from the dropdown list.
    *   **Temperature:** Set the slider or value input to `0.0` (to ensure logical, rule-abiding reasoning).
    *   **Max Tokens:** Set to `500` (to limit excessive generation costs during initial testing).
3.  Click back to return to the main canvas.

---

### Step 6: Execute the Workflow & Audit the Debugger Logs
Test the execution cycle:
1.  In the top right of the canvas editor, click **Test step** on the trigger or **Listen for test event**.
2.  A chat preview pane will slide open. Type a simple prompt: `"Hello, please introduce yourself in exactly one sentence."`
3.  Click **Send**.
4.  Wait for the execution to complete. When successful, the **AI Agent** node will display a green checkmark.
5.  Click on the **AI Agent** node to view the output panel:
    *   Verify the output text answers your prompt.
    *   Switch to the **Execution Details** or **JSON** tab to inspect the raw API exchange, validating the input and output tokens consumed.
