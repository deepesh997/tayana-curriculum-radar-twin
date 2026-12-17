# Test Plan: N8N Hands-On API Integration Course
## Topic 10: Building Production-Ready API Integration Projects

This document outlines the test cases and validation criteria to verify that a trainee can separate Dev/Prod environments, upgrade node versions, enforce webhook security filters, set up recurring cron-based health check monitors, and trigger alerts upon failure.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor dashboard (local or cloud) and workstation terminal CLI.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 9 is completed. The trainee has active workspaces in n8n.
*   **Pre-requisites:**
    *   Trainee has command line access to define env variables and restart the local n8n server.

---

### 2. Test Cases

Below is the list of test cases to verify the Production-Ready API Integration Projects learning objectives.

#### Test Case 1: Environment Variable Parsing and Configuration
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`, `TR-001`
*   **Description:** Verify that n8n correctly reads env variables set in the terminal shell.
*   **Steps:**
    1. In the terminal, export: `export API_BASE_URL="https://reqres.in/api"`.
    2. Restart n8n, run the `Load Config` node containing expression `{{ $env.API_BASE_URL }}`.
    3. Check output values.
*   **Expected Result:** The node correctly outputs `"https://reqres.in/api"` during run time.
*   **Priority:** High

---

#### Test Case 2: Upgrade Outdated Node Versions
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `TR-003`
*   **Description:** Upgrade an outdated node and check input/output mappings.
*   **Steps:**
    1. Identify a node displaying a yellow warning flag.
    2. Open settings and click **Update node**.
    3. Check that the node connections remain intact.
    4. Run the node and confirm the output schema returns valid results.
*   **Expected Result:** The node upgrades successfully without breaking incoming links.
*   **Priority:** Medium

---

#### Test Case 3: Configure Production Webhook Security
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Set up key credential mappings on webhooks to block unauthorized executions.
*   **Steps:**
    1. Configure Header Auth on a production Webhook trigger node.
    2. Send an unauthorized POST request. Confirm a `401 Unauthorized` block occurs.
    3. Send an authorized request and verify background execution logs.
*   **Expected Result:** The endpoint rejects unsigned calls and resolves signed requests.
*   **Priority:** High

---

#### Test Case 4: Execute Scheduled Health Check Monitor
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Verify that the Schedule Trigger node starts checks at defined intervals.
*   **Steps:**
    1. Set the Schedule Trigger node to execute every 1 minute.
    2. Open execution history logs and track run timestamps.
*   **Expected Result:** The logs confirm that the workflow starts automatically every 60 seconds (offset under 1s).
*   **Priority:** High

---

#### Test Case 5: Verify Downtime Alert Routing
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Force a ping failure and check alert payload routing.
*   **Steps:**
    1. Set the ping URL to an invalid path: `https://reqres.in/api/invalid-endpoint-123`.
    2. Execute the workflow.
    3. Verify that the If node routes execution to the `Send Downtime Alert` node.
    4. Inspect the alert POST payload.
*   **Expected Result:** The downtime alert node fires successfully, sending a JSON payload containing status `404` and timestamp.
*   **Priority:** High

---

#### Test Case 6: Export and Package Workflow Schema Files
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Package the workflow configuration as JSON for version control tracking.
*   **Steps:**
    1. Click the workflow menu dropdown.
    2. Select **Export** and save the `.json` file to the workspace.
*   **Expected Result:** A valid workflow JSON schema downloads, ready for Git repository storage.
*   **Priority:** Medium
