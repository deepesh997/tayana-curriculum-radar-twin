# Implementation Plan: Tools Hands-On Course
## Topic 2: Slack Integration (Team Notifications & Interactive Workflows)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Create a Sandbox Slack Workspace via Email on Deck](#step-1-create-a-sandbox-slack-workspace-via-email-on-deck)
*   [Step 2: Create a Custom App and Configure Permissions](#step-2-create-a-custom-app-and-configure-permissions)
*   [Step 3: Install the App and Retrieve Credentials](#step-3-install-the-app-and-retrieve-credentials)
*   [Step 4: Establish Webhook Listener and Challenge Handshake](#step-4-establish-webhook-listener-and-challenge-handshake)
*   [Step 5: Configure Events API for Message Tracking](#step-5-configure-events-api-for-message-tracking)
*   [Step 6: Register and Configure a Slash Command](#step-6-register-and-configure-a-slash-command)
*   [Step 7: Send Interactive Block Kit Layout Cards](#step-7-send-interactive-block-kit-layout-cards)
*   [Step 8: Handle Interactive Action Webhook Payloads](#step-8-handle-interactive-action-webhook-payloads)

---

This step-by-step configuration guide walks you through registering a dedicated testing Slack workspace using a temporary email address, configuring a custom bot application, setting up webhook listeners, and implementing slash commands and interactive buttons.

---

### Step 1: Create a Sandbox Slack Workspace via Email on Deck
To test Slack API administrative functions and install webhooks safely, create a new, isolated testing workspace.

1.  Open your browser and navigate to the [Email on Deck App](https://www.emailondeck.com).
2.  Complete the captcha and click **Get Email**. Copy the temporary email address. **Note:** Keep this browser tab open.
3.  In a new tab, navigate to [Slack Registration](https://slack.com/get-started). Click **Create a Workspace**.
4.  Paste the temporary email and click **Continue**.
5.  Return to the **Email on Deck** tab. Under *Inbox*, look for the email confirmation code from Slack. Copy the 6-digit code.
6.  Enter the verification code in Slack.
7.  Complete the setup fields:
    *   **What is the name of your company or team?** Type `Trainee Testing`
    *   **What is your team working on right now?** Type `Agent Project`
8.  Skip the invitation prompt. Click **Finish** to launch the Slack Web Client workspace dashboard.

---

### Step 2: Create a Custom App and Configure Permissions
Register a developer application to access Slack API credentials and configure scope allowances.

1.  In a new browser tab, navigate to [Slack API Apps Console](https://api.slack.com/apps). Log in with your temporary credentials if prompted.
2.  Click the **Create New App** button.
3.  In the popup dialog, choose **From scratch**.
4.  Configure the initial app settings:
    *   **App Name:** `WorkflowBot`
    *   **Development Slack Workspace:** Select `Trainee Testing` from the dropdown list.
5.  Click **Create App**.
6.  Under the **Features** section in the left sidebar, click **OAuth & Permissions**.
7.  Scroll down to the **Scopes** section. Locate **Bot Token Scopes**, click **Add an OAuth Scope**, and add the following 5 scopes:
    *   `chat:write` (Allows sending messages)
    *   `commands` (Allows registering slash commands)
    *   `channels:read` (Allows reading channel lists)
    *   `channels:join` (Allows bot to join public channels)
    *   `incoming-webhook` (Allows posting via custom webhooks)

---

### Step 3: Install the App and Retrieve Credentials
Install the configured bot application to generate authorizations.

1.  On the **OAuth & Permissions** page, scroll back to the top and click **Install to Workspace**.
2.  Review the permission requests. Click **Allow** to authorize the application.
3.  The page will reload showing the **Bot User OAuth Token**. Copy this key (starts with `xoxb-`).
4.  In the left sidebar navigation, click **Basic Information** (under Settings).
5.  Scroll to the **App Credentials** section. Find the **Signing Secret**. Click **Show** and copy the string value.

---

### Step 4: Establish Webhook Listener and Challenge Handshake
Before subscribing to Slack's real-time Event triggers, build a webhook endpoint capable of responding to Slack's registration verification challenge.

1.  In your workflow automation engine (e.g. n8n), create a new webhook route:
    *   **Method:** `POST`
    *   **Path:** `/slack/events`
2.  Add logic to handle the challenge handshake. If Slack sends a validation ping, the request body contains a `challenge` parameter. Your endpoint must immediately return the exact value of this parameter in `text/plain` or JSON body.
    *   **Conditional Check:** If request body contains parameter `challenge`, return response code `200` with response body:
        ```json
        {
          "challenge": "{{ $json.body.challenge }}"
        }
        ```
    *   Otherwise, process the event payload.
3.  Deploy and activate this webhook endpoint, making note of the public HTTPS URL (e.g. `https://your-domain.ngrok-free.app/webhook/slack/events`).

---

### Step 5: Configure Events API for Message Tracking
Link your webhook route to capture public channel message updates.

1.  Return to the Slack App Dashboard. In the left sidebar, click **Event Subscriptions** (under Features).
2.  Toggle **Enable Events** to **On**.
3.  In the **Request URL** field, paste your public webhook URL from Step 4.
4.  Wait for the indicator. Slack will immediately dispatch a validation ping. The status should change to a green **Verified** indicator.
5.  Scroll down to **Subscribe to bot events**. Click **Add Bot User Event**.
6.  Select the event: `message.channels` (Monitors messages posted in public channels).
7.  Click **Save Changes** at the bottom of the screen.
8.  If prompted with a banner at the top saying "reinstall your app", click the link to reinstall.

---

### Step 6: Register and Configure a Slash Command
Add a command interface that lets users request AI actions.

1.  In the left sidebar of the Slack App Dashboard, click **Slash Commands**.
2.  Click **Create New Command**.
3.  Configure the command settings:
    *   **Command:** `/agent-ask`
    *   **Request URL:** Paste your webhook URL (e.g. `https://your-domain.ngrok-free.app/webhook/slack/events` or configure a dedicated webhook route `/slack/commands`)
    *   **Short Description:** `Interact with the AI Assistant.`
    *   **Usage Hint:** `[Your question or command]`
4.  Click **Save**.
5.  Reinstall the application to the workspace if prompted.

*Handling Slash Command Callbacks:*
When a user types `/agent-ask draft a summary`, Slack sends a POST request with header `Content-Type: application/x-www-form-urlencoded`. Your route must:
1.  Verify the signature (`X-Slack-Signature`).
2.  Instantly respond with a `200 OK` status and confirmation payload within 3000ms:
    `{"text": "Processing your inquiry: 'draft a summary'..."}`
3.  Extract the `response_url` parameters.
4.  Run the backend task (such as triggering an LLM agent), then execute a POST request to the `response_url` with the final summary payload:
    `{"text": "Here is the summary generated by the agent: ..."}`.

---

### Step 7: Send Interactive Block Kit Layout Cards
Construct and dispatch an approval alert card.

To send a structured interactive message, make an authorized API call:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://slack.com/api/chat.postMessage`
*   **Headers:**
    *   `Authorization`: `Bearer xoxb-YOUR-BOT-TOKEN`
    *   `Content-Type`: `application/json; charset=utf-8`
*   **Request Body (JSON):**
    ```json
    {
      "channel": "C012345678",
      "text": "Review Draft Content",
      "blocks": [
        {
          "type": "section",
          "text": {
            "type": "mrkdwn",
            "text": "*Content Approval Required:*\nAn AI agent has drafted a customer response: \n>_\"Thank you for contacting support. We have initiated a replacement order #9988.\"_"
          }
        },
        {
          "type": "actions",
          "block_id": "approval_actions",
          "elements": [
            {
              "type": "button",
              "text": {
                "type": "plain_text",
                "text": "Approve Response"
              },
              "style": "primary",
              "action_id": "approve_draft",
              "value": "draft_id_5021"
            },
            {
              "type": "button",
              "text": {
                "type": "plain_text",
                "text": "Reject Response"
              },
              "style": "danger",
              "action_id": "reject_draft",
              "value": "draft_id_5021"
            }
          ]
        }
      ]
    }
    ```

---

### Step 8: Handle Interactive Action Webhook Payloads
Capture and parse callback responses when users click buttons on interactive cards.

1.  In the left sidebar of the Slack App Dashboard, click **Interactive Components**.
2.  Toggle **Interactivity** to **On**.
3.  In the **Request URL** field, paste your webhook endpoint URL (e.g. `https://your-domain.ngrok-free.app/webhook/slack/interactions`).
4.  Click **Save Changes**.
5.  In your webhook handler, decode incoming payloads:
    *   Slack dispatches interactive clicks as a POST request with body parameters containing a URL-encoded string named `payload`.
    *   URL-decode and parse the `payload` string to extract the JSON object.
    *   Isolate key parameters:
        *   `actions[0].action_id`: Identifies which button was clicked (`approve_draft` or `reject_draft`).
        *   `actions[0].value`: Contains the target draft ID (`draft_id_5021`).
        *   `user.id`: Identifies the Slack user who clicked the button.
        *   `response_url`: Use this to update or replace the interactive card with a confirmation message (e.g., sending `{"text": "Response Approved by <@user_id>!"}`).
