# Requirement Document: Tools Hands-On Course
## Topic 1: Unipile Integration (LinkedIn, WhatsApp, Instagram, Messenger)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_1/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Unipile Integration (LinkedIn, WhatsApp, Instagram, Messenger) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 15, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through integrating the Unipile unified API with workflow automation systems. Trainees will establish developer access to Unipile using a temporary testing email, connect multiple messaging accounts (LinkedIn, WhatsApp, Instagram, Messenger), configure real-time webhook endpoints, and build programmatic flows capable of checking account status, monitoring incoming message events, and dispatching outbound messages via unified REST endpoints.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a Unipile developer account using a temporary email from **Email on Deck** (`emailondeck.com`).
    *   Retrieving and configuring the Unipile API Bearer Access Token.
    *   Generating a Unipile Hosted Connection URL to link messaging channels (specifically LinkedIn, WhatsApp, Instagram, and Facebook Messenger).
    *   Configuring Unipile Webhooks to subscribe to real-time communication events (such as `message.received`).
    *   Parsing the unified incoming message JSON payloads (message text, sender details, chat ID, and source platform).
    *   Configuring API queries to check the connectivity status (`OK`, `CONNECTING`, `DISCONNECTED`) of linked accounts.
    *   Structuring dynamic REST payloads to send text messages back to chats via the Unipile unified endpoint.
*   **Out of Scope:**
    *   Implementing OAuth flow for custom white-labeled Unipile connection screens.
    *   Bypassing security measures or automated anti-spam protections on WhatsApp or LinkedIn.
    *   Sending rich media files (documents, audio, video) via the unified API.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to an API testing tool (Postman) or a workflow automation platform (n8n).
*   A public-facing HTTPS webhook URL (using n8n webhook, Hookdeck, or an ngrok tunnel pointing to a local workspace) to receive real-time events.
*   Temporary email access via the **Email on Deck** app to complete account registration without using personal/work emails.
*   Active accounts on at least one of the target platforms (e.g. a test LinkedIn, WhatsApp, or Instagram account) for end-to-end message verification.

---

### 4. Functional Requirements

Below are the key functional requirements that the Unipile integration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a Unipile Developer account using a temporary email address generated via the **Email on Deck** web tool. | High |
| **REQ-002** | Credential Extraction | The system configuration shall require the extraction of the Unipile workspace API Key and the DSN (Data Source Name) Endpoint URL from the developer panel. | High |
| **REQ-003** | Hosted Connection Link | The trainee shall construct an API call to generate a Hosted Connection URL for linking a target channel (LinkedIn, WhatsApp, Instagram, or Messenger). | High |
| **REQ-004** | Channel Activation | The trainee shall successfully scan/login to link their messaging account, verifying that the channel status changes to `OK`. | High |
| **REQ-005** | Status Querying | The system shall support querying active connections to retrieve the status list of all configured chat accounts. | High |
| **REQ-006** | Webhook Subscription | The trainee shall register a webhook subscription pointing to their automation receiver URL, listening for the `message.received` event. | High |
| **REQ-007** | Payload Parsing | The webhook receiver shall parse incoming JSON data to isolate the `message_id`, `chat_id`, `text` content, and origin `provider` type. | High |
| **REQ-008** | Outbound Unified Message | The trainee shall execute a unified POST request to send a text response back to the sender using the parsed `chat_id` and the workspace API credentials. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Bearer Token Auth | All REST requests directed to Unipile must include a standard Authorization header containing the Bearer token: `Authorization: Bearer <API_KEY>`. |
| **TR-002** | Unified API Routing | The outbound message endpoint must point to the unified chat route: `POST https://<dsn>.unipile.com/api/v1/chats/{chat_id}/messages`. |
| **TR-003** | Webhook Event Filter | The webhook configuration must specify a header or body filter limiting registered events to `message.received` (to avoid token exhaustion from duplicate notifications). |
| **TR-004** | Payload Body Structure | Outbound message requests must pass a JSON body with the parameter `text` containing the message string: `{"text": "Hello from unified API!"}`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how a unified API abstractly handles messaging channels with distinct proprietary structures, and how to receive/send messages programmatically. |
| **Automation Architect** | Operations designer | Needs to ensure the communication flows are robust, handle disconnected channels gracefully, and process webhook messages with low latency. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The temporary email addresses generated by **Email on Deck** are accepted by Unipile's email validation check during the registration flow.
*   **Assumption 2 (ASM-002):** The trainee's target messaging account has enough permissions to connect to third-party endpoints without instant security lockouts.
*   **Constraint 1 (CON-001):** Free developer accounts on Unipile may enforce throttling (rate limits) and limit the number of active connected accounts to a small pool (e.g. 2 concurrent connections).
*   **Constraint 2 (CON-002):** Email on Deck mailboxes are ephemeral; if the browser tab is closed, the address is permanently lost, requiring the registration steps to be completed in a single session.
*   **Constraint 3 (CON-003):** WhatsApp integration via Unipile requires the device to remain online (under standard web-client connection rules) for messages to sync successfully.
