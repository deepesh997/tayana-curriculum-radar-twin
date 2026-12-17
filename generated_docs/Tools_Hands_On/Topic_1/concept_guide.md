# Concept Guide: Tools Hands-On Course
## Topic 1: Unipile Integration (LinkedIn, WhatsApp, Instagram, Messenger)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/test_plan.md)

---

This concept guide explores how unified messaging APIs streamline multi-channel communication by abstracting proprietary APIs into a single endpoint layout. We will focus on Unipile's backend architecture, authentication mechanisms, webhook pipeline, and channel-specific operational rules.

---

### 1. The Unified API Paradigm
In traditional automation, integrating with multiple communication platforms (LinkedIn, WhatsApp, Instagram, and Facebook Messenger) requires registering developer accounts with every provider, navigating separate OAuth flows, parsing different JSON message schemas, and managing multiple API clients.

A **Unified API** like Unipile acts as an intermediary bridge:

```mermaid
graph TD
    subgraph Client Application
        App[Automation Engine / Script]
    end
    subgraph Unified API Gateway
        Uni[Unipile Gateway]
    end
    subgraph Social Messaging Platforms
        LI[LinkedIn API]
        WA[WhatsApp Web Sync]
        IG[Instagram DM Graph API]
        FB[Messenger Graph API]
    end

    App -->|Single JSON Schema & Bearer Token| Uni
    Uni -->|Platform Protocol Translator| LI
    Uni -->|Platform Protocol Translator| WA
    Uni -->|Platform Protocol Translator| IG
    Uni -->|Platform Protocol Translator| FB
```

By presenting a standardized interface, the client application only needs to make a single API request structure (e.g. `POST /api/v1/chats/{chat_id}/messages`) and Unipile handles the transformation logic required to deliver that message to the respective platform.

---

### 2. Authentication Protocol
Unipile utilizes a standard **Bearer Token** authentication mechanism for administrative and sending operations. 

- **Access Token:** Generated within the Unipile Developer Dashboard.
- **DSN (Data Source Name):** Every Unipile workspace runs on a specific hosting region or cluster, giving you a custom endpoint domain format: `https://<dsn-prefix>.unipile.com`.
- **Request Header:** To execute authorized requests, the access token must be passed in the `Authorization` request header:
  ```http
  Authorization: Bearer YOUR_UNIPILE_ACCESS_TOKEN
  ```

---

### 3. Account Status Management
Since third-party networks regularly expire login tokens, enforce security validations, or require active client sessions, Unipile monitors the live connection status of each linked social account. Automations must query or observe these statuses to prevent sending failures.

Unipile defines standard status codes for connected accounts:

*   **`OK`:** The account is successfully connected and authenticated. Operations can proceed.
*   **`CONNECTING`:** The gateway is initiating a connection or performing synchronization.
*   **`DISCONNECTED`:** The session has expired or been terminated by the provider. Requires re-authentication.
*   **`CHECKING`:** The system is validating the connection state.

Automations should query account statuses using the accounts endpoint (`GET /api/v1/accounts`) to verify health before executing bulk or critical message notifications.

---

### 4. Webhook Architecture & Event Processing
Instead of polling the Unipile API to check if new messages have arrived, Unipile uses **Webhooks** to push events immediately to your automation endpoint.

#### 4.1 Webhook Registration
To activate real-time tracking, you register an HTTPS webhook URL and select the events you wish to monitor. The primary event for chat monitoring is:
- **`message.received`:** Triggers when a new message is received from a contact on any connected channel.

#### 4.2 Webhook JSON Payload Schema
When a message arrives, Unipile dispatches a POST request to your webhook URL containing a structured JSON body:

```json
{
  "event": "message.received",
  "account_id": "acc_12345abcdef",
  "data": {
    "message_id": "msg_987654321",
    "chat_id": "chat_555666777",
    "text": "Hello, I am interested in your services.",
    "sender": {
      "id": "user_abc123",
      "display_name": "Jane Doe",
      "username": "janedoe_profile"
    },
    "timestamp": "2026-07-15T11:45:00.000Z",
    "provider": "linkedin"
  }
}
```

By standardizing the properties (like `data.chat_id`, `data.text`, and `data.provider`), the downstream automation logic can run platform-agnostically.

---

### 5. Channel-Specific API Rules & Constraints
Even though the unified API abstracts communication, developers must respect the underlying platforms' terms, limits, and behavior guidelines.

#### 5.1 LinkedIn API Rules
*   **Anti-Spam & Limits:** LinkedIn strictly limits connection requests and automated outbound messaging frequencies. Exceeding daily thresholds (e.g. sending more than 50 outbound messages per day on free/trial accounts) can lead to temporary profile lockouts.
*   **Plain Text Only:** Direct messaging on LinkedIn through external APIs is typically restricted to plain text content. Rich formatting, markdown, and embedded interactive components are not supported and are stripped out.

#### 5.2 WhatsApp Web Sync Rules
*   **On-premises/Device Status:** When linking a personal or business WhatsApp account using Unipile's Web QR Code authentication, the linked phone must remain connected to the internet periodically to allow message synchronization. If the device remains offline for more than 14 days, the account state transitions to `DISCONNECTED`.
*   **Message Formatting:** Bold text must use asterisks (`*text*`), italic text uses underscores (`_text_`), and strikethroughs use tildes (`~text~`).

#### 5.3 Instagram & Facebook Messenger Rules
*   **24-Hour Messaging Window:** Under Meta developer policies, businesses have a strict 24-hour window to respond to a customer's message. Outbound messages sent outside this window via API nodes will fail unless they contain a recognized message tag (e.g. shipping updates).
*   **Opt-in Policies:** Customers must initiate the conversation with the business account before the API is allowed to send outbound messages. Cold messaging is blocked.
