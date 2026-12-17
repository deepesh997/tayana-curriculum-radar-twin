# Test Plan: N8N Hands-On Beginner Course
## Topic 7: Schedule Trigger

This document outlines the test cases and validation criteria to verify that a trainee can successfully use n8n to configure automatic time-based workflow execution using the Schedule Trigger node, covering daily intervals and custom cron expressions.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 7 Schedule Trigger Workflow` loaded, consisting of:
    *   Schedule Trigger -> Edit Fields (Log Execution).

---

### 2. Test Cases

Below is the list of test cases to verify the Schedule Trigger learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-004`, `REQ-006`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 7 Schedule Trigger Workflow` and save.
*   **Expected Result:** The workflow is saved in the database under the correct name.
*   **Priority:** High

---

#### Test Case 2: Simple Daily Schedule Verification
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the Schedule Trigger node has a rule configured to run daily at 9:00 AM.
*   **Steps:**
    1. Open the configuration of the Schedule Trigger node.
    2. Under the **Schedules** section, check for the Daily Rule parameters.
*   **Expected Result:** A schedule exists with parameters:
    *   Trigger Interval: `Days` or `Every Day`
    *   Days Interval: `1`
    *   Time: `09:00`
*   **Priority:** High

---

#### Test Case 3: Custom Cron Schedule Verification
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `REQ-003`
*   **Description:** Verify that the Schedule Trigger node has a custom schedule configured to run at 8:30 AM on weekdays using a cron expression.
*   **Steps:**
    1. Open the configuration of the Schedule Trigger node.
    2. Under the **Schedules** section, check for the Custom / Cron Rule parameters.
*   **Expected Result:** A schedule exists with parameters:
    *   Trigger Interval: `Custom (Cron Expression)` or `Custom`
    *   Cron Expression: `30 8 * * 1-5`
*   **Priority:** High

---

#### Test Case 4: Log Execution Node Configuration
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `REQ-005`
*   **Description:** Verify that the `Log Execution` node is correctly configured to set the executionTime field using a dynamic date/time expression.
*   **Steps:**
    1. Open the configuration of the `Log Execution` node (Edit Fields / Set node).
    2. Check the parameters under "Fields to Set".
    3. Verify that the field name is `executionTime` and the value expression contains `{{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }}` (or equivalent `$now` / `$dateTime` references).
*   **Expected Result:** The node has a String field named `executionTime` with value `{{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }}`.
*   **Priority:** High

---

#### Test Case 5: Manual Execution & Timestamp Resolution
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `REQ-005`
*   **Description:** Verify that the workflow runs successfully when triggered manually and resolves the execution timestamp.
*   **Steps:**
    1. Click the **Test workflow** button in the designer canvas.
    2. Inspect the output of the `Log Execution` node in JSON mode.
*   **Expected Result:** 
    *   All nodes display green success indicators.
    *   The output JSON displays `"executionTime": "[Current Date and Time formatted correctly]"` (e.g. `"2026-06-24 12:30:00"`).
*   **Priority:** High

---

#### Test Case 6: Workflow Activation
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that the workflow can be successfully activated for automatic background executions.
*   **Steps:**
    1. Toggle the workflow activation switch in the top-right corner to **Active** (On).
    2. Verify the status changes without error messages.
*   **Expected Result:** The workflow is active, indicating that the schedule triggers are loaded in n8n's background execution engine.
*   **Priority:** Medium
