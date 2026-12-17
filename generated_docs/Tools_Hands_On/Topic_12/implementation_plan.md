# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 12: Bolna.ai Integration (AI Voice Calling Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Bolna.ai Account](#step-1-register-a-bolnaai-account)
*   [Step 2: Extract Developer API Keys](#step-2-extract-developer-api-keys)
*   [Step 3: Verify API Access (GET)](#step-3-verify-api-access-get)
*   [Step 4: Create and Configure a Voice Agent](#step-4-create-and-configure-a-voice-agent)
*   [Step 5: Define System Prompts & Variables](#step-5-define-system-prompts--variables)
*   [Step 6: Trigger Outbound Voice Call via API (POST)](#step-6-trigger-outbound-voice-call-via-api-post)
*   [Step 7: Register Campaign Webhooks](#step-7-register-campaign-webhooks)
*   [Step 8: Construct n8n Database Synchronization](#step-8-construct-n8n-database-synchronization)
*   [Step 9: End-to-End Campaign Run & Verification](#step-9-end-to-end-campaign-run--verification)

---

This step-by-step configuration guide walks you through setting up a Bolna.ai account, creating a voice agent, and programmatically triggering outbound calls with webhook status tracking.

---

### Step 1: Register a Bolna.ai Account
Set up your voice agent console:

1.  Open your browser and navigate to the [Bolna Signup Portal](https://bolna.ai/).
2.  Register using email credentials.
3.  Confirm registration.

---

### Step 2: Extract Developer API Keys
Locate authorization keys to connect your workflows:

1.  Log in to the Bolna dashboard.
2.  Navigate to **Settings** -> **Developer API Keys**.
3.  Click **Generate Key** or copy the active Bearer Token.

---

### Step 3: Verify API Access (GET)
Use Postman or cURL to test API access:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.bolna.ai/v1/account`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_BOLNA_API_KEY>`
*   **Expected Response (200 OK):**
    ```json
    {
      "account_id": "acc_991823ab",
      "status": "active",
      "credits": 25.50
    }
    ```

---

### Step 4: Create and Configure a Voice Agent
Set up the voice assistant details:

1.  Navigate to the **Agents** tab in the dashboard.
2.  Click **Create Agent**.
3.  Name it: `Appointment-Reminder-Agent`.
4.  Configure the voice settings:
    *   Select provider: ElevenLabs.
    *   Select Voice: Eve (friendly, professional tone).
    *   Select language: English.
5.  Locate the unique **Agent ID** in the top section of the agent setup panel (e.g., `agent_1082`). Copy this ID.

---

### Step 5: Define System Prompts & Variables
Configure the agent's steering instructions:

1.  Paste these instructions into the **System Prompt** textbox:
    ```
    You are Ava, a virtual assistant calling from Apex Medical Center to confirm an appointment.
    Greet the customer by their first name: {{name}}.
    Tell them you are calling to confirm their upcoming appointment scheduled for {{appointment_time}}.
    Ask: "Can you confirm if you will be able to make it?"
    Listen to their response:
    - If they confirm, say: "Great, we have checked your confirmation. Have a nice day!"
    - If they cancel, say: "No problem. We will cancel the slot and notify our billing office."
    - If they ask to reschedule, say: "Please call us back at 555-0199 to select a new slot."
    Keep responses brief and conversational.
    ```
2.  Save the configuration.

---

### Step 6: Trigger Outbound Voice Call via API (POST)
Test triggering a call programmatically using Postman or cURL:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.bolna.ai/v1/calls`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_BOLNA_API_KEY>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "recipient_phone": "+15559988",
      "agent_id": "<YOUR_AGENT_ID>",
      "custom_variables": {
        "name": "Steve",
        "appointment_time": "tomorrow at 3:00 PM"
      }
    }
    ```
*   **cURL Example:**
    ```bash
    curl -X POST "https://api.bolna.ai/v1/calls" \
         -H "Authorization: Bearer <YOUR_BOLNA_API_KEY>" \
         -H "Content-Type: application/json" \
         -d '{"recipient_phone": "+15559988", "agent_id": "<YOUR_AGENT_ID>", "custom_variables": {"name": "Steve", "appointment_time": "tomorrow at 3:00 PM"}}'
    ```
*   **Expected Response (201 Created):**
    ```json
    {
      "call_id": "call_9921abcf",
      "status": "queued",
      "recipient": "+15559988"
    }
    ```

---

### Step 7: Register Campaign Webhooks
Set up real-time status updates:

1.  In the Agent settings, click the **Webhooks** tab.
2.  Add a webhook endpoint.
3.  Set the event filter to **Call Completed** (`call.completed`).
4.  Paste your n8n webhook receiver URL.
5.  Save the settings.

---

### Step 8: Construct n8n Database Synchronization
Configure n8n to update your database when calls complete:

1.  Add a **Webhook Node** listening for POST requests.
2.  Add an **IF Node** to evaluate the call outcome:
    *   Check: `{{ $json.extractions.attendance_confirmed }}` is equal to `true`.
3.  If **True**: Add an **Airtable** or **PostgreSQL** update node to mark the appointment status as **Confirmed**.
4.  If **False**: Add a node to mark it as **Cancelled/FollowUp**.
5.  Activate the n8n workflow.

---

### Step 9: End-to-End Campaign Run & Verification
1.  Run the API trigger from Step 6 using your own phone number as the recipient.
2.  Answer the call on your phone.
3.  Converse with the agent. Say: `"Yes, I will be there."`
4.  Wait for the call to hang up.
5.  Check your database: verify that the booking row for your phone number has been updated to **Confirmed**.
6.  Review the n8n execution log to confirm the webhook payload contained the correct transcripts and extraction fields.
