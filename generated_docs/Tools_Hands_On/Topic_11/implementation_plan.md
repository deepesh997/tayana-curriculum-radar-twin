# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 11: Apollo Integration (B2B Sales Prospecting & Email Sequencing)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register an Apollo Developer Account](#step-1-register-an-apollo-developer-account)
*   [Step 2: Connect a Test Mailbox](#step-2-connect-a-test-mailbox)
*   [Step 3: Create an Email Sequence (Campaign)](#step-3-create-an-email-sequence-campaign)
*   [Step 4: Extract the API Access Key](#step-4-extract-the-api-access-key)
*   [Step 5: Verify API Authentication (POST)](#step-5-verify-api-authentication-post)
*   [Step 6: Execute People Search Query (POST)](#step-6-execute-people-search-query-post)
*   [Step 7: Enroll Discovered Contacts in Sequence (POST)](#step-7-enroll-discovered-contacts-in-sequence-post)
*   [Step 8: Configure Campaign Open Webhooks](#step-8-configure-campaign-open-webhooks)
*   [Step 9: Construct n8n Automation & Verification](#step-9-construct-n8n-automation--verification)

---

This step-by-step guide walks you through setting up an Apollo account, connecting a mailbox, creating an email campaign, and programmatically discovering and enrolling B2B leads.

---

### Step 1: Register an Apollo Developer Account
Register a free account to access Apollo's prospecting database:

1.  Open your browser and navigate to [Apollo Sign Up](https://www.apollo.io/).
2.  Sign up using Google or business email.
3.  Verify your email and complete the profile onboarding steps.

---

### Step 2: Connect a Test Mailbox
To send campaign emails, connect a test mailbox:

1.  In your Apollo portal, go to **Settings** (gear icon) -> **Emails** -> **Connected Mailboxes**.
2.  Click **Link Mailbox**.
3.  Sign in with your test Gmail or Outlook account. Allow permissions.
4.  Confirm the status shows as **Connected**.

---

### Step 3: Create an Email Sequence (Campaign)
Create the sequence where your program will send leads:

1.  Click **Engage** in the left sidebar menu, then select **Sequences**.
2.  Click **New Sequence** -> **Start from scratch**.
3.  Name it: `SDR Cold Outreach Campaign`.
4.  Add a step:
    *   Type: **Email**.
    *   Subject: `Quick question regarding engineering scaling`
    *   Body:
        `"Hi {{first_name}}, noticed you manage engineering at {{organization}}. Wanted to check how you handle cloud scaling. Best, SDR"`
5.  Save and set the sequence to **Active**.
6.  Locate the campaign ID in the page URL:
    `https://app.apollo.io/#/sequences/<CAMPAIGN_ID>` (e.g. `65ab129f1b`). Copy this ID.

---

### Step 4: Extract the API Access Key
Locate your developer API credentials:

1.  Navigate to **Settings** -> **Integrations** -> **API**.
2.  Click **Create New Key**.
3.  Name the key `SDR-Automation-Key` and copy the generated token.

---

### Step 5: Verify API Authentication (POST)
Test your API key using Postman or cURL:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.apollo.io/v1/auth/health`
*   **Headers:**
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "api_key": "<YOUR_APOLLO_API_KEY>"
    }
    ```
*   **Expected Response (200 OK):**
    ```json
    {
      "status": "healthy"
    }
    ```

---

### Step 6: Execute People Search Query (POST)
Search for target CTOs at SaaS organizations.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.apollo.io/v1/people/search`
*   **Headers:**
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "api_key": "<YOUR_APOLLO_API_KEY>",
      "q_organization_domains": ["stripe.com", "slack.com"],
      "person_titles": ["CTO", "VP of Engineering"],
      "per_page": 5
    }
    ```
*   **Expected Response (200 OK):**
    ```json
    {
      "people": [
        {
          "id": "65ab0129fd8b120",
          "first_name": "Jane",
          "last_name": "Doe",
          "email": "jane@stripe.com",
          "email_status": "verified",
          "organization": { "name": "Stripe" }
        }
      ]
    }
    ```
    *Copy the returned contact `id` value for Step 7.*

---

### Step 7: Enroll Discovered Contacts in Sequence (POST)
Add the discovered contact to your outreach sequence:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.apollo.io/v1/emailer_campaigns/<YOUR_CAMPAIGN_ID>/add_contact_ids`
*   **Headers:**
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "api_key": "<YOUR_APOLLO_API_KEY>",
      "contact_ids": ["65ab0129fd8b120"]
    }
    ```
*   **Expected Response (200 OK):**
    ```json
    {
      "emailer_campaign": {
        "id": "65ab129f1b",
        "name": "SDR Cold Outreach Campaign",
        "num_contacts": 1
      }
    }
    ```

---

### Step 8: Configure Campaign Open Webhooks
Set up webhooks to trigger when contacts open your emails:

1.  In the API settings tab of the dashboard, locate the **Webhooks** section.
2.  Click **Add Webhook**.
3.  Set the event trigger to **Email Open** (`email.opened`).
4.  Paste your n8n public webhook URL (e.g. `https://your-n8n.com/webhook/apollo-opens`).
5.  Save the webhook.

---

### Step 9: Construct n8n Automation & Verification
1.  **Webhook Trigger:** Set method to `POST`.
2.  **HTTP Request Node (Fetch Contacts):** Retrieve lead details.
3.  **Google Sheets Node:** Save the lead's name, email, and open status.
4.  **Verification Run:** Send the API requests, verify that the lead shows as enrolled in the Apollo campaign dashboard, and check the n8n execution log to confirm the webhook fires when the test email is opened.
