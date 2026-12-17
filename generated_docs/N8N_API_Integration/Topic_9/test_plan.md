# Test Plan: N8N Hands-On API Integration Course
## Topic 9: Testing, Debugging, and Optimizing API Integrations

This document outlines the test cases and validation criteria to verify that a trainee can configure Postman environment variables, write JavaScript assertions inside Postman test scripts, audit n8n execution histories, and implement parallel branch optimizations using Merge nodes.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor dashboard (local or cloud) and Postman Desktop Client.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 8 is completed. The trainee is logged into the n8n and Postman workspaces.
*   **Pre-requisites:**
    *   Outbound internet access is enabled to communicate with public API mock endpoints (`reqres.in` and `jsonplaceholder.typicode.com`).

---

### 2. Test Cases

Below is the list of test cases to verify the Testing, Debugging, and Optimizing API Integrations learning objectives.

#### Test Case 1: Configure Postman Environment Variables
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that variables can be defined and loaded inside a Postman environment context.
*   **Steps:**
    1. Navigate to Postman **Environments** sidebar.
    2. Create environment `ReqRes_Sandbox_Env` containing variable `base_url` = `https://reqres.in/api`.
    3. Open a request tab, set the method to GET, and select `ReqRes_Sandbox_Env` from the active environment dropdown.
    4. Set URL to `{{base_url}}/users/2` and click **Send**.
*   **Expected Result:** The request resolves and executes successfully, returning a `200 OK` status.
*   **Priority:** High

---

#### Test Case 2: Execute JavaScript Test Scripts
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `TR-001`
*   **Description:** Verify that Postman runs JS test scripts and assertions.
*   **Steps:**
    1. In the request tests tab, write assertions checking:
       *   Status code is 200: `pm.response.to.have.status(200)`
       *   Response time is under 500ms: `pm.expect(pm.response.responseTime).to.be.below(500)`
    2. Click **Send**.
    3. Inspect the **Test Results** tab in the response panel.
*   **Expected Result:** Postman displays passing indicators (green `PASS` badges) for both assertions.
*   **Priority:** High

---

#### Test Case 3: Audit n8n Execution History
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `TR-003`
*   **Description:** Open and navigate the n8n execution log page to inspect node values.
*   **Steps:**
    1. Go to the n8n dashboard and click **Executions** in the left sidebar.
    2. Open a previous execution record.
    3. Click on a node to check input/output JSON schemas.
*   **Expected Result:** n8n displays full execution details, timestamps, success status indicators, and schemas for every node in the workflow path.
*   **Priority:** High

---

#### Test Case 4: Build and Execute Parallel Branches
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Set up two HTTP Request nodes to run concurrently from a single manual trigger.
*   **Steps:**
    1. Connect the output of a Manual Trigger to both `Fetch User 1` and `Fetch User 2` HTTP Request nodes.
    2. Click **Test workflow**.
*   **Expected Result:** Both HTTP nodes fire and execute concurrently without blocking one another.
*   **Priority:** High

---

#### Test Case 5: Merge Concurrent Branches
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Merge parallel branches back into a single payload using the Merge node.
*   **Steps:**
    1. Connect the outputs of `Fetch User 1` and `Fetch User 2` to a **Merge** node set to `Combine` mode.
    2. Click **Test step** on the Merge node.
*   **Expected Result:** The Merge node waits for both parallel paths to finish, successfully combining their JSON payloads into a single dataset.
*   **Priority:** High

---

#### Test Case 6: Audit Node Execution Times
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that n8n records individual node execution durations.
*   **Steps:**
    1. Run the `N8N Performance Tuning Workflow`.
    2. Open the execution history, click on the **HTTP Request** node, and look at the duration time labeled next to the name.
*   **Expected Result:** n8n logs the precise execution time in milliseconds (e.g. `120ms`), indicating processing latency.
*   **Priority:** Medium
