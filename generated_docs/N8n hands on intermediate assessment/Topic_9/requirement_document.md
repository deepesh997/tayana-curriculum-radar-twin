# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 9: Webhooks & Event-Driven Architectures

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 9: Webhooks & Event-Driven Architectures Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Enterprise Automation Engineers, API Security Architects, Backend Developers |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Design and implement a cryptographically secure, high-throughput event-driven webhook intake architecture in n8n. Trainees will build a production webhook endpoint that ingests real-time business events from external SaaS platforms (e.g. Stripe, GitHub, Shopify), verifies the cryptographic HMAC-SHA256 signature in the request headers using a shared signing secret, rejects forged or tampered payloads with HTTP 401 Unauthorized, returns an immediate HTTP 202 Accepted response to avoid caller timeouts, and dynamically dispatches verified events across specialized downstream handlers based on event types.

#### 2.2 Learning Scope
* **In Scope:**
  * Webhook listener configuration and custom path definition.
  * Cryptographic HMAC-SHA256 payload signature verification using Node.js `crypto` inside an n8n Code node.
  * Synchronous response modes (`Using 'Respond to Webhook' Node`) vs. asynchronous queuing.
  * Event routing via Switch node based on canonical event strings (`user.created`, `invoice.paid`, `order.cancelled`).
  * Creating a zero-blocker in-n8n mock webhook dispatcher script with automated signature generation.
* **Out of Scope:**
  * Configuring public DNS records or domain SSL certificates (local testing via localhost or ngrok).
  * Webhook subscription management APIs (e.g. auto-registering webhooks via third-party developer portals).

---

### 3. Target Audience Requirements (Pre-requisites)
* Basic understanding of webhook concepts (push vs. pull architecture).
* Familiarity with cryptographic hashing concepts (HMAC, SHA-256, hex digests).
* A running n8n instance (v1.0+).

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Endpoint Exposure | Expose an HTTP POST webhook endpoint at `/v1/events/inbound` listening for incoming event payloads. | High |
| **FR-002** | Signature Verification | Calculate the HMAC-SHA256 hash of the incoming raw body using a shared secret and compare it to the `X-Hub-Signature-256` header. | High |
| **FR-003** | Tamper Rejection | If the calculated signature does not match the incoming header, immediately return HTTP 401 Unauthorized and abort processing. | High |
| **FR-004** | Fast Acknowledgment | Valid requests must be acknowledged immediately with an HTTP 202 Accepted response. | High |
| **FR-005** | Event Routing | Authenticated events must route to 3 dedicated handlers: `user.created`, `invoice.paid`, `order.cancelled`, plus a fallback unhandled event logger. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Cryptographic Library | Use native Node.js `crypto.createHmac('sha256', secret)` inside an n8n Code node. |
| **TR-002** | Shared Signing Secret | Pre-shared key: `webhook_secret_key_prod_2026`. |
| **TR-003** | Mock Event Dispatcher | Local Node/cURL test commands generating valid and tampered HMAC signatures. |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **Security Compliance Officer**| Data Guardian | Absolute guarantee that incoming webhooks are authentic and originate exclusively from authorized partners. |
| **Event Pipeline Architect** | Core Engineer | High availability, non-blocking ingestion that handles spikes without dropping events. |

---

### 7. Assumptions & Constraints
* **ASM-001**: Webhook sender sends raw stringified JSON in the body without secondary compression.
* **CON-001**: Verification must occur before any database or CRM write operation is executed.
