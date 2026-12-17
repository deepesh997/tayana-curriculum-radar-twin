# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 4: Tracing, Logging, and Debugging Agentic Loops

This document outlines the test cases and validation criteria to verify that a trainee can locate, analyze, and repair agentic execution loops in n8n, monitor token counts, evaluate latency bottlenecks, and implement error recovery.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance and configured LLM credentials.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 3 and has a blank canvas.
*   **Pre-requisites:**
    *   Active internet connection.
    *   OpenAI or Anthropic credentials connected.
    *   Outbound access to mock server APIs (`httpstat.us`).

---

### 2. Test Cases

Below is the list of test cases to verify the Tracing and Debugging learning objectives.

#### Test Case 1: Verification of Status Badge and Trace Logging
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Confirm that n8n records execution runs and displays status badges in the execution panel.
*   **Steps:**
    1. Navigate to the **Executions** tab in n8n.
    2. Inspect the history list.
*   **Expected Result:** The history panel displays list items with green (Success) and red (Failed) circles reflecting the outcomes of past runs.
*   **Priority:** High

---

#### Test Case 2: Verification of ReAct Reasoning Trace
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Confirm that ReAct steps (Thought -> Action -> Observation) are visible in the agent details panel.
*   **Steps:**
    1. Click on a completed or failed AI Agent execution.
    2. Click on the **AI Agent** node.
    3. Select the **Logs** tab.
*   **Expected Result:** The logs contain sequential text blocks explicitly labeled with `Thought:`, `Action:`, and `Observation:` steps.
*   **Priority:** High

---

#### Test Case 3: Verification of Token Usage and Latency Tracking
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `TR-001`, `REQ-006`
*   **Description:** Locate prompt, completion, and latency metrics in the raw JSON payload.
*   **Steps:**
    1. Click on a completed AI Agent node execution.
    2. Switch to the **JSON** output view.
    3. Look for the `responseMetadata.tokenUsage` and `executionTime` properties.
*   **Expected Result:** The JSON data tree contains:
    *   `promptTokens` (Integer)
    *   `completionTokens` (Integer)
    *   `totalTokens` (Integer)
    *   `executionTime` (Integer milliseconds).
*   **Priority:** High

---

#### Test Case 4: Simulating Tool Failure and Loop Iteration Cap
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`, `TR-002`
*   **Description:** Verify that setting Max Iterations terminates a looping agent node when its tool fails.
*   **Steps:**
    1. Connect an HTTP Request tool targeting `https://httpstat.us/500`.
    2. Configure the agent Max Iterations to `3`.
    3. Run the workflow and send a query that triggers the tool.
    4. Confirm that the node fails.
*   **Expected Result:** The execution halts after exactly 3 loops. The node displays a red failure state indicating: `Max iterations reached (3/3)`.
*   **Priority:** High

---

#### Test Case 5: Validation of Error-Handling Guardrails
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Verify that adding error constraints to the prompt prevents redundant iterations.
*   **Steps:**
    1. Add the error-handling guardrail instructions to the System Message.
    2. Execute the workflow using the failing HTTP tool.
    3. Inspect the execution logs.
*   **Expected Result:** The workflow completes successfully (green status). The logs show the agent called the tool once, encountered the 500 error, read the guardrail constraint, aborted the loop, and outputted the custom error warning in iteration 1.
*   **Priority:** High
