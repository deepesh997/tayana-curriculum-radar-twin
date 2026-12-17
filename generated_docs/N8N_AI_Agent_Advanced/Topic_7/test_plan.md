# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 7: Advanced Planning, Reasoning, and Self-Correction

This document outlines the test cases and validation criteria to verify that a trainee can successfully implement self-reflection loops, manage execution ceilings, build schema validators, and trace auto-correction states.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance and configured LLM credentials.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 6 and has a blank canvas.
*   **Pre-requisites:**
    *   Active internet connection for LLM API calls.

---

### 2. Test Cases

Below is the list of test cases to verify the Self-Correction learning objectives.

#### Test Case 1: Model Node Temperature Verification
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `TR-001`
*   **Description:** Confirm that the model node is tuned for zero randomness.
*   **Steps:**
    1. Double-click the Model sub-node attached to the AI Agent.
    2. Inspect the **Temperature** value field.
*   **Expected Result:** The Temperature parameter is set to exactly `0.0`.
*   **Priority:** High

---

#### Test Case 2: Validation Tool Schema Parsing
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `TR-002`
*   **Description:** Verify that the `schema_validator` tool is added with correct schema property constraints.
*   **Steps:**
    1. Double-click the `schema_validator` Code Tool node.
    2. Verify `draft_string` is configured as a String parameter and required is checked.
*   **Expected Result:** Parameter settings conform to type and require boundaries.
*   **Priority:** High

---

#### Test Case 3: JavaScript Validator Error Code Generation
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `TR-002`
*   **Description:** Confirm that the JavaScript tool code catches exceptions and returns verbose error messages.
*   **Steps:**
    1. Trigger the workflow, sending an input designed to pass invalid JSON syntax to the tool.
    2. Inspect the Code node observation output.
*   **Expected Result:** The code runs without crashing the n8n application thread. It outputs a descriptive error string containing `Validation Failed: Invalid JSON syntax. Error details: ...`.
*   **Priority:** High

---

#### Test Case 4: Execution Iterations Capping
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Confirm that the agent stops looping if validation continues to fail.
*   **Steps:**
    1. Configure the `schema_validator` to always return `"Validation Failed: Hardcoded failure."`
    2. Open the Chat message preview and send a query.
    3. Verify n8n execution history logs.
*   **Expected Result:** The agent executes exactly 4 reasoning loops (Max Iterations), then halts execution and outputs a failure state.
*   **Priority:** High

---

#### Test Case 5: Reflection Auto-Correction Success
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-001`, `REQ-003`, `REQ-006`
*   **Description:** Verify that a draft containing syntax errors is corrected and outputted.
*   **Steps:**
    1. Open Chat Message preview pane.
    2. Input: `"Summarize order 102. Price is 500."`
    3. Execute the workflow.
    4. View the final parsed JSON output.
*   **Expected Result:**
    *   The `reflection_loops` count is `2`.
    *   The `validation_status` is `"Passed"`.
    *   The `json_data` string is valid parsed JSON containing `"order_id"` and `"price"`.
*   **Priority:** High

---

#### Test Case 6: Exit Safe Guard Handling
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Validate that the agent exits gracefully if correction thresholds are exceeded.
*   **Steps:**
    1. Set Chat Input to: `"Generate an order. Do not include order_id or price."`
    2. Run execution.
    3. View the final output.
*   **Expected Result:** The agent attempts validation, fails, exhausts its loop iterations, and exits outputting a final payload with `validation_status: "Failed"`.
*   **Priority:** Medium
