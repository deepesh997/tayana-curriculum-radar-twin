# Test Plan: N8N Hands-On API Integration Course
## Topic 7: Working with Webhooks and Event-Driven APIs

This document outlines the test cases and validation criteria to verify that a trainee can configure Webhook trigger nodes, establish public HTTP tunnels, differentiate test/production execution routes, capture payload metadata, and implement signature verification.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor workspace (local or cloud) and Postman Desktop Client.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 6 is completed. The trainee is logged into the n8n console.
*   **Pre-requisites:**
    *   ngrok CLI tool installed (or using cloud proxy setups).

---

### 2. Test Cases

Below is the list of test cases to verify the Webhooks and Event-Driven APIs learning objectives.

#### Test Case 1: Configure Webhook Trigger Parameters
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Place and customize a Webhook trigger node on the canvas.
*   **Steps:**
    1. Drag a Webhook node onto the editor.
    2. Set HTTP Method to **POST**.
    3. Set Path parameter to `receive-leads`.
    4. Set Response Mode to **Immediately with 200**.
*   **Expected Result:** Node options are configured and saved without system routing errors.
*   **Priority:** High

---

#### Test Case 2: Expose Local Workspace Port via ngrok
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Tunnel local editor port 5678 to the public internet.
*   **Steps:**
    1. Open terminal and run command: `ngrok http 5678`.
    2. Copy the generated HTTPS forwarding domain.
    3. Restart n8n, exporting environment variable: `export WEBHOOK_URL=https://<ngrok-domain>`.
*   **Expected Result:** The ngrok tunnel initializes. The Webhook URLs inside the node update to use the ngrok domain.
*   **Priority:** High

---

#### Test Case 3: Differentiate Test vs. Production Webhook Routes
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that n8n exposes separate URLs for testing and production modes.
*   **Steps:**
    1. Open the Webhook node configuration panel.
    2. Compare the URL listed under the **Test** tab with the URL under the **Production** tab.
*   **Expected Result:** The Test URL path contains `/webhooks-test/` and the Production URL path contains `/webhooks/`.
*   **Priority:** High

---

#### Test Case 4: Execute Inbound Webhook Test Call from Postman
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `REQ-006`
*   **Description:** Send a POST request to the test URL and verify payload capture.
*   **Steps:**
    1. In the n8n editor, click **Listen for test event**.
    2. Copy the Test Webhook URL.
    3. In Postman, set method to POST, paste the Test URL, and set body to a mock JSON object. Click **Send**.
*   **Expected Result:** Postman receives an HTTP `200 OK` response. In n8n, the node completes execution and displays the JSON payload.
*   **Priority:** High

---

#### Test Case 5: Validate Webhook Signature Verification Security
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`, `TR-002`
*   **Description:** Verify that the webhook rejects requests that do not pass correct signature headers.
*   **Steps:**
    1. In the n8n Webhook node settings, set Header Auth Name to `X-Webhook-Signature` and Value to `my_shared_signing_secret_9988`.
    2. Click **Listen for test event**.
    3. In Postman, send a POST request without this header.
    4. Send another request containing the incorrect header value.
    5. Send a final request with the correct header name and value.
*   **Expected Result:** The first two requests are blocked, returning HTTP `401 Unauthorized` responses. The third request succeeds, triggering the node.
*   **Priority:** High

---

#### Test Case 6: Activate Production Webhook Workflow
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-002`, `REQ-006`
*   **Description:** Verify that production webhooks trigger executions when the editor is closed.
*   **Steps:**
    1. Set the workflow toggle switch to **Active** (Saved and Enabled).
    2. In Postman, send a POST request to the Production Webhook URL.
    3. Navigate to n8n **Executions** log list.
*   **Expected Result:** Postman receives a `200 OK` response. The executions log shows a new background execution run completed successfully.
*   **Priority:** High
