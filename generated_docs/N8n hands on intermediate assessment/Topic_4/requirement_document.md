# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 4: Support Ticket Priority Routing & Conditional Logic

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 4: Support Ticket Priority Routing & Conditional Logic Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Customer Support Engineers, Helpdesk Administrators, Workflow Developers |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Design and implement an automated support ticket triage and dynamic routing engine in n8n. The system accepts customer support submissions over an HTTP POST webhook, validates required ticket parameters, routes tickets through a multi-rule Switch node based on priority tiers (`Low`, `Medium`, `High`, `Urgent`), assigns specialized response SLAs and notification endpoints, handles unclassified priority values via an automated fallback route, and sends simulated dispatches to respective team queues.

#### 2.2 Learning Scope
* **In Scope:**
  * Configuring an ingestion webhook for support requests.
  * Validating mandatory ticket attributes (`customerName`, `customerEmail`, `subject`, `description`, `priority`).
  * Advanced multi-branch routing using the n8n **Switch Node** with multiple rules and a fallback port.
  * Building contextual notification payloads for 4 priority tiers and 1 fallback triage branch.
  * Creating an in-n8n mock dispatch receiver to test multi-tier routing without live SMTP or Slack dependencies.
* **Out of Scope:**
  * Configuring production SMTP server MX records.
  * Two-way bidirectional ticket reply syncing with Zendesk or ServiceNow.

---

### 3. Target Audience Requirements (Pre-requisites)
* Basic understanding of conditional branching (IF vs. Switch).
* Familiarity with REST clients (cURL or Postman) to submit test ticket payloads.
* A running n8n instance (v1.0+).

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Ticket Ingestion | The workflow must accept incoming support tickets via `POST /support-ticket` returning an immediate response. | High |
| **FR-002** | Attribute Validation | The system must drop or reject tickets missing any required field (`customerName`, `customerEmail`, `subject`, `priority`). | High |
| **FR-003** | Priority Routing | The workflow must evaluate the `priority` field and route to 4 distinct branches: Low, Medium, High, and Urgent. | High |
| **FR-004** | Fallback Handling | Any ticket containing an unexpected priority value (e.g. `"Unknown"`, `"Critical"`, `"Normal"`) must be routed to the fallback triage branch. | High |
| **FR-005** | Notification Dispatch | Each branch must construct a formatted notification specifying recipient, urgency subject, and ticket body. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Routing Engine | Use the native n8n **Switch** node in Rules mode with 4 explicit rules and Fallback enabled. |
| **TR-002** | Destination Queues | Low -> `support-general@example.com`, Medium -> `support-tier1@example.com`, High -> `support-tier2@example.com`, Urgent -> `oncall-escalation@example.com`, Fallback -> `support-triage@example.com`. |
| **TR-003** | Mock Service | In-n8n mock dispatcher receiving formatted notifications and returning HTTP 200. |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **Support Operations Lead** | Process Owner | Urgent customer issues escalated immediately; non-critical tickets routed to junior queues without manual sorting. |
| **On-Call Engineer** | Incident Responder | Instant, actionable notifications for P1 urgent tickets with customer details and description. |

---

### 7. Assumptions & Constraints
* **ASM-001**: Priority values are case-sensitive unless normalized prior to Switch evaluation.
* **CON-001**: In training environments where SMTP is unavailable, notifications must be directed to a mock HTTP endpoint or logged.
