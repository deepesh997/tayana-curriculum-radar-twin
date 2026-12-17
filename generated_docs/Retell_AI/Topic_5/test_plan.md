# Test Plan: Retell AI Hands-On Beginner Course
## Topic 5: Webhooks & Call Lifecycle Events

This document outlines the test cases and validation criteria to verify that a trainee can successfully register webhooks, subscribe to call lifecycle events, verify cryptographic signature headers, and extract recording URLs, transcripts, durations, and costs from call metadata.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal, webhook engine, and playground.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 through 4, and is logged into the Retell AI console.
*   **Pre-requisites:**
    *   An active, configured Agent (`Trainee_Sarah_Receptionist`) from previous topics.
    *   Access to an online webhook receiver (e.g., Webhook.site) to inspect HTTP POST requests.

---

### 2. Test Cases

Below is the list of test cases to verify the Webhooks & Call Lifecycle Events learning objectives.

#### Test Case 1: Register Webhook Endpoint
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Register a secure public webhook receiver URL in the Retell dashboard.
*   **Steps:**
    1. Open your browser and go to `https://webhook.site/` to obtain a unique public HTTPS URL. Copy this URL.
    2. In the Retell AI dashboard, navigate to the **Webhooks** section in the left sidebar.
    3. Click **Add Webhook** or **Create Webhook**.
    4. Paste the Webhook.site URL into the webhook endpoint URL field.
    5. Save the configuration.
*   **Expected Result:** Webhook is registered successfully, and a **Signing Secret** is generated and displayed on the screen.
*   **Priority:** High

---

#### Test Case 2: Configure Event Subscriptions
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Edit the webhook settings to subscribe to call lifecycle events.
*   **Steps:**
    1. Select the registered webhook profile and click **Edit**.
    2. Check the event triggers: `call_started`, `call_ended`, and `call_analyzed` (or equivalent options).
    3. Click **Save** to update configurations.
*   **Expected Result:** The subscriptions are saved and active for the specified lifecycle events.
*   **Priority:** High

---

#### Test Case 3: Cryptographic Signature Verification Analysis
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Verify the presence of signature headers in incoming webhook requests.
*   **Steps:**
    1. In the Webhook.site interface, prepare to inspect incoming request headers.
    2. Locate the header named `X-Retell-Signature` (or equivalent cryptographic header).
    3. Confirm the conceptual mechanism: calculate the HMAC-SHA256 signature of the raw request payload using the signing secret, and check if it matches the value sent in the signature header.
*   **Expected Result:** The signature header is identified, ensuring payload authenticity can be verified programmatically.
*   **Priority:** High

---

#### Test Case 4: Trigger Webhook via Playground Call
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`, `REQ-006`
*   **Description:** Initiate a playground call to trigger the `call_started` event.
*   **Steps:**
    1. Navigate to the **Agents** tab and open `Trainee_Sarah_Receptionist`.
    2. Click the **Playground** or **Test Call** button, then click **Start Call**.
    3. Grant microphone permission.
    4. Check your Webhook.site tab immediately for a new POST request.
*   **Expected Result:** Webhook.site registers an incoming HTTPS POST request triggered by the call startup.
*   **Priority:** High

---

#### Test Case 5: Verify Call Start Payload
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify the JSON payload structure of the `call_started` event.
*   **Steps:**
    1. On Webhook.site, click on the POST request matching the start event.
    2. Inspect the JSON body payload.
    3. Verify that:
       *   The event type parameter is `"call_started"`.
       *   A unique `"call_id"` string is present.
       *   The target agent ID matches your receptionist agent profile.
*   **Expected Result:** The startup payload contains the valid event status, unique call ID, and agent reference.
*   **Priority:** High

---

#### Test Case 6: Verify Call End & Call Analyzed Payload
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-003`, `REQ-005`
*   **Description:** End the playground call and verify metadata retrieval in the final webhook event.
*   **Steps:**
    1. Go back to the Retell AI playground and click **End Call**.
    2. Open the Webhook.site interface.
    3. Wait (typically 5 to 15 seconds) for the processing event (`call_analyzed` or `call_ended` with post-call analysis) to arrive.
    4. Click the incoming payload request and inspect the JSON body.
    5. Search for and verify the existence of:
       *   `event` parameter (value should be `"call_analyzed"` or `"call_ended"`).
       *   `transcript` parameter (containing the text transcript of the playground conversation).
       *   `recording_url` parameter (a valid HTTPS link to the audio recording).
       *   `duration_ms` or `duration` (total length of the call in seconds or milliseconds).
       *   `cost` or `price` metrics.
*   **Expected Result:** The final event payload contains the complete conversation transcript, audio recording URL, call duration, and cost details.
*   **Priority:** High
