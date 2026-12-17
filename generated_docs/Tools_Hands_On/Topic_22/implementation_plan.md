# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 22: Meta Integration (Social Media & Ads Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Meta Developer Application](#step-1-register-a-meta-developer-application)
*   [Step 2: Generate Access Tokens and Scopes](#step-2-generate-access-tokens-and-scopes)
*   [Step 3: Verify App Connectivity in Graph Explorer](#step-3-verify-app-connectivity-in-graph-explorer)
*   [Step 4: Configure WhatsApp Business Sandbox](#step-4-configure-whatsapp-business-sandbox)
*   [Step 5: Send WhatsApp Template Message via API (POST)](#step-5-send-whatsapp-template-message-via-api-post)
*   [Step 6: Set up Webhook Verification Handshake](#step-6-set-up-webhook-verification-handshake)
*   [Step 7: Capture Real-time Facebook Lead Submissions](#step-7-capture-real-time-facebook-lead-submissions)
*   [Step 8: Construct n8n Meta Customer Engagement Flow](#step-8-construct-n8n-meta-customer-engagement-flow)
*   [Step 9: End-to-End Workflow Verification](#step-9-end-to-end-workflow-verification)

---

This step-by-step guide walks you through registering a Meta Developer App, generating access tokens, sending WhatsApp messages, configuring webhook handshakes, and automating Lead Ad notifications.

---

### Step 1: Register a Meta Developer Application
Create your developer profile:

1.  Navigate to the [Meta Developers Portal](https://developers.facebook.com/).
2.  Log in with your Facebook account and click **Create App**.
3.  Select **Other** -> **Business** app type.
4.  Name the app: `Dev-Engagement-Platform`.
5.  Link your Meta Business Account if prompted, and click **Create App**.

---

### Step 2: Generate Access Tokens and Scopes
Locate your access credentials:

1.  In your App Dashboard, navigate to the **Graph API Explorer** (tools menu).
2.  In the User/Page dropdown, select your Facebook Page.
3.  Add the required scopes to the request builder:
    *   `pages_show_list`
    *   `pages_read_engagement`
    *   `pages_messaging`
    *   `whatsapp_business_messaging`
    *   `ads_read`
4.  Click **Generate Access Token**.
5.  Copy the token value (e.g. `EAAG...`). Save it in a text file.

---

### Step 3: Verify App Connectivity in Graph Explorer
Test credentials using a simple GET query:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://graph.facebook.com/v20.0/me`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_ACCESS_TOKEN>`
*   **Expected Response (200 OK):**
    ```json
    {
      "name": "Developer Test Page",
      "id": "1208930129"
    }
    ```

---

### Step 4: Configure WhatsApp Business Sandbox
Set up the WhatsApp testing environment:

1.  In the left sidebar of your App Dashboard, click **Add Product** and select **WhatsApp**.
2.  Go to the **API Setup** page.
3.  Copy the **Phone Number ID** (e.g. `1028913982`) and **WhatsApp Business Account ID**.
4.  In the **To** field, add your personal phone number as a sandbox target number. Follow the verification steps on your phone.

---

### Step 5: Send WhatsApp Template Message via API (POST)
Send a welcome template message programmatically using Postman or cURL:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://graph.facebook.com/v20.0/<YOUR_PHONE_NUMBER_ID>/messages`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_ACCESS_TOKEN>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "messaging_product": "whatsapp",
      "to": "<YOUR_VERIFIED_SANDBOX_NUMBER>",
      "type": "template",
      "template": {
        "name": "hello_world",
        "language": {
          "code": "en_us"
        }
      }
    }
    ```
*   **Expected Response (200 OK):**
    ```json
    {
      "messaging_product": "whatsapp",
      "contacts": [
        { "input": "<YOUR_NUMBER>", "wa_id": "<YOUR_WA_ID>" }
      ],
      "messages": [
        { "id": "wamid.HBgLM..." }
      ]
    }
    ```
    *Verify that the template message arrives on your phone.*

---

### Step 6: Set up Webhook Verification Handshake
Configure your server to respond to Meta's verification requests:

1.  In your App Dashboard, under **Webhooks**, select **Page** from the dropdown menu and click **Subscribe to this topic**.
2.  Set the Callback URL to your n8n webhook receiver.
3.  Set the Verification Token to a secure string (e.g. `meta_secret_verification_token_123`).
4.  Configure n8n to respond to the GET verification request:
    *   Add a **Webhook Node** listening for GET requests.
    *   Add a **Code Node** to verify the token:
        ```javascript
        const query = $input.first().json.query;
        if (query['hub.verify_token'] === 'meta_secret_verification_token_123') {
          return [{ json: {
            response: query['hub.challenge']
          } }];
        }
        return [{ json: { response: 'verification_failed' } }];
        ```
    *   Set the Webhook node's response option to return the code node's output as plain text.
5.  Click **Verify and Save** in the Meta Developer Console.

---

### Step 7: Capture Real-time Facebook Lead Submissions
1.  Under your app Webhooks dashboard, select **Lead Gen** from the dropdown and subscribe to the `leads` field.
2.  When a lead form is submitted, Meta will send a POST request containing:
    ```json
    {
      "entry": [{
        "changes": [{
          "field": "leads",
          "value": {
            "leadgen_id": "lead_39829108",
            "form_id": "form_102891"
          }
        }]
      }]
    }
    ```
3.  Add an **HTTP Request Node** to your n8n workflow to fetch the full lead details using the `leadgen_id`:
    *   **Method:** `GET`
    *   **URL:** `https://graph.facebook.com/v20.0/{{ $json.leadgen_id }}?access_token=<YOUR_TOKEN>`
4.  Add a **PostgreSQL Node** to save the lead's name and contact details to your CRM table.

---

### Step 8: Construct n8n Meta Customer Engagement Flow
Assemble the multi-channel workflow:

1.  Create a workflow in n8n containing the Webhook node from Step 6.
2.  Add a **Switch Node** to check the incoming webhook event:
    *   Condition: If `leadgen_id` is present, route to the Lead Capture flow (Step 7).
    *   Condition: If `message` is present, route to the Page Messenger flow.
3.  For Page Messenger events: add an **HTTP Request Node** to send a reply back to the user via the Page Conversations API.
4.  Activate the n8n workflow.

---

### Step 9: End-to-End Workflow Verification
1.  Use the **Lead Ads Testing Tool** in the Meta Developer portal to submit a mock lead form.
2.  Verify the webhook fires and n8n fetches the lead details.
3.  Check your CRM database: verify the mock lead is written successfully.
