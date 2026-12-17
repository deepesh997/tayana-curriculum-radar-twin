# Test Plan: N8N Hands-On API Integration Course
## Topic 6: Handling API Responses, Errors, and Rate Limits

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure HTTP node retries, continue workflows on non-critical errors, implement pagination loops, throttle API queries, and deploy global Error Trigger workflows.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor canvas (local or cloud).
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 5 is completed. The trainee is logged into the n8n console.
*   **Pre-requisites:**
    *   Outbound internet access is enabled to communicate with public API mock endpoints (`postman-echo.com` and `reqres.in`).

---

### 2. Test Cases

Below is the list of test cases to verify the Error Handling and Pagination learning objectives.

#### Test Case 1: Configure Request Retries
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the HTTP Request node performs retries on 500 errors.
*   **Steps:**
    1. In n8n, add an HTTP Request node named `Call Flaky API`.
    2. Set URL to `https://postman-echo.com/status/500`.
    3. Under the node's **Settings** tab, set Max Retries to `3` and Delay to `2000` ms.
    4. Click **Test step** and check the execution logs.
*   **Expected Result:** The logs list 1 initial request and 3 retry attempts, verifying retry logic is active.
*   **Priority:** High

---

#### Test Case 2: Bypassing Errors via Continue on Fail
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `TR-001`
*   **Description:** Verify that the workflow continues executing and returns an error payload on node failures.
*   **Steps:**
    1. Set the `Call Flaky API` node URL to a failing 404 endpoint.
    2. Under settings, toggle **Continue on Fail** to **Continue (using error output)**.
    3. Click **Test step**.
*   **Expected Result:** The node executes successfully (showing a warning badge) and passes a JSON object containing `message`, `code`, and `status` properties to downstream nodes.
*   **Priority:** High

---

#### Test Case 3: Loop Pagination Validation
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `TR-002`
*   **Description:** Verify that a page-offset pagination loop successfully traverses multiple pages.
*   **Steps:**
    1. Construct the pagination loop: `Initialize Page` -> `Fetch User Page` -> `If (data length > 0)` -> **True** -> `Increment Page` -> `Fetch User Page`.
    2. Set the loop iteration ceiling constraint in the node settings to `3` to check loop termination.
    3. Click **Test workflow**.
*   **Expected Result:** The workflow loops 3 times, successfully fetching pages 1, 2, and 3, and then terminates on the 4th iteration, avoiding an infinite loop.
*   **Priority:** High

---

#### Test Case 4: Request Pacing via Wait Node
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify that a Wait node delays subsequent loop executions.
*   **Steps:**
    1. Place a **Wait** node set to `1 Seconds` inside the pagination loop line.
    2. Execute the workflow and inspect the execution timestamp difference between loop iterations.
*   **Expected Result:** Every page fetch request occurs at least 1 second after the previous run, verifying request pacing.
*   **Priority:** Medium

---

#### Test Case 5: Trigger Global Error Handler Workflow
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `TR-003`
*   **Description:** Verify that unhandled errors redirect execution to the Error Trigger start node.
*   **Steps:**
    1. Create a `Global Error Handler` workflow using the **Error Trigger** node.
    2. In your main workflow settings, set the Error Workflow to `Global Error Handler`.
    3. Disable "Continue on Fail" on a failing node in the main workflow and run it.
    4. Open the execution history for the `Global Error Handler` workflow.
*   **Expected Result:** The `Global Error Handler` workflow executes, receiving a JSON payload containing the failed node name, error message, and failed workflow name.
*   **Priority:** High
