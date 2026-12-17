# Test Plan: Tools Hands-On Course
## Topic 17: Nodeshub.io Integration (No-Code Node Deployment)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Nodeshub.io node integration is configured correctly, deploys instances, and triggers webhooks.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key credential checks.
*   **Test Case 2 (TC-002):** Verify node deployment requests.
*   **Test Case 3 (TC-003):** Verify location region parameters.
*   **Test Case 4 (TC-004):** Verify status querying results (`deploying` vs `active`).
*   **Test Case 5 (TC-005):** Verify RPC connection URL output.
*   **Test Case 6 (TC-006):** Verify health metrics monitoring (CPU/RAM).
*   **Test Case 7 (TC-007):** Verify webhook notification delivery on node down events.
*   **Test Case 8 (TC-008):** Verify Slack integration alerts.

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the API key successfully accesses the account endpoint.
*   **Preconditions:** API key is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://api.nodeshub.io/v1/account` with token headers.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning account and plan details.

#### TC-002: Node Deployment Check
*   **Description:** Trigger a node deployment run via API.
*   **Preconditions:** Active deployment token.
*   **Execution Steps:**
    1. Send a POST request to `/nodes` with the node configuration.
    2. Inspect response status.
*   **Expected Result:** Response status is `201 Created` returning a valid `node_id` and `status: "deploying"`.

#### TC-003: Connection URL Verification
*   **Description:** Verify that the RPC connection URL is returned once active.
*   **Preconditions:** Node status is active.
*   **Execution Steps:**
    1. Query `/nodes/<NODE_ID>`.
    2. Verify `connection_url` is returned.
*   **Expected Result:** The response contains a valid HTTPS connection URL.

#### TC-004: Webhook Delivery Check
*   **Description:** Verify that a webhook payload is received when a node goes down.
*   **Preconditions:** Webhook URL registered in integrations.
*   **Execution Steps:**
    1. Manually stop the node in the dashboard.
    2. Monitor your webhook server logs.
*   **Expected Result:** Webhook logs show an incoming POST request containing the `node.down` event tag.

#### TC-005: Slack Alert Dispatch
*   **Description:** Confirm that the alerting pipeline posts a Slack message.
*   **Preconditions:** Webhook triggers n8n workflow.
*   **Execution Steps:**
    1. Trigger the node down webhook.
    2. Check the target Slack channel.
*   **Expected Result:** A Slack message is posted detailing the node failure and CPU metrics.
