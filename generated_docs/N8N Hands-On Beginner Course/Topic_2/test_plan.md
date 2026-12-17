# Test Plan: N8N Hands-On Beginner Course
## Topic 2: Understanding Workflow Execution & Debugging Basics

This document outlines the test cases and validation criteria to verify that a trainee can successfully analyze inputs/outputs, handle node errors, perform single-step executions, and review historical logs.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 2 Debugging Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Set) -> HTTP Request (configured with an invalid URL).

---

### 2. Test Cases

Below is the list of test cases to verify the debugging and execution objectives.

#### Test Case 1: Workflow Cloning & Creation
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify the trainee duplicates the first workflow and names it correctly.
*   **Steps:**
    1. Open `My First N8N Workflow`.
    2. Click the three dots menu -> select **Duplicate**.
    3. Rename to `Topic 2 Debugging Workflow` and save.
*   **Expected Result:** The duplicated workflow is successfully created and loaded into the canvas editor.
*   **Priority:** High

---

#### Test Case 2: Simulating and Visualizing Errors
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `REQ-003`
*   **Description:** Run the workflow with an invalid URL and verify n8n marks the node as failed.
*   **Steps:**
    1. Configure the HTTP Request node URL to `https://this-domain-does-not-exist-12345.com`.
    2. Click the orange **Test workflow** button.
    3. Observe the node execution states on the canvas.
*   **Expected Result:**
    *   The first two nodes display green checkmarks.
    *   The HTTP Request node is highlighted in red with a warning icon.
    *   The status message shows "Error" or "Failed".
*   **Priority:** High

---

#### Test Case 3: Input/Output Panel Inspection
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-004`
*   **Description:** Open the failed node configuration and inspect the input and output JSON data.
*   **Steps:**
    1. Double-click the failed HTTP Request node.
    2. Click the **Input** tab on the data panel and verify it shows the `greeting` payload.
    3. Click the **Output** tab and verify the presence of the `ENOTFOUND` error message.
*   **Expected Result:** Both panels show correct content (Input shows JSON from the previous node, Output shows error details).
*   **Priority:** High

---

#### Test Case 4: Test Step (Single Node Execution)
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Modify the URL to a valid mock address and verify the node can be executed independently.
*   **Steps:**
    1. Change the URL to `https://mockbin.org/request`.
    2. Click **Test step** inside the node panel (do not run the entire workflow).
    3. Verify the node status changes.
*   **Expected Result:** The node executes successfully (status icon changes to green checkmark) without triggering any previous nodes.
*   **Priority:** High

---

#### Test Case 5: Execution Log History Navigation
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`, `REQ-007`
*   **Description:** Open the historical logs list and inspect the details of the failed run.
*   **Steps:**
    1. Click on **Executions** in the left sidebar.
    2. Locate the failed run in the history list and click on it.
    3. Click on the HTTP Request node in the history viewer to examine what data caused the failure.
*   **Expected Result:**
    *   The execution list contains both the succeeded and failed executions.
    *   Clicking a run displays its historic state, allowing inspection of node inputs/outputs.
*   **Priority:** High
