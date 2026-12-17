# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 1: Production Workflow Planning & Design Patterns

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_1/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_1/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_1/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 1: Production Workflow Planning & Design Patterns Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Automation Engineers, Integration Developers, Systems Architects |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Establish enterprise-grade architectural design patterns for n8n automation pipelines. Learners will design and build an idempotent, asynchronous webhook ingestion pipeline for transactional business events. The workflow handles incoming transaction payloads, validates strict schema constraints, checks duplicate submission keys via stateful memory, performs external API integration with exponential backoff retries, and forwards failures to a centralized error monitoring sub-workflow.

#### 2.2 Learning Scope
* **In Scope:**
  * Architectural design of production-grade n8n execution pipelines.
  * Webhook response modes: `Immediately` (202 Accepted) vs. `Using 'Respond to Webhook' Node`.
  * Idempotency verification patterns using transaction keys and unique identifier hashing.
  * Schema ingestion and validation with standard JavaScript regex and boundary checks.
  * Resilient HTTP requests with automatic retries and exponential backoff policies.
  * Centralized Error Trigger listeners and sub-workflow alerting.
  * Standardized node color-coding, naming conventions (`Action_TargetName`), and canvas sticky-note documentation.
* **Out of Scope:**
  * Setting up multi-node distributed Redis clusters (a lightweight mock/memory store is utilized).
  * Direct payment gateway merchant underwriting or live card network processing.

---

### 3. Target Audience Requirements (Pre-requisites)
* Basic familiarity with HTTP methods (GET, POST, 202 Accepted, 400 Bad Request, 500 Server Error).
* Fundamental JavaScript syntax (variables, regex, conditional operators).
* A running n8n instance (v1.0+ local Docker or cloud).
* REST client (curl, Postman, or Thunder Client) for dispatching webhook requests.

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Ingestion | The workflow must expose an HTTP POST webhook endpoint `/v1/transactions` that acknowledges receipt with an immediate HTTP 202 Accepted response. | High |
| **FR-002** | Idempotency | The workflow must inspect incoming `transactionId`. If an identical ID has been processed within the current cache window, duplicate processing must be bypassed. | High |
| **FR-003** | Schema Validation | The pipeline must validate required fields (`transactionId`, `customerEmail`, `amount`, `currency`). Invalid payloads must be flagged and routed to a rejection handler. | High |
| **FR-004** | Business Processing | Valid transactions must be submitted to the CRM/Billing API endpoint with authorization tokens passed securely via credentials. | High |
| **FR-005** | Retry Resilience | External HTTP requests must enforce a retry-on-failure policy: 3 retries with exponential backoff starting at 5 seconds. | Medium |
| **FR-006** | Error Trapping | Unhandled exceptions or exhausted retries must trigger a centralized Error Trigger node that dispatches a formatted incident alert. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Webhook Configuration | Path: `/v1/transactions`, Method: POST, Response Mode: `Immediately`, Response Code: `202`. |
| **TR-002** | Execution Database Persistence | PostgreSQL or SQLite persistence enabled via n8n environment variables (`DB_TYPE`, `EXECUTIONS_DATA_PRUNE`). |
| **TR-003** | Schema Constraints | `amount` > 0, `currency` matching ISO 4217 (3-letter uppercase string), `customerEmail` matching valid RFC 5322 regex. |
| **TR-004** | Mock API Service | An in-workflow or standalone mock HTTP receiver that mimics `https://api.crm-billing.com/v2/charges` with 201 Created and simulated 503 errors. |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **Lead Automation Architect** | Governance & Architecture | Standardized workflow layouts, naming conventions, and resilient retry behaviors. |
| **FinOps / Billing Admin** | Business Operations | Zero duplicate billing charges (strict idempotency) and instant alert notices upon failure. |
| **Integration Developer** | Workflow Author | Clear documentation, copy-pasteable mock APIs, and step-by-step verification guidelines. |

---

### 7. Assumptions & Constraints
* **ASM-001**: Webhook callers expect non-blocking processing; high-throughput webhooks should not wait for downstream billing API completion.
* **ASM-002**: Replayable execution logs should be retained for at least 7 days to support incident root-cause investigations.
* **CON-001**: Authentication tokens must never be hardcoded in plain-text inside node parameters.
