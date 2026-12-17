# Requirement Document: Retell AI Hands-On Beginner Course
## Topic 9: Telephony Integrations (Twilio/Vonage)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Telephony Integrations (Twilio/Vonage) |
| **Course** | Retell AI - Hands On Beginner Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to connect external Twilio and Vonage carrier accounts to Retell AI. This allows organizations to manage outbound and inbound routing on their own carrier (Bring Your Own Carrier - BYOC). Trainees will learn how to input credentials (Account SIDs, Auth Tokens, API keys), route incoming voice calls using Webhook Handshakes and Voice URL mapping, and configure TwiML bin settings to stream audio data to Retell's WebSocket servers.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Locating and retrieving API credentials from Twilio (Account SID and Auth Token) and Vonage (API Key and API Secret).
    *   Linking external carrier accounts in the Retell dashboard under the telephony integration tab.
    *   Creating and configuring a TwiML Bin in Twilio using the `<Connect><Stream>` XML syntax.
    *   Mapping the Voice Webhook URL of a Twilio or Vonage number to point to Retell's call processing endpoints.
    *   Understanding the Webhook Handshake protocol that Twilio performs when an inbound call is received (HTTP POST mapping).
    *   Triggering outbound calls from Retell using the linked custom carrier credentials.
    *   Testing inbound calls and verifying handshake connection logs in both the carrier console and Retell dashboard.
*   **Out of Scope:**
    *   Setting up Elastic SIP Trunking in Twilio/Vonage (covered in Topic 7).
    *   Configuring complex voice menus (IVR) or call queueing systems inside Twilio.
    *   Handling porting requests of telephone numbers between carriers.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 8**.
*   An active Retell AI developer account.
*   An active Twilio developer account (with a purchased phone number and active credits) or Vonage API account.

---

### 4. Functional Requirements

Below are the key requirements that the Telephony Integrations (Twilio/Vonage) exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Carrier Credentials | The dashboard shall allow the trainee to enter external telephony credentials (e.g. Twilio Account SID and Auth Token) to link accounts. | High |
| **REQ-002** | Voice URL Mapping | The system shall map incoming telephony numbers using Webhook Voice URLs to route inbound calls to Retell's handlers. | High |
| **REQ-003** | TwiML Stream Bin | The trainee shall be able to configure a TwiML Bin with the `<Connect>` and `<Stream>` elements pointing to the Retell websocket chat URI. | High |
| **REQ-004** | Webhook Handshake | The system shall process incoming HTTP POST webhook requests from the carrier containing call metadata and establish a secure connection. | High |
| **REQ-005** | Outbound Routing | The Retell API shall allow initiating outbound calls routed through the trainee's linked Twilio/Vonage carrier account. | High |
| **REQ-006** | Call Mapping Logs | The dashboard shall display call logs and billing metrics reflecting calls routed through the trainee's custom carrier. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | TwiML XML Schema Conformance | The TwiML Bin configuration must output valid XML structure including `<Response>`, `<Connect>`, and `<Stream>` tags. |
| **TR-002** | Webhook Handshake Protocols | The webhook receiver endpoint must respond to Twilio's HTTP POST within 2000ms to prevent call routing timeouts. |
| **TR-003** | Secure Auth Token Verification | The system must validate the Twilio Auth Token and Account SID via carrier lookup API calls before establishing the telephony mapping. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to connect their organization's own carrier numbers to Retell to avoid markup telephony fees. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully linked carrier accounts, set up TwiML/webhooks, and made a routed test call. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee has sufficient credits in their Twilio/Vonage developer account to establish a temporary number and route calls.
*   **Assumption 2 (ASM-002):** The trainee has configured standard Twilio developer credentials without corporate SSO or IP restrictions that block external API calls.
*   **Constraint 1 (CON-001):** Twilio trial accounts restrict inbound calling only to verified caller IDs (the trainee's personal phone number), requiring verification before testing.
*   **Constraint 2 (CON-002):** Media streams over Twilio's `<Stream>` TwiML utilize standard G.711 PCMU (8kHz), which limits audio resolution compared to direct WebRTC streams.
