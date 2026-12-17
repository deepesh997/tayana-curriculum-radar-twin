# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 3: Deep Dive into the n8n AI Agent Node & Core Components

This document outlines the test cases and validation criteria to verify that a trainee can successfully construct a multi-component agent, configure memory, model hyperparameters, external tools, and output parser schemas.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance and configured LLM credentials.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 & 2 and has a blank canvas.
*   **Pre-requisites:**
    *   Active internet connection for LLM handshakes.
    *   OpenAI or Anthropic credentials connected.

---

### 2. Test Cases

Below is the list of test cases to verify the Core Components learning objectives.

#### Test Case 1: Component Assembly and Link Mappings
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that all four sub-nodes can be attached to the parent AI Agent node on the canvas.
*   **Steps:**
    1. Create a new workflow and add an **AI Agent** node.
    2. Snap an **OpenAI Chat Model** sub-node into the Model slot.
    3. Snap a **Window Buffer Memory** sub-node into the Memory slot.
    4. Snap a **Calculator** sub-node into the Tools slot.
    5. Snap a **Structured Output Parser** sub-node into the Output Parser slot.
*   **Expected Result:** The canvas shows all four sub-nodes connected to their respective slot ports.
*   **Priority:** High

---

#### Test Case 2: Verification of Session Memory Persistence
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that variables in previous chat messages are successfully persisted and recalled.
*   **Steps:**
    1. Open the Chat Message preview pane.
    2. Input: `"My name is David."` and press Send.
    3. Verify response is received.
    4. Input: `"What is my name?"` and press Send.
*   **Expected Result:** The agent responds with your name ("David"), confirming the Window Buffer Memory successfully logged and returned the previous turns.
*   **Priority:** High

---

#### Test Case 3: Verification of Tool Execution Routing
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Confirm that the agent routes math calculations to the Calculator tool instead of using LLM generative math.
*   **Steps:**
    1. Open the Chat Message preview pane.
    2. Input: `"Calculate 24391 divided by 17."` and press Send.
    3. Open the execution history log for this run.
    4. Inspect the execution trail of the AI Agent node.
*   **Expected Result:** The execution logs show a tool call to the **Calculator** node with arguments `24391 / 17`, receiving the response payload `1434.76`.
*   **Priority:** High

---

#### Test Case 4: Verification of Max Iterations Loop Capping
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`, `TR-002`
*   **Description:** Verify that setting Max Iterations restricts runaway loops.
*   **Steps:**
    1. Open the AI Agent node settings.
    2. Change the **Max Iterations** value from `5` to `1`.
    3. Open the Chat Message preview pane.
    4. Input: `"Calculate 5 + 5."` and press Send.
*   **Expected Result:** The execution fails or outputs a truncated, unresolved message because the model required at least 2 iterations to call the tool and evaluate the response, but was stopped at iteration 1.
*   **Priority:** Medium

---

#### Test Case 5: Output Schema Validation and Type Coercion
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`, `TR-003`
*   **Description:** Verify that the output parses correctly into typed JSON fields.
*   **Steps:**
    1. Open the Chat Message preview pane.
    2. Input: `"I am David. Add 10 to 20."` and press Send.
    3. View the final JSON output object.
*   **Expected Result:** The output maps exactly to the defined keys:
    *   `resolved_math_value` contains the number `30` (typed as a Numeric float/int, not a string `"30"`).
    *   `calculation_steps` contains the string `"10 + 20"`.
    *   `user_feedback` contains `"Here are your results, David."`.
*   **Priority:** High
