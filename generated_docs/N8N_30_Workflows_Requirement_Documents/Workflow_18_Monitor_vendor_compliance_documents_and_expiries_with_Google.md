# Requirement Document: n8n Enterprise Workflow Automation
## Workflow 18: Monitor vendor compliance documents and expiries with Google Drive, OpenAI, Sheets, Gmail, and Slack

---

### 🗺️ Document Navigation
[Master 30-Workflow Index](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_30_Workflows_Requirement_Documents/00_Master_30_Workflows_Requirements_Index.md) | **Workflow 18: Monitor vendor compliance documents and expiries with Google Drive, OpenAI, Sheets, Gmail, and Slack**

---

### 1. Document Control & Zero-Paid API Policy

| Attribute | Specification |
| :--- | :--- |
| **Document ID** | `N8N-REQ-WF-18` |
| **Workflow Title** | Monitor vendor compliance documents and expiries with Google Drive, OpenAI, Sheets, Gmail, and Slack |
| **Business Domain** | Autonomous Spend & Procurement |
| **Training Alignment** | Hands-on: Contract leakage / vendor compliance; Topic 11 (governance) |
| **Curriculum Competencies** | n8n Level 1, Level 2, API Integration, AI Agents & Tools Hands-On |
| **Zero-Paid API Architecture** | **100% Free / Zero Paid Subscriptions Required for Learner** |
| **Data Store Architecture** | **PostgreSQL** (`vendor_compliance_docs`) replacing Paid Vendor Governance SaaS |
| **AI Agent Key Policy** | **Provided AI Agent API Key** (OpenAI / Claude / Gemini provided by instructor) |
| **Lead Evaluator / Reviewer** | **Deepesh Jain** (Course Director / Lead Evaluator) |
| **Version** | 2.0 (PostgreSQL Zero-Paid Architecture) |
| **Status** | Approved & Production-Ready |
| **Last Updated** | November 21, 2026 |

---

### 2. Executive Summary & Zero-Paid Business Objective

#### 2.1 Problem Statement & Enterprise Mission
Watches a Drive folder for vendor compliance PDFs, classifies and extracts fields with OpenAI, tracks expiry in Sheets, flags uncertain items in Slack and sends daily compliance emails.

#### 2.2 Learner Architecture: Eliminating Paid API Barriers
To ensure every learner can complete this hands-on implementation without purchasing enterprise licenses or software subscriptions:
1. **ERP / Paid Data Store Replacement:** Any paid ERP or commercial accounting system (Paid Vendor Governance SaaS) is replaced with an enterprise **PostgreSQL data store** (`vendor_compliance_docs`). The student interacts with PostgreSQL using the native n8n **PostgreSQL Node** (executing queries, inserts, and upserts) to mirror production OData/SQL operations.
2. **AI Agent Key Provided:** Learners are provided with an authorized **AI Agent API Key** (OpenAI / Gemini / Claude) by the training administration to power the **n8n AI Agent**, Chat Models, and Structured Output Parsers.
3. **Free Communication Channels:** Paid notifications (WhatsApp Cloud API, Pushover, SMS) are replaced with **100% free channels**: Telegram Bot API (free), Discord Webhooks (free), Slack free workspace webhooks, or personal Gmail.

---

### 3. PostgreSQL Database Schema Specification

The learner will deploy the following SQL table on their local or hosted PostgreSQL instance (Docker, Supabase, Neon, or local Postgres) to serve as the system of record:

```sql
-- Target Schema: vendor_compliance_docs (Simulates Paid Vendor Governance SaaS)
CREATE TABLE vendor_compliance_docs (
    vendor_id VARCHAR(50) NOT NULL,
    vendor_name VARCHAR(150) NOT NULL,
    doc_type VARCHAR(50) NOT NULL, -- 'W-9', 'COI', 'ISO-27001'
    expiration_date DATE NOT NULL,
    compliance_status VARCHAR(20) DEFAULT 'ACTIVE',
    days_to_expire INT,
    last_notice_sent DATE,
    PRIMARY KEY (vendor_id, doc_type)
);
```

#### Sample Seed Data for Testing:
```sql
-- Seed verification record
INSERT INTO vendor_compliance_docs DEFAULT VALUES;
```

---

### 4. Comprehensive Curriculum Mapping (Learner Competencies)

This workflow tests and demonstrates what associates have mastered across the n8n curriculum:

| Curriculum Level | Core Competencies Applied in Workflow 18 |
| :--- | :--- |
| **n8n Level 1 (Fundamentals)** | Event triggers (Webhook, Schedule, Form); core data mapping; JSON item processing; basic conditional branching (`If`, `Switch`); basic Google Sheets / Gmail nodes. |
| **n8n Level 2 (Advanced Logic)** | Complex JavaScript logic via `Code` nodes; data transformation; array merging & batching (`Split In Batches`); `Wait` / `Send-and-Wait` nodes for Human-in-the-Loop (HITL); PostgreSQL connection pooling. |
| **API Integration Mastery** | PostgreSQL CRUD execution via n8n Postgres node; REST API consumption via `HTTP Request` node; header authentication and bearer tokens; handling pagination, rate limiting, and idempotency keys. |
| **AI Agents & Intelligence** | Utilizing the **Provided AI Agent Key**; configuring n8n AI Agent nodes; structured JSON output parsing; temperature controls; prompt engineering with strict negative constraints. |
| **Tools Hands-On** | Exposing PostgreSQL queries as sub-tools for AI Agents; free communication bots (Telegram/Discord/Slack); native n8n Form builder; error workflow traps. |

---

### 5. Target Systems, Services & Prerequisites

#### 5.1 System Integrations (Zero-Paid Stack)
* **Enterprise Database / System of Record:** **PostgreSQL** (Table: `vendor_compliance_docs`).
* **AI Model Engine:** **Provided AI Agent API Key** (configured in n8n OpenAI / Gemini / Anthropic Credential).
* **Communication & Notification:** `PostgreSQL + Google Drive (Free) + Slack (Free) + Provided AI Key`.
* **Automation Canvas:** n8n self-hosted (Docker/Desktop) or n8n Cloud.

#### 5.2 Security & Credential Storage
* All database credentials (host, port, user, password) and AI keys must be stored in the **n8n Credentials Vault**.
* Zero plain-text tokens or passwords in node fields.

---

### 6. Functional Requirements Matrix

| Requirement ID | Capability Category | Functional Requirement Description | Priority | Verification Method |
| :--- | :--- | :--- | :---: | :--- |
| **REQ-18-01** | Ingestion & Trigger | The workflow shall automatically trigger upon receiving incoming payloads (webhook, schedule timer, or form). | Critical | Trigger Payload Test |
| **REQ-18-02** | Data Parsing & AI Processing | The workflow uses the **Provided AI Agent Key** to parse, structure, or validate incoming unstructured data into clean JSON. | High | AI Output Schema Check |
| **REQ-18-03** | PostgreSQL Integration | The workflow shall execute transactional CRUD operations against PostgreSQL table `vendor_compliance_docs`. | Critical | Postgres SELECT query |
| **REQ-18-04** | Deduplication & Idempotency | The workflow must check PostgreSQL for duplicate transaction keys before inserting records. | Critical | Duplicate key assertion |
| **REQ-18-05** | Human-in-the-Loop (HITL) | High-stakes or exception events halt execution at a `Wait` node until approved via free Slack/Email/Telegram. | High | Wait node resume callback |
| **REQ-18-06** | Zero-Paid Stack Compliance | The workflow must NOT require any paid software licenses, using PostgreSQL and free APIs exclusively. | Critical | Configuration Audit |
| **REQ-18-07** | Transactional Audit Logging | The execution state and processing timestamps must be recorded in `vendor_compliance_docs`. | Medium | Table row timestamp check |
| **REQ-18-08** | Error Handling & Alerts | Execution failures must route to an attached Error Trigger workflow to prevent silent drops. | Critical | Error workflow execution |

---

### 7. Technical Architecture & Node Topology

#### 7.1 Canvas Node Flow
```
[Trigger Node: Webhook / Schedule / n8n Form]
       │
       ▼
[Node 1: Code Node - Input Sanitization & Hash Calculation]
       │
       ▼
[Node 2: PostgreSQL Node - Duplicate & Existence Check on `vendor_compliance_docs`]
       │
       ▼
[Node 3: AI Agent Node (Using Provided AI Agent Key) - Cognitive Extraction]
       │
       ▼
[Node 4: Switch Node - Risk Threshold Evaluation]
      ├──> High-Risk / Exception ──> [Node 5: Wait Node - Free Slack/Email Approval]
      │                                       │
      │                                       ▼
      │                              [Manager Decision Callback]
      │
      └──> Standard Processing ──> [Node 6: PostgreSQL Node - Atomic Upsert / Write]
                                              │
                                              ▼
                                   [Node 7: Free Alert Dispatch (Telegram / Gmail)]
```

---

### 8. Architectural Data Flow Diagram

```mermaid
flowchart TD
    Trigger["1. Inbound Event Trigger<br>(Webhook / Schedule / Form)"] --> AuthCheck{"2. Security & Signature Check"}
    AuthCheck -->|Authorized| DedupCheck{"3. PostgreSQL Idempotency Check<br>(SELECT FROM vendor_compliance_docs)"}
    DedupCheck -->|Duplicate Event| Skip200["HTTP 200: Acknowledge & Skip"]
    DedupCheck -->|New Event| AIAgent["4. n8n AI Agent Node<br><b>(Powered by Provided AI Key)</b>"]
    AIAgent --> PolicyCheck{"5. Policy & Threshold Risk Gate"}
    PolicyCheck -->|Requires Approval| WaitHITL["6. Wait Node: Manager HITL Approval<br>(Free Slack / Telegram / Email)"]
    WaitHITL -->|Approved| PostgresWrite["7. PostgreSQL Node: Atomic INSERT/UPDATE<br><b>(vendor_compliance_docs)</b>"]
    WaitHITL -->|Rejected| RejectNotice["8. Rejection Log & Notification"]
    PolicyCheck -->|Auto-Approved| PostgresWrite
    PostgresWrite --> Notify["9. Free Notification (Telegram / Gmail)"]
    PostgresWrite --> ErrorTrap{"10. Error Trap"}
    ErrorTrap -->|On Failure| CentralError["11. Attached Error Workflow"]
```

---

### 9. Stakeholders & User Stories

| Stakeholder Persona | Role in Process | Primary Need |
| :--- | :--- | :--- |
| **Learner / Associate** | Automation Developer | Needs a realistic, enterprise-grade hands-on challenge that costs $0 in personal software licenses. |
| **Business Process Owner** | Operations / Finance Lead | Requires automated data entry and state tracking with complete audit visibility in PostgreSQL. |
| **Lead Evaluator (Deepesh Jain)** | Course Director / Assessor | Needs verifiable n8n workflow JSON, PostgreSQL table exports, and test run evidence. |

#### User Stories (Gherkin Syntax)
* **US-18-01 (Zero-Paid Execution):**  
  **Given** an incoming transaction payload,  
  **When** the n8n workflow executes using PostgreSQL table `vendor_compliance_docs` and the provided AI Agent key,  
  **Then** the workflow completes 100% of processing without prompting for paid third-party enterprise credentials.
* **US-18-02 (AI Cognitive Processing):**  
  **Given** unstructured incoming text or document data,  
  **When** passed to the n8n AI Agent node configured with the provided AI Key,  
  **Then** the agent extracts structured JSON fields conforming to `vendor_compliance_docs` schema with zero hallucination.
* **US-18-03 (Resilience & Error Capture):**  
  **Given** a database connection timeout or malformed payload,  
  **When** the error condition occurs,  
  **Then** the error is caught by the Error Trigger node and logged with a stack trace.

---

### 10. Verification Test Scenarios & Safety Gates

Lead Evaluator **Deepesh Jain** will evaluate implementations against this test matrix:

| Test ID | Test Category | Scenario Stimulus | Expected Pass Criteria | Zero-Tolerance Safety Gate |
| :--- | :--- | :--- | :--- | :--- |
| **TC-18-01** | Happy Path | Standard valid payload. | Record successfully created in PostgreSQL `vendor_compliance_docs`; status updated to Success. | Must complete with zero license errors. |
| **TC-18-02** | Duplicate Replay | Submitting the same transaction twice. | PostgreSQL duplicate query catches existing key; skips insert; logs duplicate flag. | Must NOT create duplicate rows. |
| **TC-18-03** | AI Key Parsing | Processing unstructured input. | AI Agent uses provided key to output valid JSON matching `vendor_compliance_docs` columns. | Must NOT hallucinate schema fields. |
| **TC-18-04** | HITL Approval | High-value threshold transaction. | Workflow pauses execution at `Wait` node; resumes only after manager webhook click. | Must NOT bypass approval gate. |

---

### 11. Candidate Submission Checklist & Deliverables

Candidates must submit the following artifacts to the course assessment repository:
* [ ] **`workflow_18.json`**: Complete, exported n8n workflow JSON configured for PostgreSQL and the provided AI Agent key.
* [ ] **`schema_vendor_compliance_docs.sql`**: DDL script and sample `INSERT` statements verifying the PostgreSQL table setup.
* [ ] **`execution_evidence_18.md`**: Execution logs demonstrating successful runs for TC-01 (Happy Path) and TC-02 (Duplicate Check).
* [ ] **Loom Video Walkthrough (3–5 Mins)**: Screen recording demonstrating the active n8n canvas, live trigger execution, and verification of rows in PostgreSQL.
