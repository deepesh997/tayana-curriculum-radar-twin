# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 12: Communication, Alerts & Workflow Notifications

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 12: Communication, Alerts & Workflow Notifications Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Incident Response Engineers, SREs, Automation Developers |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Design and implement an intelligent multi-channel incident notification and alert throttling engine in n8n. The pipeline ingests operational incidents from monitoring systems, classifies severity into prioritized tiers (P1 Critical, P2 Major, P3 Minor), suppresses redundant duplicate notifications within an in-memory throttling window to prevent "alert storms", constructs interactive Slack Block Kit notification payloads and HTML email templates, routes alerts dynamically across channels, and archives delivery receipts.

#### 2.2 Learning Scope
* **In Scope:**
  * Multi-tier incident severity categorization (P1, P2, P3).
  * Stateful in-memory notification throttling and deduplication using workflow static data.
  * Constructing formatted Slack Block Kit UI components (header, section, divider, action buttons).
  * Dynamic HTML email formatting with responsive tables and severity color coding.
  * Setting up an in-n8n mock communication receiver simulating Slack webhooks and SMTP servers.
* **Out of Scope:**
  * Twilio SMS voice automated calling trees.
  * Live enterprise PagerDuty subscription provisioning.

---

### 3. Target Audience Requirements (Pre-requisites)
* Familiarity with Slack Block Kit or rich markdown messaging structures.
* Basic understanding of HTML email styling constraints.
* A running n8n instance (v1.0+).

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Ingestion & Triage | The workflow must accept incoming incident payloads and classify severity (`P1_CRITICAL`, `P2_MAJOR`, `P3_MINOR`). | High |
| **FR-002** | Alert Throttling | Identical incident signatures occurring within a 5-minute cooldown window must be suppressed and aggregated. | High |
| **FR-003** | P1 Critical Alerting | P1 incidents must dispatch an immediate rich Slack Block Kit card to `#critical-incidents` AND an urgent HTML email. | High |
| **FR-004** | P2 Major Alerting | P2 incidents must dispatch a Slack message to `#dev-alerts`. | High |
| **FR-005** | P3 Minor Digest | P3 incidents must be staged into a digest queue without immediate interruptive alerts. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Throttling Window | In-memory timestamp cache tracking `${service}_${errorSignature}` for 300,000 ms (5 minutes). |
| **TR-002** | Slack Payload Format | Compliant with Slack Block Kit JSON specifications (blocks with types `header`, `section`, `context`). |
| **TR-003** | Mock Notification API| Local in-n8n endpoint (`POST /mock/notifications/slack`) accepting JSON payloads. |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **On-Call SRE** | Incident Responder | Urgent, context-rich alerts for P1s; zero redundant alert noise during systemic outages. |
| **Engineering Director** | Operational Auditor | Clear audit trails recording when incidents occurred and who was notified. |

---

### 7. Assumptions & Constraints
* **ASM-001**: Incidents provide `service`, `errorSignature`, `message`, and `timestamp`.
* **CON-001**: Notification templates must be authored in pure JSON/HTML without third-party template plugins.
