# Concept Guide: Tools Hands-On Course
## Topic 22: Meta Integration (Social Media & Ads Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_22/test_plan.md)

---

This concept guide details Meta Graph API architectures, token permissions, WhatsApp template structures, and webhook verification handshakes.

---

### 1. Multi-Channel Meta API Architecture
The Meta Graph API organizes data as a graph of nodes (representing objects like Pages, Ad Accounts, or Users) connected by edges (representing relationships, like Page Messages or Ad Insights).

```mermaid
graph TD
    subgraph Client Application
        n8n[n8n Workflow Engine]
    end
    subgraph Meta Graph API Gateway
        API[Graph API v20.0]
        Webhooks[Webhook Subscription Engine]
    end
    subgraph Meta Platforms
        WA[WhatsApp Business API]
        Messenger[Facebook Page Messenger]
        Ads[Meta Ads Insights Node]
        Leads[Lead Ads Form Node]
    end

    n8n -->|1. GET /ad_account/insights| API
    n8n -->|2. POST /phone_number/messages| API
    API -->|3. Fetch Metrics| Ads
    API -->|4. Dispatch Template| WA
    Messenger -->|5. User message webhook event| Webhooks
    Leads -->|6. Lead Form submitted webhook event| Webhooks
    Webhooks -->|7. Verify GET handshake| n8n
    Webhooks -->|8. POST event payload| n8n
```

---

### 2. Core Concepts & Definitions

#### 2.1 Graph API Node-Edge Model
*   **Node:** A unique object with its own ID (e.g. `123456` representing a Page).
*   **Edge:** A connection between nodes (e.g. `123456/conversations` to fetch a Page's messages).

#### 2.2 Token Scopes & Permissions
To access user data or perform actions on their behalf, your app must request specific scopes:
*   `pages_messaging`: Allows reading and replying to Page Messenger chats.
*   `whatsapp_business_messaging`: Allows sending messages via the WhatsApp Business API.
*   `ads_read`: Allows querying ad spend and performance metrics.
*   `leads_retrieval`: Allows fetching details from Facebook Lead Forms.

#### 2.3 Webhook Verification Handshake
Before Meta routes event payloads to your server, it verifies ownership of the webhook URL:
1.  Meta sends a **GET** request to your webhook URL containing query parameters: `hub.mode=subscribe`, `hub.verify_token=your_token`, and `hub.challenge=random_string`.
2.  Your server must check that `hub.verify_token` matches your configuration, and return the `hub.challenge` string as the plain text response.
3.  Once verified, Meta will begin posting event payloads to that URL.

#### 2.4 WhatsApp Template Messaging
To prevent spam, WhatsApp requires businesses to use pre-approved templates for outgoing messages to users outside the 24-hour customer service window. Templates contain text blocks with placeholders (e.g. `Hello {{1}}, your order {{2}} is confirmed`).

---

### 3. API Payload Structuring
Standard formats for API requests and webhook handshakes:

#### 3.1 Send WhatsApp Template (POST)
*   Endpoint: `POST https://graph.facebook.com/v20.0/{phone_number_id}/messages`
*   Body:
    ```json
    {
      "messaging_product": "whatsapp",
      "to": "+15550199",
      "type": "template",
      "template": {
        "name": "welcome_confirmation",
        "language": { "code": "en_US" }
      }
    }
    ```

#### 3.2 Webhook Verification Request (GET query params)
```http
hub.mode=subscribe&hub.challenge=1158201201&hub.verify_token=my_secret_token_123
```
*Expected plain text response:* `1158201201`
