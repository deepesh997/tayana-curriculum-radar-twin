# Requirement Document: Retell AI Hands-On Beginner Course
## Topic 5: Webhooks & Call Lifecycle Events

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Webhooks & Call Lifecycle Events |
| **Course** | Retell AI - Hands On Beginner Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 26, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to register, configure, and secure webhooks in Retell AI to track call lifecycle events (such as call start and completion). Trainees will learn to parse JSON event payloads, extract critical call data (conversational transcripts, audio recording URLs, call duration, and cost metrics), and understand cryptographic webhook signatures to ensure data security and integrity.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Navigating the webhook administration section in the Retell AI console.
    *   Registering HTTPS webhook endpoints.
    *   Subscribing to call lifecycle events (`call_started`, `call_ended`, and `call_analyzed`).
    *   Analyzing JSON payload structures to locate and extract transcripts, audio recording URLs, call duration (seconds), and call cost metrics.
    *   Understanding webhook security, including how to verify payload authenticity using cryptographic signing secrets and signature headers.
    *   Using third-party diagnostic portals (e.g., Webhook.site) to inspect real-time payload delivery.
    *   Triggering events via interactive playground test calls.
*   **Out of Scope:**
    *   Building and deploying a production backend server architecture.
    *   Setting up persistent storage (database schemas) for warehousing webhook payloads.
    *   Configuring mutual TLS (mTLS) for webhook authentication.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 4**.
*   An active Retell AI developer account.
*   Access to an online webhook inspection tool (e.g., Webhook.site) to receive public HTTP requests.

---

### 4. Functional Requirements

Below are the key requirements that the Webhooks & Call Lifecycle Events exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Endpoint Registration | The dashboard shall allow the trainee to register a custom HTTPS webhook endpoint URL. | High |
| **REQ-002** | Event Subscription | The system shall support subscription to call lifecycle events, specifically call start (`call_started`) and call completion (`call_ended`/`call_analyzed`). | High |
| **REQ-003** | Schema Structure | The delivered JSON payload shall contain call metadata including transcript, recording audio URL, call duration, and cost. | High |
| **REQ-004** | Webhook Security | The platform shall generate a unique webhook signing secret to enable verification of payload authenticity and integrity. | High |
| **REQ-005** | Real-time Delivery | The system shall dispatch webhook events automatically within seconds of call phase transitions. | High |
| **REQ-006** | Interactive Testing | The trainee shall be able to trigger webhooks by initiating test playground calls and validating payloads at their target endpoint. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | JSON Event Delivery | The webhook dispatcher must post standard HTTPS POST payloads with a `Content-Type: application/json` header. |
| **TR-002** | HMAC Signature Header | The webhook request must include an HTTP signature header (e.g., `X-Retell-Signature`) calculated as an HMAC-SHA256 signature using the signing secret over the raw request payload body. |
| **TR-003** | Payload Schema Validation | The delivered JSON structure must conform to the defined Retell webhook schema, containing nested objects for `call` metadata and `analysis` (transcripts, recordings). |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to intercept real-time voice call events and programmatically extract transcripts and metadata. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully configured webhook callbacks and understands security validation concepts. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainees have access to a secure public callback URL generator (e.g., Webhook.site) for receiving test webhooks.
*   **Assumption 2 (ASM-002):** The trainee understands basic JSON parsing and programmatic verification concepts.
*   **Constraint 1 (CON-001):** Webhook delivery is asynchronous and relies on the network availability of the recipient's endpoint.
*   **Constraint 2 (CON-002):** Accessing raw call recording URLs requires checking permissions or using signed/expiring URLs if security features are configured.
