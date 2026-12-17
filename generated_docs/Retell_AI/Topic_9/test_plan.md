# Test Plan: Retell AI Hands-On Beginner Course
## Topic 9: Telephony Integrations (Twilio/Vonage)

This document outlines the test cases and validation criteria to verify that a trainee can successfully connect their Twilio account, set up and deploy TwiML bins, route incoming calls via Voice URL mapping, and place test inbound/outbound calls to evaluate voice streaming.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal, Twilio Console portal, and call logs interface.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 through 8, and is logged into the Retell AI and Twilio consoles.
*   **Pre-requisites:**
    *   A configured agent profile (`Trainee_Sarah_Receptionist`).
    *   An active Twilio account with a purchased phone number and calling credits.
    *   A personal phone (e.g. mobile phone) to place inbound test calls.

---

### 2. Test Cases

Below is the list of test cases to verify the Telephony Integrations (Twilio/Vonage) learning objectives.

#### Test Case 1: Connect Twilio Credentials
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Enter and verify Twilio Account SID and Auth Token in the Retell dashboard.
*   **Steps:**
    1. Log into your Retell AI Dashboard.
    2. Go to **Phone Numbers** or **Telephony Providers** and select **Twilio**.
    3. Input your Twilio Account SID and Auth Token.
    4. Click **Link Account** or **Connect**.
*   **Expected Result:** Retell registers the credentials successfully and validates the account connection.
*   **Priority:** High

---

#### Test Case 2: Deploy TwiML Bin Schema
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`, `TR-001`
*   **Description:** Create and save a TwiML XML script to route voice streams to Retell.
*   **Steps:**
    1. Log into the Twilio Console and navigate to **TwiML Bins**.
    2. Create a new TwiML Bin named `Retell_Voice_Stream`.
    3. Paste the `<Connect><Stream url="wss://api.retellai.com/v2/chat/YOUR_AGENT_ID" /></Connect>` XML schema, inserting your actual agent ID.
    4. Click **Save**.
*   **Expected Result:** The TwiML Bin is saved successfully without validation or XML tag errors.
*   **Priority:** High

---

#### Test Case 3: Apply Voice URL Mapping to Twilio Number
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `REQ-003`
*   **Description:** Configure a Twilio phone number to route calls to the TwiML Bin.
*   **Steps:**
    1. In the Twilio Console, navigate to your **Active Numbers** and click on your phone number.
    2. Under **Voice & Fax**, locate **A CALL COMES IN**.
    3. Select **TwiML Bin** and choose `Retell_Voice_Stream`.
    4. Click **Save**.
*   **Expected Result:** The routing configurations save, directing incoming calls to your TwiML Bin.
*   **Priority:** High

---

#### Test Case 4: Execute Inbound Call & Webhook Handshake Success
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Place a call to the Twilio number and confirm successful Webhook handshake resolution.
*   **Steps:**
    1. Dial your Twilio phone number from your mobile phone.
    2. Observe if the call connects and the agent answers.
    3. Hang up the call.
    4. Navigate to Twilio **Monitor** -> **Logs** -> **Calls** and inspect the call record details.
*   **Expected Result:** The call connects successfully. Twilio logs show a successful HTTP POST request to the TwiML Bin with an HTTP `200 OK` response status code.
*   **Priority:** High

---

#### Test Case 5: Verify Media Quality and Call Logs in Retell
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `REQ-006`
*   **Description:** Verify that calls routed via Twilio are tracked properly in the Retell dashboard.
*   **Steps:**
    1. Navigate to the Retell AI **Call Logs** page.
    2. Search for the call placed in `TC-004` and click on it.
    3. Check the call metadata fields (Caller ID, status, and duration).
*   **Expected Result:** The call record is populated, displaying the correct custom Twilio number, call duration, and full conversation transcript.
*   **Priority:** High

---

#### Test Case 6: Initiate Outbound Call via Linked Credentials
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Trigger an outbound call from Retell using the linked Twilio phone number.
*   **Steps:**
    1. Execute an API POST request to `/v2/create-phone-call` in Retell, setting `from_number` to your linked Twilio number and `to_number` to your verified personal mobile number.
    2. Verify if your mobile phone rings and the voice agent starts speaking upon answer.
*   **Expected Result:** The outbound call is successfully routed and placed through your linked Twilio account, ringing your destination phone.
*   **Priority:** High
