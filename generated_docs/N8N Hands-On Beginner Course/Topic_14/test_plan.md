# Test Plan: N8N Hands-On Beginner Course
## Topic 14: Switch Node & Workflow Routing

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure the Switch node in n8n to partition and route incoming data along multiple branches based on match rules, including a fallback route.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 14 Switch Node Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Mock Users) -> Switch (Route by Role) -> 4 downstream Edit Fields nodes: `Set Admin`, `Set Editor`, `Set Viewer`, `Set Guest` (Fallback).
*   **Pre-requisites:**
    *   Completion of prior modules (Topic 1 to Topic 13).

---

### 2. Test Cases

Below is the list of test cases to verify the Switch Node & Workflow Routing learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 14 Switch Node Workflow` and save.
*   **Expected Result:** The workflow is saved under the correct name.
*   **Priority:** High

---

#### Test Case 2: Mock Users Data Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify that the mock data contains multiple user objects with different role strings.
*   **Steps:**
    1. Open the configuration of the `Mock Users` node.
    2. Check the output values (array of items).
*   **Expected Result:** The node outputs four test profiles:
    *   Item 1: `username` = `Alice`, `role` = `admin`
    *   Item 2: `username` = `Bob`, `role` = `editor`
    *   Item 3: `username` = `Charlie`, `role` = `viewer`
    *   Item 4: `username` = `Dave`, `role` = `guest`
*   **Priority:** High

---

#### Test Case 3: Switch Node Configuration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-002`, `REQ-004`, `REQ-005`
*   **Description:** Verify that the Switch node rules and input value are configured correctly.
*   **Steps:**
    1. Open the configuration of the Switch node named `Route by Role`.
    2. Verify parameter configurations:
       *   **Data Type:** String.
       *   **Value 1 (Value to test):** Expression `{{ $json.role }}`.
       *   **Routing Rules:**
           *   Rule 0: `Equal` to `admin` (Output index `0`).
           *   Rule 1: `Equal` to `editor` (Output index `1`).
           *   Rule 2: `Equal` to `viewer` (Output index `2`).
       *   **Fallback output (Default):** Route non-matching items to Output index `3`.
*   **Expected Result:** The node is set to compare roles against admin, editor, and viewer, routing everything else to output 3.
*   **Priority:** High

---

#### Test Case 4: Specific Branch Routing Verification
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-002`, `REQ-006`
*   **Description:** Verify that items matching the explicit rules route to their respective outputs.
*   **Steps:**
    1. Run the `Route by Role` Switch node.
    2. Inspect outputs for ports 0, 1, and 2.
*   **Expected Result:** 
    *   Output 0 contains only Alice (`role` = `admin`), executing downstream node `Set Admin`.
    *   Output 1 contains only Bob (`role` = `editor`), executing downstream node `Set Editor`.
    *   Output 2 contains only Charlie (`role` = `viewer`), executing downstream node `Set Viewer`.
*   **Priority:** High

---

#### Test Case 5: Fallback Default Routing Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-003`, `REQ-006`
*   **Description:** Verify that items not matching any rules route to the fallback output.
*   **Steps:**
    1. Run the `Route by Role` Switch node.
    2. Inspect the output for port 3.
*   **Expected Result:** Output 3 contains Dave (`role` = `guest`), executing downstream node `Set Guest`.
*   **Priority:** High

---

#### Test Case 6: End-to-End Execution
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify that running the complete workflow splits all items correctly without errors.
*   **Steps:**
    1. Click the **Test workflow** button in n8n.
    2. Inspect all execution blocks.
*   **Expected Result:** 
    *   All nodes run successfully and turn green.
    *   Each user is processed and routed to the correct destination node, appending appropriate status attributes.
*   **Priority:** High
