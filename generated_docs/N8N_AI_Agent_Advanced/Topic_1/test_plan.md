# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 1: Setting Up the n8n Advanced AI Agent Environment

This document outlines the test cases and validation criteria to verify that a trainee can successfully access n8n, configure LLM provider API credentials, assemble the AI Agent node components on the canvas, configure hyperparameters, execute a chat run, and audit execution logs.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance (local, server, or cloud) and developer console access to OpenAI or Anthropic API platforms.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has logged into their n8n workspace, has access to a blank workflow canvas, and has active LLM API credentials on hand.
*   **Pre-requisites:**
    *   Active internet connection to perform external LLM API handshakes.
    *   LLM account with a positive credit balance.

---

### 2. Test Cases

Below is the list of test cases to verify the Environment Setup learning objectives.

#### Test Case 1: Configure and Verify Model API Credentials
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-002`, `TR-001`
*   **Description:** Enter and validate OpenAI or Anthropic API credentials in n8n.
*   **Steps:**
    1. Navigate to the **Credentials** page in the n8n sidebar.
    2. Click **Add Credential** and search for **OpenAI API** or **Anthropic API**.
    3. Paste your active developer API key into the **ApiKey** input field.
    4. Click **Save**.
    5. View the credential card in the list.
*   **Expected Result:** The credential card saves successfully with a green status indication.
*   **Priority:** High

---

#### Test Case 2: Assemble and Connect AI Agent Node on Canvas
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that the chat trigger, AI Agent node, and Chat Model sub-node connect successfully on the canvas.
*   **Steps:**
    1. Open a blank workflow editor.
    2. Drag the **When Chat Message is received** trigger node onto the canvas.
    3. Drag the **AI Agent** node onto the canvas and connect the trigger output to the agent input.
    4. Drag the matching Chat Model sub-node (e.g. **OpenAI Chat Model**) and connect it to the **Model** slot input of the **AI Agent** node.
*   **Expected Result:** All three nodes are visually mapped, with the sub-node successfully docked into the Model slot of the agent container node.
*   **Priority:** High

---

#### Test Case 3: Configure Hyperparameters and Limit Output
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Confirm that model settings (Temperature, Model selection, Max Tokens) can be specified.
*   **Steps:**
    1. Double-click the connected **OpenAI Chat Model** or **Anthropic Chat Model** sub-node.
    2. In the configuration panel:
        * Select a specific model version (e.g., `gpt-4o`).
        * Set the **Temperature** parameter to exactly `0.0`.
        * Set the **Max Tokens** parameter to `500`.
    3. Click out to save changes.
*   **Expected Result:** The node panel updates and persists settings without throwing layout or input validation errors.
*   **Priority:** High

---

#### Test Case 4: Execute Basic Chat Interface and Verify Output
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`, `REQ-006`
*   **Description:** Test the execution loop by sending a test prompt and checking the text response.
*   **Steps:**
    1. Click the **Listen for test event** or **Test step** trigger button to open the chat window.
    2. Input prompt: `"What is the capital of France?"`
    3. Click the send icon.
    4. Verify that the workflow runs and outputs the response.
*   **Expected Result:** The workflow runs successfully. The AI Agent node displays a green success status checkmark, and output contains a text response indicating "Paris".
*   **Priority:** High

---

#### Test Case 5: Audit Token Usage Logs
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `TR-003`
*   **Description:** Inspect execution metadata to confirm that input/output token metrics are logged.
*   **Steps:**
    1. Click on the completed **AI Agent** node from the execution screen.
    2. Expand the **JSON** output view or select the **Execution Details** panel.
    3. Look for the `usage` or token metadata block.
*   **Expected Result:** The logs contain distinct fields showing `prompt_tokens` (input), `completion_tokens` (output), and `total_tokens` matching the execution cost footprint.
*   **Priority:** Medium
