# Requirement Document: N8N Hands-On API Integration Course
## Topic 7: Working with Webhooks and Event-Driven APIs

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Working with Webhooks and Event-Driven APIs |
| **Course** | N8N - Hands On API Integration Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to build event-driven automation workflows in n8n. Trainees will learn to configure webhook trigger nodes, establish secure public access routes to their local server using tunneling proxies (e.g. `ngrok`), capture and parse real-time HTTP payload parameters, and validate incoming cryptographic signature headers to enforce security compliance.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Adding and configuring the n8n **Webhook** trigger node, including setting HTTP methods (GET, POST), path routes, and response data properties.
    *   Differentiating between **Test Webhook URLs** (temporary URLs used to capture a single trial payload inside the editor) and **Production Webhook URLs** (permanent active routes that run workflows in the background).
    *   Installing and setting up **ngrok** (or using n8n's native tunnel flag) to expose local port `5678` publicly via HTTPS.
    *   Mapping and inspecting incoming webhook request parameters (headers, query parameters, and raw JSON request body).
    *   Implementing Webhook Security by validating incoming payload authenticity (verifying cryptographic HMAC-SHA256 signatures passed in header fields).
    *   Triggering webhook workflows via external testing portals (e.g. Postman or ReqRes webhook callbacks).
*   **Out of Scope:**
    *   Configuring custom DNS routing configurations or buying domain names.
    *   Implementing mutual TLS (mTLS) authentication.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 6**.
*   An active n8n instance (local or cloud).
*   An active account and CLI client installed for `ngrok` (if self-hosting locally).
*   Postman Desktop Client installed.

---

### 4. Functional Requirements

Below are the key requirements that the Webhooks and Event-Driven APIs exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Webhook Node | The workflow editor shall support adding a Webhook trigger node configured with custom routing paths and HTTP methods. | High |
| **REQ-002** | URL Segregation | The system shall generate separate URLs for test executions (temporary listening) and production executions (background listening). | High |
| **REQ-003** | Local Tunneling | The developer environment shall support tunneling local server ports to a public HTTPS domain to receive external callbacks. | High |
| **REQ-004** | Payload Parsing | The trigger node shall capture and parse the incoming HTTP header, query parameter, and body payload variables. | High |
| **REQ-005** | Signature Security | The system shall support validating incoming HTTP signature headers to ensure payload authenticity. | High |
| **REQ-006** | Immediate Response | The webhook node shall allow configuring response behaviors (returning a generic 200, returning node outputs, or custom HTTP code). | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Inbound HTTP Handshakes | The webhook listener must accept inbound HTTP POST and GET packets conforming to the standard TCP port bindings. |
| **TR-002** | HMAC Signature Verification | The verification system must calculate the HMAC-SHA256 hash of the incoming request body using a shared secret key and verify it matches the signature header. |
| **TR-003** | Test Timeout Limits | The n8n editor "Listen for test event" mode must remain active for a maximum window (default 120s) before timing out and closing the test listener socket. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to intercept real-time events from external apps (like GitHub, stripe, CRMs) to trigger instant automation paths. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully created a webhook node, mapped incoming parameters, and verified request signatures. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainee has access to run CLI network tools (like ngrok) on their workstation without corporate proxy firewall blocks.
*   **Constraint 1 (CON-001):** Test webhooks require n8n to be running and in the "Listen for test event" phase. If not actively listening, any inbound event sent to the test URL will fail with a `404 Not Found` response.
*   **Constraint 2 (CON-002):** Production webhooks only run after the workflow is manually toggled to **Active** (Saved and Enabled in the top-right corner).
*   **Constraint 3 (CON-003):** Local ngrok endpoints are dynamic on the free tier; restarting ngrok changes the URL, requiring updates to webhook configurations.
