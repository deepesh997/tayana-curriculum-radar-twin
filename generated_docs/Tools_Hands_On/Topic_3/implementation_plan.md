# Implementation Plan: Tools Hands-On Course
## Topic 3: Twilio Integration (SMS & Voice Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_3/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_3/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_3/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Twilio Developer Account via Email on Deck](#step-1-register-a-twilio-developer-account-via-email-on-deck)
*   [Step 2: Retrieve Credentials and Purchase a Trial Phone Number](#step-2-retrieve-credentials-and-purchase-a-trial-phone-number)
*   [Step 3: Establish Webhook Endpoint to Receive Inbound SMS](#step-3-establish-webhook-endpoint-to-receive-inbound-sms)
*   [Step 4: Configure Twilio Inbound Messaging Routing](#step-4-configure-twilio-inbound-messaging-routing)
*   [Step 5: Create a Custom TwiML Bin for Voice Prompts](#step-5-create-a-custom-twiml-bin-for-voice-prompts)
*   [Step 6: Build an IVR Call Menu in Twilio Studio](#step-6-build-an-ivr-call-menu-in-twilio-studio)
*   [Step 7: Bind the Twilio Phone Number to the Studio Flow](#step-7-bind-the-twilio-phone-number-to-the-studio-flow)
*   [Step 8: Execute a Programmatic Outbound Voice Call](#step-8-execute-a-programmatic-outbound-voice-call)

---

This step-by-step configuration guide walks you through registering a Twilio developer trial account using a temporary email address, retrieving auth keys, registering webhooks to capture SMS logs, writing custom TwiML, and building a Twilio Studio interactive routing flow.

---

### Step 1: Register a Twilio Developer Account via Email on Deck
To test telephone integrations without exposing your corporate email account, configure a sandbox Twilio workspace.

1.  Open your browser and navigate to the [Email on Deck App](https://www.emailondeck.com).
2.  Complete the captcha and click **Get Email**. Copy the temporary email address. **Note:** Keep this browser tab open.
3.  In a new browser tab, navigate to [Twilio Try Portal](https://www.twilio.com/try-twilio).
4.  Fill in the signup fields:
    *   **First Name:** `Trainee`
    *   **Last Name:** `Developer`
    *   **Email:** Paste the temporary email from your clipboard.
    *   **Password:** Enter a secure password.
5.  Click **Start your free trial**.
6.  Return to the **Email on Deck** tab. Under *Inbox*, locate the Twilio verification email, open it, and click the validation link.
7.  Twilio requires a secondary phone verification step. Enter your mobile phone number, receive the 6-digit SMS verification code, and enter it.
8.  Complete the onboarding questionnaire: select **No Code / Low Code** -> select **n8n / automation** -> choose **SMS and Voice** as your focus products. Click **Get Started**.

---

### Step 2: Retrieve Credentials and Purchase a Trial Phone Number
Extract your authentication Account SID and provision your virtual phone number.

1.  Once inside the Twilio Console, scroll to the **Project Info** section on the main dashboard.
2.  Locate and copy:
    *   **Account SID** (starts with `AC...`)
    *   **Auth Token** (click *Show* to reveal the secret string)
3.  Click the **Get a Twilio Phone Number** button.
4.  Twilio will search and assign you a virtual number (e.g. `+15551234567`). Click **Choose this number** (or *Accept*).
5.  Copy this phone number to your clipboard.

---

### Step 3: Establish Webhook Endpoint to Receive Inbound SMS
Construct a workflow receiver capable of parsing Twilio's inbound SMS webhook payloads.

1.  In your workflow engine (e.g. n8n), add a new webhook trigger node:
    *   **Method:** `POST`
    *   **Path:** `/twilio/inbound-sms`
    *   **Response:** `200 OK` (immediately responds back to Twilio)
2.  Ensure that the webhook node is configured to parse `application/x-www-form-urlencoded` parameters.
3.  Add parsing logic to extract variables from the incoming POST body:
    *   `From`: The customer phone number sending the text.
    *   `To`: Your virtual Twilio phone number.
    *   `Body`: The SMS message content.
    *   `MessageSid`: The unique message event ID.
4.  Save and activate this workflow. Copy the public HTTPS webhook URL (e.g. `https://your-domain.ngrok-free.app/webhook/twilio/inbound-sms`).

---

### Step 4: Configure Twilio Inbound Messaging Routing
Link your virtual number to route inbound messages to your webhook.

1.  In the Twilio Console, search for **Active Numbers** in the top navigation or navigate to **Phone Numbers** -> **Manage** -> **Active Numbers**.
2.  Click on the newly provisioned phone number.
3.  Scroll down to the **Messaging** section.
4.  Under **A message comes in**, select **Webhook** from the dropdown list.
5.  Paste your public webhook URL into the input field. Ensure the method dropdown is set to **HTTP POST**.
6.  Click **Save** at the bottom of the page.

---

### Step 5: Create a Custom TwiML Bin for Voice Prompts
Write a static XML document to play automated voice instructions to callers.

1.  In the Twilio Console, search for **TwiML Bins** in the top search bar.
2.  Click **Create new TwiML Bin**.
3.  Configure the settings:
    *   **Friendly Name:** `WelcomeIVRGreeting`
    *   **TwiML Value (XML Raw):**
        ```xml
        <?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Say voice="alice" language="en-US">Hello! Thank you for calling. We have received your inquiry. Please press 1 to request an immediate callback, or press 2 to record a message.</Say>
            <Gather numDigits="1" action="https://your-domain.ngrok-free.app/webhook/ivr-digits" method="POST" timeout="10" />
        </Response>
        ```
        *Note: Replace the Gather action URL with your target automation receiver endpoint.*
4.  Click **Create**.
5.  Once saved, copy the generated **TwiML Bin URL** (e.g., `https://handler.twilio.com/twiml/EH...`).

---

### Step 6: Build an IVR Call Menu in Twilio Studio
Construct a drag-and-drop conversational state-machine to orchestrate inbound voice interactions.

1.  In the Twilio Console, search for **Studio** and click **Studio Flows**.
2.  Click **Create new flow** (or the **+** icon).
3.  Name your flow: `CallRoutingFlow`. Click **Next**.
4.  Select **Start from scratch**. Click **Next**.
5.  Locate the **Trigger** node at the top of the canvas. It has three ports: *Incoming Call*, *Incoming Message*, and *REST API*.
6.  From the widget library on the right sidebar, drag a **Gather Input on Call** widget onto the canvas.
    *   Rename the widget: `MainMenu`
    *   Connect the *Incoming Call* port of the Trigger node to the input of the `MainMenu` widget.
    *   In the widget settings:
        *   **Play Message:** Select `Say a Message`.
        *   **Text to Say:** `"Welcome to the automated helpdesk. Press 1 to request a callback, or press 2 to disconnect."`
        *   **Language / Voice:** Select `English (US)` and `Alice` voice.
        *   **Stop Gathering on:** `1234567890#*`
7.  Drag an **HTTP Request** widget onto the canvas:
    *   Rename the widget: `SendAlertToWorkflow`
    *   Connect the `User Pressed Key -> 1` port of the `MainMenu` widget to the input port of `SendAlertToWorkflow`.
    *   In the HTTP Request settings:
        *   **Method:** `POST`
        *   **Request URL:** Paste your workflow automation webhook URL.
        *   **Content-Type:** `application/json`
        *   **Parameters:** `{"phone": "{{contact.channel.address}}", "event": "callback_requested"}`
8.  Drag a **Say/Play** widget:
    *   Rename the widget: `GoodbyeMsg`
    *   Connect the `User Pressed Key -> 2` port of `MainMenu` to the input of `GoodbyeMsg`.
    *   Set text: `"Thank you. Goodbye!"`
9.  Drag a **Hang Up Call** widget:
    *   Connect the output of `GoodbyeMsg` and `SendAlertToWorkflow` (after completion) to the input of the Hang Up widget.
10. Click **Publish** in the top right-hand toolbar.

---

### Step 7: Bind the Twilio Phone Number to the Studio Flow
Route incoming phone calls to execute the Studio IVR canvas.

1.  Navigate back to **Phone Numbers** -> **Manage** -> **Active Numbers** in the console.
2.  Click your virtual phone number.
3.  Scroll to the **Voice & Fax** section.
4.  Under **A call comes in**, select **Studio Flow** from the dropdown list.
5.  In the flow dropdown, select `CallRoutingFlow`.
6.  Click **Save**.

---

### Step 8: Execute a Programmatic Outbound Voice Call
Trigger an outbound call using the Twilio REST API, using the TwiML Bin constructed in Step 5 to guide the conversation.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.twilio.com/2010-04-01/Accounts/{YOUR_ACCOUNT_SID}/Calls.json`
*   **Authentication (Basic Auth):**
    *   **Username:** `<YOUR_ACCOUNT_SID>`
    *   **Password:** `<YOUR_AUTH_TOKEN>`
*   **Headers:**
    *   `Content-Type`: `application/x-www-form-urlencoded`
*   **Body (Form-URLencoded):**
    *   `To`: `<YOUR_VERIFIED_OUTBOUND_PHONE_NUMBER>` (e.g. your personal mobile phone)
    *   `From`: `<YOUR_PROVISIONED_TWILIO_NUMBER>` (e.g. `+15551234567`)
    *   `Url`: `<YOUR_TWIML_BIN_URL>` (The URL copied from Step 5)

1.  Configure and execute this request in Postman.
2.  Your personal mobile phone will ring.
3.  Answer the call and verify that the text-to-speech engine plays the greeting defined in your TwiML Bin:
    `"Hello! Thank you for calling. We have received your inquiry. Please press 1..."`
