# Implementation Plan: Tools Hands-On Course
## Topic 1: Unipile Integration (LinkedIn, WhatsApp, Instagram, Messenger)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Developer Account via Email on Deck](#step-1-register-a-developer-account-via-email-on-deck)
*   [Step 2: Retrieve API Credentials and Base URL](#step-2-retrieve-api-credentials-and-base-url)
*   [Step 3: Generate a Hosted Connection Link](#step-3-generate-a-hosted-connection-link)
*   [Step 4: Link a Social Platform Profile (WhatsApp / LinkedIn)](#step-4-link-a-social-platform-profile-whatsapp--linkedin)
*   [Step 5: Configure and Register the Webhook Endpoint](#step-5-configure-and-register-the-webhook-endpoint)
*   [Step 6: Parse Webhook Payloads and Reply Programmatically](#step-6-parse-webhook-payloads-and-reply-programmatically)
*   [Step 7: Advanced LinkedIn Invitation Tracking](#step-7-advanced-linkedin-invitation-tracking)
*   [Step 8: Retrieve Social Post Details for Monitoring](#step-8-retrieve-social-post-details-for-monitoring)
*   [Step 9: End-to-End Integration Verification](#step-9-end-to-end-integration-verification)

---

This step-by-step configuration guide walks you through registering a developer account using a temporary email address, generating a connection interface to link social platforms, and setting up an automated message reflection loop via webhooks and API endpoints.

---

### Step 1: Register a Developer Account via Email on Deck
To test the Unipile API without disclosing corporate or personal email credentials, we will use a temporary mailbox system.

1.  Open your web browser and navigate to the [Email on Deck App](https://www.emailondeck.com).
2.  Complete the security verification steps (CAPTCHA) on the home page.
3.  Click the **Get Email** button. A temporary email address (e.g. `somename@someinbox.com`) will be generated.
4.  Copy this email address to your clipboard. **Important:** Keep this browser tab open throughout the exercise; if you close it, your mailbox is gone.
5.  In a new browser tab, navigate to the [Unipile SignUp Portal](https://www.unipile.com/) (or their registration portal at `https://dashboard.unipile.com/registration`).
6.  Complete the registration form:
    *   **First Name:** `Trainee`
    *   **Last Name:** `Developer`
    *   **Email:** Paste the temporary email from your clipboard.
    *   **Password:** Choose a secure test password.
7.  Click **Sign Up**.
8.  Return to the **Email on Deck** browser tab. Under the *Inbox* section, look for the verification email sent by Unipile. (If it doesn't appear, wait 15–30 seconds and click the refresh icon).
9.  Open the email and click the confirmation link to activate your developer account.
10. Follow the onboarding questionnaire: select **Developer/Engineer** as your role, and choose **Sandbox/Education** as your primary project type.

---

### Step 2: Retrieve API Credentials and Base URL
Locate and secure the credentials required to authorize your API requests.

1.  Once logged into the Unipile Dashboard, navigate to the **API Keys** section in the left sidebar menu.
2.  Click **Generate Key** or **Create API Key**.
3.  Name your key: `HandsOnKey`.
4.  Copy the generated key string (this is your Bearer Access Token). Store it in a temporary text file, as it will only be displayed once.
5.  Look at the top of your dashboard to locate your workspace **DSN** or cluster base URL. It will follow this format:
    `https://<YOUR_DSN_PREFIX>.unipile.com` (for example: `https://api4.unipile.com` or `https://api1.unipile.com`). Copy this base URL.

---

### Step 3: Generate a Hosted Connection Link
To link LinkedIn, WhatsApp, or Instagram without building a front-end UI, we will call Unipile’s endpoint to get a pre-built Hosted Connection onboarding page.

We will use Postman or a workflow HTTP Request node to invoke this generation:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://<YOUR_DSN_PREFIX>.unipile.com/api/v1/users/link`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_API_KEY>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "api_url": "https://<YOUR_DSN_PREFIX>.unipile.com",
      "providers": ["linkedin", "whatsapp", "instagram", "facebook"],
      "name": "Trainee Workspace Connection",
      "expires_in": 3600
    }
    ```

1.  Execute the request.
2.  Locate the parameter `url` in the JSON response payload. It will look like this:
    `https://connect.unipile.com/connect?token=token_abc123...`
3.  Copy this URL.

---

### Step 4: Link a Social Platform Profile (WhatsApp / LinkedIn)
Activate a communication channel via the onboarding interface, monitor connection status visually on the Unipile dashboard, and query account state programmatically.

#### Option A: Linking WhatsApp (Recommended for testing speed)
1.  Open the connection link generated in Step 3 in a new browser tab.
2.  Select the **WhatsApp** provider icon.
3.  A QR Code will render on-screen.
4.  Open WhatsApp on your mobile phone, navigate to **Settings** -> **Linked Devices** -> **Link a Device**, and scan the QR code.
5.  Wait for synchronization to complete. Once finished, the screen will indicate success.

#### Option B: Linking LinkedIn
1.  Open the connection link in a browser tab.
2.  Select the **LinkedIn** provider icon.
3.  Enter your LinkedIn profile credentials (email and password) when prompted.
4.  If prompted, complete the 2-Factor Authentication (OTP code sent to your phone or registered email).
5.  Wait for the Unipile page to display "Connection Successful".

#### Visual Verification via the Unipile Dashboard
Once connected, navigate to the **Accounts** screen in your Unipile developer portal. You will see your accounts listed along with their live states:

![Unipile Accounts Dashboard](media/accounts_dashboard.png)

> **Unipile Accounts Dashboard Interface Details:**
> *   **Status Indicators:** The dashboard shows status counts indicating accounts that are `Running` (green), `Connecting` (blue), `Disconnected` (orange), or `Stopped` (red).
> *   **Accounts List:** Lists individual connected profiles (e.g. LinkedIn, WhatsApp, Instagram). For each, it displays the profile display name (e.g. `Samit Vajpayee`), a unique alphanumeric account ID used in API calls, the connection date, and the running state.
> *   **Session Management:** If a connection fails or expires, the status changes to `Disconnected`, rendering a `Login again` action button to easily re-authenticate.

#### Programmatic Verification via API
To confirm the connection status programmatically within your code or automation workflows, call the accounts list endpoint:

![Unipile API Reference - List all accounts](media/list_accounts_api.png)

*   **HTTP Method:** `GET`
*   **Endpoint URL:** `https://<YOUR_DSN_PREFIX>.unipile.com/api/v1/accounts`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_API_KEY>`
    *   `Accept`: `application/json`
*   **Query Parameters:**
    *   `cursor` (string, optional): A token for pagination purposes to get the next block of accounts.
    *   `limit` (integer, optional, default: 100): The number of items to return in the response payload (min 1, max 250).
*   **Expected Response (200 OK):**
    Returns an `AccountList` JSON payload containing an `items` array. Each entry provides account details, connection variables, and a status field containing `"OK"`.

---

### Step 5: Configure and Register the Webhook Endpoint
Set up a webhook to receive real-time notifications when your connected accounts receive new messages.

1.  Set up an HTTP Webhook receiver. If using a workflow system (like n8n):
    *   Add a **Webhook** trigger node.
    *   Set the HTTP Method to `POST`.
    *   Copy the generated production webhook URL (e.g. `https://your-workspace-n8n.com/webhook/receive-msg`).
2.  Use Postman or another API client to register this receiver with Unipile:
    *   **HTTP Method:** `POST`
    *   **Request URL:** `https://<YOUR_DSN_PREFIX>.unipile.com/api/v1/webhooks`
    *   **Headers:**
        *   `Authorization`: `Bearer <YOUR_API_KEY>`
        *   `Content-Type`: `application/json`
    *   **Body (JSON Raw):**
        ```json
        {
          "url": "https://your-workspace-n8n.com/webhook/receive-msg",
          "events": ["message.received"]
        }
        ```
3.  Send the request. The API response should return a success JSON confirmation with a unique webhook ID.

---

### Step 6: Parse Webhook Payloads and Reply Programmatically
Construct the automation flow to read incoming webhook payloads, check chat details, and send replies automatically.

To inspect or find target message threads and extract metadata (e.g. sender info, unread count, or provider source), you can query active chats:

![Unipile API Reference - List all chats](media/list_chats_api.png)

*   **HTTP Method:** `GET`
*   **Endpoint URL:** `https://<YOUR_DSN_PREFIX>.unipile.com/api/v1/chats`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_API_KEY>`
    *   `Accept`: `application/json`
*   **Query Parameters:**
    *   `unread` (boolean, optional): Set to `true` to filter and retrieve only unread chat threads.
    *   `cursor` (string, optional): A pagination cursor.
    *   `before` / `after` (string, optional): ISO 8601 datetime strings (e.g. `2025-12-31T23:59:59Z`) to filter threads updated around specific dates.
*   **Expected Response (200 OK):**
    Returns a `ChatList` JSON payload containing an `items` array of active chats. Each chat includes a unique chat `id` (e.g. `chat_555666777`), the parent `account_id`, and `provider` provider type.

#### Automatic Reflection Loop
1.  In your workflow editor (e.g. n8n), look at the incoming webhook payload schema. Standardize the output mapping.
2.  Add a routing node or **IF** condition to verify that the message is inbound (i.e. not sent by yourself).
    *   Check: `{{ $json.data.sender.id }}` is not equal to your own `account_id`.
3.  Add an **HTTP Request** action node connected to the **True** path of the IF condition. Configure it to send an automatic response:
    *   **HTTP Method:** `POST`
    *   **Request URL:** `https://<YOUR_DSN_PREFIX>.unipile.com/api/v1/chats/{{ $json.data.chat_id }}/messages`
    *   **Headers:**
        *   `Authorization`: `Bearer <YOUR_API_KEY>`
        *   `Content-Type`: `application/json`
    *   **Body (JSON Raw):**
        ```json
        {
          "text": "Hello! This is a message from the automated Unipile system. We received your request: '{{ $json.data.text }}'."
        }
        ```
4.  Save and activate the workflow.

---

### Step 7: Advanced LinkedIn Invitation Tracking
For business outbound pipelines (specifically LinkedIn marketing or recruiting workflows), you can track sent invitations to check pending requests.

![Unipile API Reference - List all invitations sent](media/list_invitations_api.png)

*   **HTTP Method:** `GET`
*   **Endpoint URL:** `https://<YOUR_DSN_PREFIX>.unipile.com/api/v1/users/invite/sent`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_API_KEY>`
    *   `Accept`: `application/json`
*   **Query Parameters:**
    *   `account_id` (string, **required**): The unique ID of the LinkedIn connection executing the query.
    *   `cursor` (string, optional): Pagination marker.
    *   `limit` (integer, optional): Maximum items per page.
*   **Expected Response (200 OK):**
    Returns an `InvitationList` representing invitations that are currently pending. Contains parameters like `id`, `invited_user` metadata, the invitation sent timestamp, and the original custom connection message (`invitation_text`).

---

### Step 8: Retrieve Social Post Details for Monitoring
To build monitoring automations (like agents that read post content, analyze sentiment, or fetch social metrics), you can retrieve specific post details using the posts endpoint.

![Unipile API Reference - Retrieve a post](media/retrieve_post_api.png)

*   **HTTP Method:** `GET`
*   **Endpoint URL:** `https://<YOUR_DSN_PREFIX>.unipile.com/api/v1/posts/{post_id}`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_API_KEY>`
    *   `Accept`: `application/json`
*   **Path Parameters:**
    *   `post_id` (string, **required**): The unique post identifier. For LinkedIn, if the source URL represents an activity, supply the numeric activity ID (e.g. `7332661864792854528`).
*   **Query Parameters:**
    *   `account_id` (string, **required**): The account ID query token.
*   **Expected Response (200 OK):**
    Returns the post object containing `provider`, `social_id`, `text` body content, `reaction_counter`, `comment_counter`, and the `author` detail payload.

---

### Step 9: End-to-End Integration Verification
1.  Use an external phone or profile (e.g., a friend's WhatsApp or a secondary test LinkedIn account) to send a message to your connected profile.
2.  Message content: `"Test unified API reflection"`.
3.  Check the webhook execution logs in your automation workflow system. Confirm:
    *   The webhook triggered successfully.
    *   The payload extracted `"Test unified API reflection"` and isolated the correct `chat_id`.
    *   The outbound HTTP POST request returned a status code of `201 Created` or `200 OK`.
4.  Open the external sender profile and verify they received the auto-reply:
    `"Hello! This is a message from the automated Unipile system. We received your request: 'Test unified API reflection'."`
