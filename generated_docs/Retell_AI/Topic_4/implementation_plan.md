# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 4: Phone Number Provisioning & Inbound Routing (Step-by-Step Guide)

This step-by-step guide walks you through navigating the phone settings panel, provisioning a phone number (sandbox or production), linking it to a voice agent profile, attaching multiple phone numbers to the same voice agent, configuring inbound webhook triggers, and testing inbound routing with telephony logs.

---

### Step 1: Navigate to Phone Numbers Registry
1. Log into your Retell AI Dashboard at `https://dashboard.retellai.com/`.
2. In the left navigation sidebar, click on **Phone Numbers**.
3. Here you will see your registry of provisioned numbers and options to obtain new numbers.

---

### Step 2: Provision a Phone Number
*Before linking to an agent, you need an active phone number. You can choose between sandbox and production configurations:*
*   **Sandbox Numbers:** 
    *   Free to allocate.
    *   Used strictly for evaluation and development.
    *   Require verification of the inbound caller's number in the dashboard before testing.
*   **Production Numbers (DIDs):**
    *   Incur small monthly rental fees and per-minute charges.
    *   Allow inbound calls from any external phone number without pre-registration.
    *   Subject to local regulatory KYC verification depending on the country code selected.
1. Click the **Buy Number** or **Allocate Sandbox Number** button in the upper-right corner.
2. Select the **Country** and preferred **Area Code** or prefix.
3. Click **Buy** / **Allocate** to confirm. The number will now appear in your list.

---

### Step 3: Link the Number to an Agent
1. Locate the provisioned number in the **Phone Numbers** list.
2. Click the dropdown in the **Agent** or **Routing** column next to the number.
3. Select the agent you created in previous topics: `Trainee_Sarah_Receptionist`.
4. Click **Save** or **Confirm** to lock the routing rule.
*Now, when someone dials this phone number, the telephony engine will trigger the receptionist voice agent.*

---

### Step 4: Link a Second Number (Multi-Number Association)
*You can route multiple distinct phone numbers to the same conversational agent.*
1. Allocate a second phone number under **Phone Numbers**.
2. Click the routing/agent dropdown next to this second number.
3. Select the exact same agent: `Trainee_Sarah_Receptionist`.
4. Save the setting.
*Verify that both phone numbers are active and independently bound to the same agent profile.*

---

### Step 5: Configure Inbound Webhook Call Triggers
*You can notify external systems (like a CRM or webhook receiver) when an inbound call starts or ends.*
1. In the left navigation, click on **Settings** or **Webhooks**.
2. Click **Create New Webhook**.
3. Configure the following fields:
   *   **Name:** `Trainee_Inbound_Call_Hook`
   *   **Webhook URL:** Enter your callback endpoint (for testing, you can use a free mock endpoint such as `https://webhook.site/` or request bin URL).
   *   **Events to Trigger:** Check the boxes for `call_started` and `call_ended`.
4. Click **Save**.

---

### Step 6: Make a Live Inbound Test Call
1. Take your mobile phone.
2. Dial the first phone number listed in your Retell AI **Phone Numbers** tab.
3. *Note: If using a Sandbox Number, ensure your mobile number was first registered and verified in your Retell AI sandbox configuration page.*
4. Listen to the call pick-up:
   *   *Listen to the agent's greeting.*
   *   *Speak:* `"Hello, I'd like to leave a message for Sarah."`
   *   *Listen to the response.*
5. Hang up the call from your mobile phone.

---

### Step 7: Analyze Telephony Call Logs
1. Navigate to the **Call Logs** tab on the left menu.
2. Click the top log entry corresponding to the call you just made.
3. Verify the telephony metadata fields:
   *   **Call Direction:** Confirm it is logged as `Inbound`.
   *   **Caller Number (From):** Shows your mobile phone number.
   *   **Dialed Number (To):** Shows the provisioned Retell AI number.
   *   **Call Transcript:** Confirm the dialogue is transcribed accurately.
   *   **Call Cost:** Review the calculated telephony connection charges.
4. Verify your webhook endpoint to confirm that `call_started` and `call_ended` JSON events were successfully dispatched and received.
