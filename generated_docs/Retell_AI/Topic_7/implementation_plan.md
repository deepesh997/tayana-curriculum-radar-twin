# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 7: Call Routing & SIP Trunks (Step-by-Step Guide)

This step-by-step guide walks you through understanding SIP transport protocols, whitelisting Retell IP addresses, registering a SIP trunk in the dashboard, mapping it to a voice agent, setting up a softphone client (Linphone) to place direct calls, and verifying call logs.

---

### Step 1: Understand SIP URIs & Transport Protocols
Session Initiation Protocol (SIP) is a signaling protocol used for initiating, maintaining, and terminating real-time voice sessions. SIP uses Uniform Resource Identifiers (URIs) to identify communication endpoints.
*   **SIP URI Format:** `sip:username@domain`
*   **Transport Protocols:**
    *   **UDP (Port 5060):** Default connection transport. Unreliable (packets can drop) but low overhead.
    *   **TCP (Port 5060):** Connection-oriented. Recommended for stable signaling across networks.
        *   *Example URI:* `sip:your-trunk-id@sip.retellai.com;transport=tcp`
    *   **TLS (Port 5061):** Encrypted signaling. Must be used in conjunction with Secure Real-time Transport Protocol (SRTP) for secure voice streams.
        *   *Example URI:* `sip:your-trunk-id@sip.retellai.com;transport=tls`

---

### Step 2: Configure Network Firewalls & Whitelist IPs
If you are behind a corporate firewall or hosting a local voice gateway, you must ensure that SIP signaling and media traffic are allowed to pass to and from Retell's servers. Whitelist the following public IP ranges:
*   `18.98.16.120/30`
*   `3.42.144.0/23`
*   `143.223.88.0/21` (US Traffic)
*   `161.115.160.0/19` (US Traffic)

*Note: Allow incoming UDP/TCP port 5060 (SIP), port 5061 (SIPS/TLS), and RTP media port ranges (typically UDP 10000–20000).*

---

### Step 3: Register the SIP Trunk in Retell
1. Log into your Retell AI Dashboard at `https://dashboard.retellai.com/`.
2. Navigate to the **Phone Numbers** or **Telephony** section in the left navigation sidebar.
3. Click the **SIP Trunks** tab and select **+ Connect SIP Trunk** or **Create SIP Trunk**.
4. Configure the parameters:
   *   **Trunk Name:** `Trainee_Enterprise_Trunk`
   *   **Telephony Type:** Select **Elastic SIP Trunk** (or Custom/BYOC).
   *   **Outbound Termination URI:** Enter your VoIP carrier's termination URL (if configuring outbound dialing).
   *   **SIP Credentials:** (Optional) Set up a Username and Password for credential authentication if required.
5. Save the configuration.
6. Retell will generate an **Inbound SIP URI** for your trunk, matching the format:
   `sip:your-custom-trunk-id@sip.retellai.com`
7. Copy this URI.

---

### Step 4: Map the SIP Trunk to Your Agent
1. In the Retell dashboard, navigate back to the **Phone Numbers** or **SIP Trunks** tab.
2. Select your newly created `Trainee_Enterprise_Trunk`.
3. In the routing details:
   *   **Inbound Destination:** Select **Agent**.
   *   **Target Agent:** Select your receptionist agent profile `Trainee_Sarah_Receptionist`.
4. Click **Save** or **Update**. Any call arriving at the trunk's SIP URI will now automatically trigger Sarah.

---

### Step 5: Configure a Softphone Client (Linphone)
To simulate a PBX making an inbound call to Retell AI without paying for a telephone carrier:
1. Download and install **Linphone** (a free, open-source SIP client) from `https://www.linphone.org/` on your computer.
2. Launch Linphone and select **Assistant** -> **Use a SIP Account**.
3. Configure the SIP account:
   *   **Username:** `test_trainee`
   *   **Domain:** `sip.retellai.com`
   *   **Transport:** Select **TCP** (recommended to bypass local UDP drops).
4. Save the configuration. Your softphone status should show "Registered" or "Active".
5. In the dial bar, paste the custom Inbound SIP URI you copied in Step 3, appending the TCP transport parameter:
   `sip:your-custom-trunk-id@sip.retellai.com;transport=tcp`
6. Click the green **Call** button.

---

### Step 6: Verify Inbound Routing & Codec Settings
1. Once the softphone connects, grant microphone permissions.
2. Speak to the agent: `"Hello, who is this?"`
3. Verify that Sarah (your voice agent) responds to you dynamically over the VoIP call.
4. Hang up the call by clicking the red **End Call** button in Linphone.
5. In the Retell AI dashboard, go to the **Call Logs** tab.
6. Locate your latest call and click **View Debugger** or **Metadata**.
7. Confirm:
   *   **Source Type:** Telephony / SIP.
   *   **Audio Codec:** PCMU / G.711u or G.722 (verifying codec negotiation).
   *   **Transport Protocol:** TCP.
   *   **Call Cost & Telephony Duration:** Logged correctly.
