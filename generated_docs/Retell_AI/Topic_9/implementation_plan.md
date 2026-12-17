# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 9: Telephony Integrations (Twilio/Vonage) (Step-by-Step Guide)

This step-by-step guide walks you through connecting a custom Twilio account to Retell AI, creating a TwiML Bin using connect/stream tags to delegate media streaming, configuring the voice webhook mapping of your Twilio phone number, placing a test call, and verifying call logs.

---

### Step 1: Retrieve Twilio Credentials (Account SID & Auth Token)
To allow Retell AI to communicate with your Twilio account for SMS features, call configuration updates, or outbound call triggers, you must collect your account credentials:
1. Open a browser and log into the **Twilio Console** (`https://console.twilio.com/`).
2. On the main Dashboard, locate the **Account Info** tile.
3. Copy the **Account SID** (e.g., `ACa1b2c3d4...`).
4. Click **Show** to reveal the **Auth Token** and copy it as well. Keep these values secure.

---

### Step 2: Configure Twilio Account Link in Retell AI
1. Log into your Retell AI Dashboard.
2. In the left navigation menu, click on **Phone Numbers** or **Telephony Providers**.
3. Click the **Add Custom Carrier** or **Link Account** button.
4. Select **Twilio** from the provider options.
5. Enter the credentials you copied in Step 1:
   *   **Account SID:** Paste your Twilio Account SID.
   *   **Auth Token:** Paste your Twilio Auth Token.
6. Click **Link Account** or **Connect**. Your Twilio credentials are now saved and integrated.

---

### Step 3: Create a TwiML Bin in Twilio
A TwiML Bin is a secure way to host static XML instructions that direct Twilio calls. We will create a TwiML Bin that tells Twilio to capture the call's audio stream and forward it over a WebSocket connection to your Retell AI agent:
1. In the Twilio Console, search for **TwiML Bins** in the top navigation or find it under **Developer Tools**.
2. Click the **Create new TwiML Bin** or **+** button.
3. Configure the settings:
   *   **Friendly Name:** `Retell_Voice_Stream`
   *   **TwiML XML Code:** Paste the following XML code block:
       ```xml
       <?xml version="1.0" encoding="UTF-8"?>
       <Response>
         <Connect>
           <Stream url="wss://api.retellai.com/v2/chat/YOUR_AGENT_ID" />
         </Connect>
       </Response>
       ```
       *(Note: Go to the Retell AI dashboard, copy your receptionist agent ID (e.g., `agent_1a2b3c...`), and replace `YOUR_AGENT_ID` in the URL path above.)*
4. Click **Save** to deploy the TwiML Bin.

---

### Step 4: Map the Voice URL of Your Phone Number in Twilio
Now you must route incoming calls arriving at your Twilio phone number to execute your TwiML Bin:
1. In the Twilio Console, navigate to **Phone Numbers** -> **Manage** -> **Active Numbers** in the left sidebar.
2. Click on the phone number you want to connect to Retell.
3. Scroll down to the **Voice & Fax** configuration section.
4. Under **A CALL COMES IN**, configure the routing:
   *   **Dropdown 1:** Select **TwiML Bin**.
   *   **Dropdown 2:** Select the TwiML Bin you created (`Retell_Voice_Stream`).
5. Scroll to the bottom of the page and click **Save**.

---

### Step 5: Test the Inbound Call
1. Dial your Twilio phone number from your personal mobile phone.
   *   *Note: If you are using a Twilio Trial account, you must verify your personal number in the Twilio console under "Verified Caller IDs" first, or the call will be blocked.*
2. Once connected, confirm that your receptionist agent `Trainee_Sarah_Receptionist` answers and processes your speech.
3. Talk to the agent: `"Hello, is this the office?"`
4. Hang up the call.

---

### Step 6: Verify Webhook Handshake & Carrier Logs
1. In the Twilio Console, navigate to **Monitor** -> **Logs** -> **Calls**.
2. Locate the call you just placed and click on it.
3. Scroll to the bottom to verify that Twilio performed a successful HTTP POST request to your TwiML Bin, receiving an HTTP `200 OK` status code.
4. Now, go to your **Retell AI Dashboard** and navigate to **Call Logs**.
5. Select the call entry. Under the **Call Details** or **Carrier Info** section, verify that:
   *   The phone number listed matches your Twilio phone number.
   *   The call duration, cost, and transcripts are recorded correctly.
