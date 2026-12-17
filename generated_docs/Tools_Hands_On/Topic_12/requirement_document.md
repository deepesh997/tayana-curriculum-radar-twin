# Requirement Document: Tools Hands-On Course
## Topic 12: Bolna.ai Integration (AI Voice Calling Automation)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 12 - Bolna.ai Integration (AI Voice Calling Automation) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building an AI-powered automated outbound calling pipeline. Trainees will establish developer access on Bolna.ai, configure a conversational voice agent task, trigger personalized calls programmatically using REST APIs, capture customer speech confirmations, and parse call outcome metrics (attendance, rescheduling requests, transcripts) to sync with CRM systems.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a Bolna.ai account and retrieving developer credentials.
    *   Creating a voice agent instance and writing steering system prompts.
    *   Configuring dynamic placeholders (e.g. name, appointment date) to customize speech paths.
    *   Triggering outbound calls programmatically via POST REST endpoints.
    *   Configuring webhook settings to listen for completion signals (`call.completed`).
    *   Retrieving and parsing post-call transcripts and structured extraction variables.
    *   Syncing confirmation parameters (confirm, cancel, reschedule) to booking databases.
*   **Out of Scope:**
    *   Configuring custom SIP trunks or purchasing phone numbers directly.
    *   Developing custom speech-to-text (STT) models or training voice synthesis models locally.
    *   Linking automated voice calls to cold-marketing telemarketing lines.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to Postman, cURL, or a workflow automation platform (n8n).
*   A valid phone number to receive test calls during simulation runs.
*   An active sandbox database or spreadsheet acting as the company CRM database.
*   Basic understanding of API headers, webhooks, and JSON data handling.

---

### 4. Functional Requirements

Below are the key functional requirements that the Bolna.ai voice calling exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a developer account on Bolna.ai and locate their API key. | High |
| **REQ-002** | Agent Configuration | The trainee shall configure an outbound agent, specifying voice synthesis styles and system prompts. | High |
| **REQ-003** | Template Setup | The system shall map custom variables (`{{name}}`, `{{appointment_time}}`) to dynamically shape conversational speech. | High |
| **REQ-004** | Call Trigger | The trainee shall trigger an outbound phone call programmatically via POST REST request. | High |
| **REQ-005** | Dialogue Management | The agent shall steer conversation to confirm attendance (Yes, No, or Request Reschedule). | High |
| **REQ-006** | Webhook Notification | The Bolna.ai service shall post a JSON payload to the webhook receiver when a call completes. | High |
| **REQ-007** | Data Extraction | The webhook payload shall deliver structured fields indicating the customer's intent (e.g. `confirmed: true`). | High |
| **REQ-008** | CRM Update | The system shall update booking database rows with confirmation values. | High |
| **REQ-009** | Rate-Limit Handling | The workflow must incorporate retries with exponential backoffs to manage 429 rate limit triggers. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Authentication | Access must validate using standard token headers: `Authorization: Bearer <BOLNA_API_KEY>`. |
| **TR-002** | REST Endpoints | Outbound runs must invoke: `POST https://api.bolna.ai/v1/calls` and query details: `GET https://api.bolna.ai/v1/calls/{callId}`. |
| **TR-003** | Webhook Payload Schema | Completion webhooks must post a JSON payload containing `call_id`, `status`, `duration`, `transcript`, and `extractions`. |
| **TR-004** | Voice Configuration | The agent configuration must map properties specifying engine (e.g. ElevenLabs), voice model, and temperature. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to trigger voice calls programmatically, configure prompts, listen to webhooks, and map speech transcripts to databases. |
| **Operations Manager** | Customer engagement lead | Needs an automated pipeline to handle appointment reminders, reduce no-shows, and update booking calendars without manual calls. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Customers answer call prompts and state their attendance intentions clearly.
*   **Assumption 2 (ASM-002):** The trainee's target phone number is capable of receiving calls from US-based virtual numbers.
*   **Constraint 1 (CON-001):** Free trial accounts are restricted to low parallel call lines and a small credit pool.
*   **Constraint 2 (CON-002):** Speech delay or packet loss during calls can trigger overlapping dialogs, reducing accuracy.
