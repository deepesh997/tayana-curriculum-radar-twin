# Test Plan: Retell AI Hands-On Beginner Course
## Topic 7: Call Routing & SIP Trunks

This document outlines the test cases and validation criteria to verify that a trainee can successfully register custom SIP trunks, whitelist IP access lists, bind routing parameters to active agents, map URIs with specific transport protocols, and make voice calls via softphone emulators to verify codecs and latency.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal, SIP telephony trunking gateway, and call log debugger.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 through 6, and is logged into the Retell AI dashboard.
*   **Pre-requisites:**
    *   A configured voice agent profile (`Trainee_Sarah_Receptionist`).
    *   A desktop softphone application (e.g., Linphone or MicroSIP) installed.
    *   A workspace network configured to permit outbound TCP/UDP traffic on ports 5060/5061.

---

### 2. Test Cases

Below is the list of test cases to verify the Call Routing & SIP Trunks learning objectives.

#### Test Case 1: Register SIP Trunk in Dashboard
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Create and configure a new Elastic SIP Trunk inside the Retell console.
*   **Steps:**
    1. Navigate to the **Phone Numbers** or **Telephony** section in the Retell dashboard.
    2. Click on the **SIP Trunks** tab.
    3. Click **+ Connect SIP Trunk** or **Create SIP Trunk**.
    4. Input Trunk Name `Trainee_Enterprise_Trunk`.
    5. Choose **Elastic SIP Trunk** and save.
*   **Expected Result:** The SIP Trunk configuration is saved successfully. Retell generates and displays an inbound SIP URI (e.g., `sip:your-custom-trunk-id@sip.retellai.com`).
*   **Priority:** High

---

#### Test Case 2: Route SIP Trunk to Voice Agent
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Bind the newly created SIP trunk to trigger the receptionist agent.
*   **Steps:**
    1. Select `Trainee_Enterprise_Trunk` in the dashboard.
    2. Under **Routing Options**, set the target destination to **Agent**.
    3. Select `Trainee_Sarah_Receptionist` from the agent list.
    4. Save configuration.
*   **Expected Result:** The routing rule binds successfully, ensuring incoming SIP requests are routed directly to the selected receptionist agent.
*   **Priority:** High

---

#### Test Case 3: Register Softphone Client
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Set up and register Linphone to authenticate and communicate with Retell.
*   **Steps:**
    1. Open the Linphone application.
    2. Select **Assistant** -> **Use a SIP Account**.
    3. Fill in the domain: `sip.retellai.com`, set username `test_trainee`, and choose **TCP** transport.
    4. Save settings.
*   **Expected Result:** The softphone displays a registered status or active network state indicators.
*   **Priority:** High

---

#### Test Case 4: Execute Inbound SIP URI Call
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-002`, REQ-006
*   **Description:** Place a direct VoIP call from the softphone to Retell's gateway.
*   **Steps:**
    1. In the Linphone dial bar, paste the inbound trunk SIP URI (e.g., `sip:your-custom-trunk-id@sip.retellai.com;transport=tcp`).
    2. Click the **Call** button.
    3. Speak to the agent: `"Hello, who is this?"`
*   **Expected Result:** The call connects. The receptionist voice agent speaks, responding directly matching its LLM instruction prompt.
*   **Priority:** High

---

#### Test Case 5: Verify Transport Protocol and Custom TCP Routing
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `TR-001`
*   **Description:** Confirm that the SIP connection utilizes the specified TCP transport protocol.
*   **Steps:**
    1. Complete the softphone call from `TC-004`.
    2. Navigate to Retell dashboard **Call Logs** and click on the recent call entry.
    3. Open **SIP Metadata** / **SIP Info**.
    4. Inspect the protocol and transport logs.
*   **Expected Result:** The metadata log confirms that the connection transport protocol is `TCP` and port `5060` was utilized for signaling.
*   **Priority:** Medium

---

#### Test Case 6: Verify Audio Codec Negotiation
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-002`
*   **Description:** Confirm that the call negotiates standard high-quality voice audio codecs.
*   **Steps:**
    1. Under the call log details on the dashboard, navigate to the **Media Information** or **Codec Info** section.
    2. Verify the negotiated audio codec.
*   **Expected Result:** The codec is identified as `PCMU` (G.711u), `PCMA` (G.711a), or `G.722` (wideband), showing successful negotiation.
*   **Priority:** High

---

#### Test Case 7: IP Access Control Lists (ACLs) Verification
*   **Test Case ID:** `TC-007`
*   **Linked Requirement:** `REQ-003`, `TR-004`
*   **Description:** Verify that only whitelisted IP addresses can successfully initiate calls to your gateway trunk.
*   **Steps:**
    1. Attempt to connect a SIP trunk call using a network route/proxy that blocks Retell's IP address blocks (or change firewall rules to deny Retell's IPs).
    2. Trigger an inbound SIP call to your local PBX/voice gateway from Retell.
*   **Expected Result:** The connection is rejected by the local firewall or PBX, resulting in a timeout or registration block, validating that ACL blocks are active.
*   **Priority:** Medium
