# Test Plan: Retell AI Hands-On Beginner Course
## Topic 11: Security, Rate Limits, and Production Scaling

This document outlines the test cases and validation criteria to verify that a trainee can successfully manage and rotate API keys, configure PII redaction rules, establish data retention policies, capture secure DTMF keypad entries, and audit concurrency rate limits.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal, API Keys panel, and Call Logs debugger.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 through 10, and is logged into the Retell AI console.
*   **Pre-requisites:**
    *   An active receptionist agent profile (`Trainee_Sarah_Receptionist`).
    *   Standard browser microphone setup configured for playground calling.

---

### 2. Test Cases

Below is the list of test cases to verify the Security, Rate Limits, and Production Scaling learning objectives.

#### Test Case 1: Create and Rotate API Keys
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Generate a new production API key, update the application env, and revoke the old key.
*   **Steps:**
    1. Navigate to **Settings** -> **API Keys** in the Retell dashboard.
    2. Click **Create API Key**, naming it `Trainee_Sarah_Production_Key`.
    3. Update the credential token in your local application configuration.
    4. Call a Retell API endpoint (e.g. GET /v2/list-agents) using the new key.
    5. In the dashboard, click **Revoke** on the old API key.
    6. Call the endpoint again using the old key.
*   **Expected Result:** The endpoint responds successfully with the new key, and rejects requests with an HTTP `401 Unauthorized` code when using the revoked key.
*   **Priority:** High

---

#### Test Case 2: Verify Transcript and Audio PII Redaction
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Confirm that sensitive data is redacted from call logs.
*   **Steps:**
    1. Toggle PII Redaction to **Enabled** in the agent compliance settings.
    2. Place a playground test call. Speak clearly: `"My social security number is 999-88-7777."`
    3. End the call.
    4. Open the call transcript log and play back the audio file.
*   **Expected Result:** The transcript replaces the digits with `[REDACTED]`. The audio player mutes during the timeframe when the SSN was spoken.
*   **Priority:** High

---

#### Test Case 3: Verify Keypad DTMF Digits Interception
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-004`, `TR-003`
*   **Description:** Confirm that keypad inputs are captured by the orchestrator and excluded from transcription text.
*   **Steps:**
    1. During a playground call, enter digits `1-2-3-4` on your telephone or screen dial pad.
    2. End the call.
    3. Review the call logs.
*   **Expected Result:** The digits are captured in the session context, but do not appear as spoken words in the text transcript.
*   **Priority:** High

---

#### Test Case 4: Validate Custom Data Retention Deletion Policy
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify that calls are deleted automatically once the retention window expires.
*   **Steps:**
    1. Configure the agent's data retention policy to **1 Day**.
    2. Place a test call.
    3. Wait 24 hours.
    4. Try to retrieve the call data via the dashboard Call Logs or API.
*   **Expected Result:** The call logs for that call ID are no longer retrievable, returning an empty resource or `404 Not Found` response.
*   **Priority:** Medium

---

#### Test Case 5: Validate API Rate Limiting Threshold
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `TR-002`
*   **Description:** Verify that the API gateway throttles requests exceeding 100 requests per 10 seconds.
*   **Steps:**
    1. Write a script to send 110 rapid API requests to `/v2/get-call/` in under 10 seconds.
    2. Check the response status codes of the requests.
*   **Expected Result:** The first 100 requests succeed (HTTP `200 OK`), and subsequent requests fail with an HTTP `429 Too Many Requests` code.
*   **Priority:** Medium

---

#### Test Case 6: Concurrent Call Capacity Limit Verification
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that concurrent calls are capped at the account limit (20 concurrent calls for developer tier).
*   **Steps:**
    1. Attempt to launch 21 concurrent inbound/outbound calls simultaneously.
    2. Check the connection logs.
*   **Expected Result:** The first 20 calls connect successfully. The 21st call is rejected, registering a concurrency limit disconnect reason in the telephony portal.
*   **Priority:** Medium
