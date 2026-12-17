# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 9: Agent Collaboration and Context Passing

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure parent-child sub-workflow triggers, map JSON arguments, capture return payloads, and design state machine transition logic.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance, configured LLM credentials, and access to workflow save operations.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 8 and has two blank canvases ready.
*   **Pre-requisites:**
    *   Active internet connection for LLM API handshakes.

---

### 2. Test Cases

Below is the list of test cases to verify the Agent Collaboration and Context Passing learning objectives.

#### Test Case 1: Sub-workflow Setup & URL Mapping
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Confirm that the child sub-workflow `Child_Account_Validator` is active and saved.
*   **Steps:**
    1. Navigate to the n8n dashboard and verify the list of workflows.
    2. Confirm `Child_Account_Validator` is listed and has an Execute Workflow Trigger node.
*   **Expected Result:** The child workflow is saved and has a unique workflow ID in the browser URL.
*   **Priority:** High

---

#### Test Case 2: Parent-Child Link Integration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the parent Execute Workflow node correctly targets the child workflow ID.
*   **Steps:**
    1. Open the `Parent_Account_Supervisor` workflow.
    2. Double-click the `account_validation_workflow` Execute Workflow node.
    3. Verify the **Workflow to Execute** property matches the target ID.
*   **Expected Result:** The link is established and validated.
*   **Priority:** High

---

#### Test Case 3: Argument Passing Schema Verification
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `TR-002`
*   **Description:** Confirm that the parent passes correct JSON variables to the child trigger.
*   **Steps:**
    1. Run a test execution. Check the inputs log of the `Child_Account_Validator` trigger.
*   **Expected Result:** The trigger input parameters contain the exact keys `account_id` (Integer) and `action_type` (String) matching the parent JSON arguments.
*   **Priority:** High

---

#### Test Case 4: Context Return and Observation Parsing
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`, `TR-002`
*   **Description:** Verify that the child's final node outputs are returned to the parent agent.
*   **Steps:**
    1. Click on the completed parent `account_validation_workflow` node.
    2. View the Output logs.
*   **Expected Result:** The output contains the child's result schema (`is_valid`, `risk_score`, `reason`), successfully mapped as a tool observation.
*   **Priority:** High

---

#### Test Case 5: State Machine Transition Logic
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `REQ-005`
*   **Description:** Validate state changes based on target database inputs.
*   **Steps:**
    1. Open Chat preview. Input: `"Check ID 999."` Confirm output `current_state` is `"Flagged"`.
    2. Input: `"Check ID 101."` Confirm output `current_state` is `"Resolved"`.
*   **Expected Result:** The state transition rules update the `current_state` property correctly.
*   **Priority:** High

---

#### Test Case 6: Child Execution Timeout Recovery
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`, `TR-003`
*   **Description:** Verify parent behavior when the sub-workflow run fails or exceeds timeout.
*   **Steps:**
    1. Set the child workflow trigger node to delay execution for `15000ms`.
    2. Trigger the parent query.
    3. Verify parent execution outcome.
*   **Expected Result:** The parent Execute Workflow node hits its `10000ms` timeout ceiling, aborts, returns an error observation, and the agent outputs `current_state: "Error"` without crashing the workflow.
*   **Priority:** Medium
