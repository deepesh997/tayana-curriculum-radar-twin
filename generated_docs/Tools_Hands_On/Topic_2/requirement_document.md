# Requirement Document: Tools Hands-On Course
## Topic 2: Slack Integration (Team Notifications & Interactive Workflows)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Slack Integration (Team Notifications & Interactive Workflows) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 15, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through integrating Slack with automated workflow systems. Trainees will establish a dedicated testing Slack workspace using temporary credentials, register a developer application, configure bot user permissions, construct rich interactive block layout messages, process user response payloads from block actions, parse inbound Slash Commands, and bind Events API triggers to run background actions.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a new Slack Workspace using a temporary email address generated via **Email on Deck** (`emailondeck.com`).
    *   Creating a custom Slack Application on `api.slack.com` and setting Bot Scopes (`chat:write`, `commands`, `channels:read`, `channels:join`).
    *   Retrieving the Bot User OAuth Token (`xoxb-`) and the Webhook/Signing Secret.
    *   Structuring Slack **Block Kit** JSON layouts containing section blocks, actions blocks, and interactive buttons (Approve / Reject).
    *   Configuring n8n / Postman or a custom HTTP receiver to accept Slack Interactive Component payloads, parsing `action_id`, `block_id`, and `value`.
    *   Configuring a Slack Slash Command (e.g. `/agent-ask`) and handling its incoming URL parameters.
    *   Setting up the Slack Events API (subscribing to `message.channels`) to trigger workflows upon detecting user keywords in channels.
*   **Out of Scope:**
    *   Publishing apps to the public Slack App Directory.
    *   Managing multi-tenant Enterprise Grid admin configurations.
    *   Implementing custom socket-mode connections (standard HTTP webhook receiver mode will be used).

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to an API testing tool (Postman) or a workflow automation platform (n8n).
*   A public-facing HTTPS webhook URL (using n8n webhook or an ngrok tunnel pointing to a local workspace) to receive real-time Slack payloads.
*   Temporary email access via the **Email on Deck** app to complete Slack Workspace registration without using personal/work emails.
*   Administrative rights on the newly created Slack workspace to install and authorize the test application.

---

### 4. Functional Requirements

Below are the key functional requirements that the Slack integration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Workspace Setup | The trainee shall register a new Slack Workspace using a temporary email address generated via the **Email on Deck** web tool. | High |
| **REQ-002** | App Registration | The trainee shall register a developer application on the Slack App Portal, extracting the Bot Token and Signing Secret. | High |
| **REQ-003** | Scope Configuration | The application configuration shall define the required Bot Token Scopes: `chat:write`, `commands`, `channels:read`, `channels:join`, and `incoming-webhook`. | High |
| **REQ-004** | Notification Delivery | The system shall support sending rich text messages to designated channel IDs using the Bot Token. | High |
| **REQ-005** | Block Kit Layout | The trainee shall construct and send a Block Kit message containing interactive action buttons (Approve / Reject) with defined `action_id` values. | High |
| **REQ-006** | Action Callback Handling | The webhook receiver shall parse interactive button clicks, capturing the clicker's `user.id`, the `action_id`, and returning a confirmation response. | High |
| **REQ-007** | Slash Command Processing | The system shall parse incoming payloads from a `/agent-ask` Slash Command, returning an immediate confirmation response within 3000ms. | High |
| **REQ-008** | Events API Listening | The app shall process `message.channels` Events API payloads, triggering background actions when specific query terms (e.g. `help`) are written. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Bot Token Auth | All Slack Web API requests must include a standard Authorization header containing the bot token: `Authorization: Bearer xoxb-YOUR-BOT-TOKEN`. |
| **TR-002** | Signature Verification | The webhook receiver should validate the authenticity of incoming Slack requests using the Signing Secret, verifying headers `X-Slack-Signature` and `X-Slack-Request-Timestamp`. |
| **TR-003** | Block Kit Schema | Interactive message JSON payloads must conform to the Slack Block Kit schema: `{"channel": "...", "blocks": [{"type": "section", "text": {...}}, {"type": "actions", "elements": [...]}]}`. |
| **TR-004** | Response URL Timeout | Slash Command callbacks must return a `200 OK` response within 3000ms. Asynchronous operations must use the parameter `response_url` provided in the payload body to publish deferred responses. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to interface with Slack's APIs, construct interactive buttons, verify signatures, and programmatically handle interactive responses. |
| **Integration Developer** | Systems Engineer | Needs to understand Slack app permissions, webhook callback latency, and parsing structures to build corporate alerting and operational automations. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Slack allows workspace creation using temporary domains generated by Email on Deck without invoking advanced fraud blocklists.
*   **Assumption 2 (ASM-002):** The trainee's workspace has channel-invite controls configured to allow third-party bot app installations.
*   **Constraint 1 (CON-001):** Slack Web API endpoints are subject to rate limits; bulk notification routines must throttle requests to avoid HTTP `429 Too Many Requests`.
*   **Constraint 2 (CON-002):** Slack requires the Webhook URL for Interactive Components and Events API to respond with a `200 OK` containing the `challenge` parameter during initial validation.
*   **Constraint 3 (CON-003):** The temporary workspace is an isolated sandbox environment; integrations cannot talk to external private organizational workspaces.
