# Test Plan: Retell AI Hands-On Beginner Course
## Topic 4: Phone Number Provisioning & Inbound Routing

This document outlines the test cases and validation criteria to verify that a trainee can successfully purchase phone numbers in Retell, link numbers to specific agents, configure inbound call triggers, and review telephony metrics in call logs.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal and telephony engine.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 1, 2, and 3, and is logged into the Retell AI console.
*   **Pre-requisites:**
    *   An active, configured Agent (`Trainee_Sarah_Receptionist`) from previous topics.
    *   An external phone line (e.g., a personal mobile phone) to place inbound test calls.
    *   Standard developer sandbox or billing credits enabled on the account.

---

### 2. Test Cases

Below is the list of test cases to verify the Phone Number Provisioning & Inbound Routing learning objectives.

#### Test Case 1: Phone Number Provisioning
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Provision a sandbox or production phone number in the console.
*   **Steps:**
    1. Navigate to the **Phone Numbers** section in the left sidebar menu.
    2. Click **Buy Number** (or **Allocate Sandbox Number** depending on standard account settings).
    3. Choose the country, select an area code or number format, and complete the allocation process.
*   **Expected Result:** The phone number is successfully allocated and listed in the active number registry.
*   **Priority:** High

---

#### Test Case 2: Link Phone Number to Voice Agent
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Bind the newly provisioned number to the receptionist agent.
*   **Steps:**
    1. On the **Phone Numbers** list, locate the newly provisioned number.
    2. Click **Edit** or the agent assignment dropdown next to the number.
    3. Select `Trainee_Sarah_Receptionist` as the target agent.
    4. Click **Save** or **Confirm**.
*   **Expected Result:** The phone number lists `Trainee_Sarah_Receptionist` as the linked voice agent.
*   **Priority:** High

---

#### Test Case 3: Attach Multiple Phone Numbers to One Agent
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Bind a second phone number to the same receptionist agent to verify multi-line routing.
*   **Steps:**
    1. Purchase/allocate a second phone number under the **Phone Numbers** tab.
    2. Set the agent dropdown of this second number to `Trainee_Sarah_Receptionist`.
    3. Click **Save**.
*   **Expected Result:** Both distinct phone numbers show as linked to the same voice agent profile simultaneously.
*   **Priority:** Medium

---

#### Test Case 4: Configure Inbound Webhook Triggers
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Configure inbound webhook callback events.
*   **Steps:**
    1. Go to the **Webhooks** or **API Settings** tab.
    2. Click **Create New Webhook**.
    3. Select event triggers: **Call Started** and **Call Ended**.
    4. Enter a temporary/mock callback URL (e.g., a RequestBin or Webhook.site URL).
    5. Save the webhook settings.
*   **Expected Result:** The webhook is created, enabled, and registered to listen to call events.
*   **Priority:** Medium

---

#### Test Case 5: Live Inbound Call Testing
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `REQ-006`
*   **Description:** Test inbound dial-in routing and conversation.
*   **Steps:**
    1. Dial the first provisioned phone number from your mobile phone.
    2. Observe call pick-up and listen to the agent's greeting.
    3. Speak clearly: `"Hello, is Sarah there?"`
    4. Converse briefly and hang up the call from your mobile phone.
*   **Expected Result:** 
    *   The agent answers the call automatically on the first or second ring.
    *   The receptionist voice agent responds verbally, following the configured LLM system instructions.
    *   The call terminates cleanly when hung up.
*   **Priority:** High

---

#### Test Case 6: Telephony Log Audit
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify call logs capture the telephony metadata and transcript.
*   **Steps:**
    1. Navigate to **Call Logs** tab on the left menu.
    2. Click on the log corresponding to the inbound call just performed.
    3. Verify the logged details:
       *   **Caller ID:** Your mobile number.
       *   **Called Number:** The provisioned phone number.
       *   **Direction:** Listed as `Inbound`.
       *   **Transcript:** Reflects the verbal exchange.
*   **Expected Result:** Telephony metadata (Caller ID, Called Number, Direction) is correctly logged and matches the actual call.
*   **Priority:** High
