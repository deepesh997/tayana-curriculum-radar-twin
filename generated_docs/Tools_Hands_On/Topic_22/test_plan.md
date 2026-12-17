# Test Plan: Tools Hands-On Course
## Topic 22: Meta Integration (Social Media & Ads Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Meta API integration is configured correctly, sends WhatsApp messages, completes webhook handshakes, and captures Lead Form details.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify Access Token validation and permissions.
*   **Test Case 2 (TC-002):** Verify basic Graph API connectivity.
*   **Test Case 3 (TC-003):** Verify WhatsApp template transmission and receipt.
*   **Test Case 4 (TC-004):** Verify webhook GET handshake challenge response.
*   **Test Case 5 (TC-005):** Verify Lead Ads webhook capture.
*   **Test Case 6 (TC-006):** Verify Lead Gen details query.
*   **Test Case 7 (TC-007):** Verify Page Messenger webhook capture.
*   **Test Case 8 (TC-008):** Verify rate-limit handling.

---

### 2. Detailed Test Cases

#### TC-001: Token Scopes Check
*   **Description:** Validate that the access token contains all required permissions.
*   **Preconditions:** Access token generated.
*   **Execution Steps:**
    1. Send a GET request to `https://graph.facebook.com/debug_token?input_token=<TOKEN>` using your App Access Token.
    2. Inspect the scopes listed in the response.
*   **Expected Result:** The scopes array includes `pages_messaging`, `whatsapp_business_messaging`, `ads_read`, and `leads_retrieval`.

#### TC-002: WhatsApp Template Dispatch
*   **Description:** Confirm that sending a POST request triggers a WhatsApp message.
*   **Preconditions:** Test number verified in sandbox.
*   **Execution Steps:**
    1. Send a POST request to the WhatsApp messages endpoint.
    2. Check the test phone for the incoming message.
*   **Expected Result:** A welcome template message is received on the phone, and the API returns a `wamid` ID.

#### TC-003: Webhook Verification Handshake
*   **Description:** Verify the server responds correctly to Meta's verification challenge.
*   **Preconditions:** n8n handshake workflow active.
*   **Execution Steps:**
    1. Send a GET request to your webhook URL simulating Meta's verification query params:
       `?hub.mode=subscribe&hub.challenge=12345&hub.verify_token=meta_secret_verification_token_123`
    2. Inspect response status and body.
*   **Expected Result:** The response body contains the plain text string `12345`.

#### TC-004: Lead Capture Check
*   **Description:** Verify that lead form submissions are captured and logged.
*   **Preconditions:** Lead ads webhook subscription active.
*   **Execution Steps:**
    1. Submit a test lead using the Lead Ads Testing Tool.
    2. Check n8n logs.
    3. Query the CRM database for the new lead.
*   **Expected Result:** The webhook triggers, fetches lead details, and logs the contact record to the database.

#### TC-005: Page Messenger Event Check
*   **Description:** Verify that Page Messenger events are captured.
*   **Preconditions:** Webhook subscribed to `messages` feed.
*   **Execution Steps:**
    1. Send a test message to your Facebook Page.
    2. Monitor n8n webhook execution history logs.
*   **Expected Result:** Webhook logs show an incoming message event payload.
