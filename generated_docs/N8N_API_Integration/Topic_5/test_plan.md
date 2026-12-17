# Test Plan: N8N Hands-On API Integration Course
## Topic 5: Building API Workflows in n8n

This document outlines the test cases and validation criteria to verify that a trainee can build automated API chaining workflows, map dynamic request headers, query non-adjacent ancestor nodes, format date/time signatures, and capture system context variables.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor canvas (local or cloud).
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 4 is completed. The trainee is logged into the n8n console.
*   **Pre-requisites:**
    *   Outbound internet access is enabled to communicate with public API mock endpoints (`postman-echo.com` and `jsonplaceholder.typicode.com`).

---

### 2. Test Cases

Below is the list of test cases to verify the API Workflows learning objectives.

#### Test Case 1: Configure Multi-Node Workflow Chain
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Construct a sequential path linking multiple HTTP nodes.
*   **Steps:**
    1. Connect nodes in sequence: `Manual Trigger` -> `Set Base User` -> `Postman Echo Headers` -> `Create Log Entry` -> `Output Metadata`.
    2. Click **Test workflow**.
*   **Expected Result:** The entire chain executes in sequence, passing data downstream at each stage.
*   **Priority:** High

---

#### Test Case 2: Inject Dynamic Request Headers
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that request headers are generated dynamically at runtime.
*   **Steps:**
    1. In the `Postman Echo Headers` node, add header `X-Transaction-Time` with value `{{ $now.toISOString() }}`.
    2. Add header `X-User-Dept` with value `{{ $json.department }}`.
    3. Click **Test step** and inspect the sent headers payload.
*   **Expected Result:** The request is sent containing the current ISO timestamp and the parent node's department name (`Engineering`).
*   **Priority:** High

---

#### Test Case 3: Access Ancestor Node Data via Selector Syntax
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `TR-001`
*   **Description:** Retrieve data from a non-adjacent parent node using `$(...)` selector.
*   **Steps:**
    1. In the `Create Log Entry` node body, write the expression:
       `{{ $('Set Base User').item.json.username }}`
    2. Click **Test step** and verify output.
*   **Expected Result:** The expression successfully resolves to `"Alice"`, pulling the string from the node located 2 steps upstream.
*   **Priority:** High

---

#### Test Case 4: Execute Dynamic Date and Time Formatting
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Generate custom formatted dates (e.g. subtracting hours, formatting strings).
*   **Steps:**
    1. In the `Create Log Entry` node body, add field `timestamp` with value:
       `{{ $now.minus({ hours: 1 }).toFormat('yyyy-MM-dd HH:mm:ss') }}`
    2. Click **Test step** and inspect output log.
*   **Expected Result:** The output timestamp string resolves to the exact date-time from 1 hour ago matching the custom layout (e.g. `2026-06-27 09:41:00`).
*   **Priority:** High

---

#### Test Case 5: Capture and Map System Context Variables
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `TR-003`
*   **Description:** Extract n8n environment context details (execution and workflow IDs).
*   **Steps:**
    1. In the `Output Metadata` node, create fields:
       *   `executionId` -> `{{ $executionId }}`
       *   `workflowId` -> `{{ $workflowId }}`
    2. Click **Test step**.
*   **Expected Result:** The node outputs resolve to the active execution serial ID and the workflow database ID.
*   **Priority:** Medium

---

#### Test Case 6: Broken Ancestor Name Reference Check
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-001`
*   **Description:** Verify how n8n downstream nodes behave when an upstream node referenced in expressions is renamed.
*   **Steps:**
    1. Rename node `Set Base User` to `Configure Base User`.
    2. Run the `Create Log Entry` node.
*   **Expected Result:** The node fails or shows an expression error indicating that `Set Base User` could not be found, confirming that name mappings must match exactly.
*   **Priority:** Medium
