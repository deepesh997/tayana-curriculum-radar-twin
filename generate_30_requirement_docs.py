import os, json, re

BASE_DIR = r'C:\Users\user\Downloads\deepesh\content-requirements-generator 2'
OUTPUT_DIR = os.path.join(BASE_DIR, 'generated_docs', 'N8N_30_Workflows_Requirement_Documents')
os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(os.path.join(BASE_DIR, 'parsed_30_workflows.json'), 'r', encoding='utf-8') as f:
    wfs = json.load(f)

# Helper function to generate clean filenames
def get_clean_filename(w_id, title):
    # sanitize title
    clean_title = re.sub(r'[^a-zA-Z0-9\s]', '', title)
    words = clean_title.split()[:8]
    slug = '_'.join(words)
    return f"Workflow_{w_id:02d}_{slug}.md"

# Generate individual requirement documents
generated_files = []

for wf in wfs:
    w_id = wf['id']
    title = wf['title']
    filename = get_clean_filename(w_id, title)
    filepath = os.path.join(OUTPUT_DIR, filename)
    file_uri = f"file:///{filepath.replace(chr(92), '/').replace(' ', '%20')}"
    
    use_category = wf['use_category'] or 'Practical Candidate'
    training_match = wf['training_match'] or 'n8n Advanced Automation'
    what_it_does = wf['what_it_does']
    systems_needed = wf['systems_needed']
    controls = wf['controls_in_template']
    gaps = wf['gaps_to_close']
    source = wf['source']

    # Determine domain and competency mapping
    domain = "Enterprise Automation"
    if any(k in title.lower() for k in ['invoice', 'journal', 'accrual', 'currency', 'rate', 'xero', 'ninja', 'ar ageing', 'overdue']):
        domain = "Autonomous Finance & Accounting"
    elif any(k in title.lower() for k in ['procurement', 'purchase order', 'po', 'vendor compliance', 'equipment request']):
        domain = "Autonomous Spend & Procurement"
    elif any(k in title.lower() for k in ['inventory', 'order', 'store webhook', 'shipping', 'forecast']):
        domain = "Supply Chain & Order Orchestration"
    elif any(k in title.lower() for k in ['hr', 'employee', 'onboarding', 'expense', 'receipt']):
        domain = "Human Capital Management (HCM) & Expense Ops"
    elif any(k in title.lower() for k in ['support', 'ticket', 'jira', 'rag', 'supabase', 'email response']):
        domain = "Customer Experience & Service Desk AI"
    elif any(k in title.lower() for k in ['error', 'audit', 'data tables', 'service layer login', 'logging']):
        domain = "Enterprise Platform Observability & Core Utilities"

    doc_content = f"""# Requirement Document: n8n Enterprise Workflow Automation
## Workflow {w_id:02d}: {title}

---

### 🗺️ Document Navigation
[Master 30-Workflow Index](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_30_Workflows_Requirement_Documents/00_Master_30_Workflows_Requirements_Index.md) | **Workflow {w_id:02d}: {title}**

---

### 1. Document Control & Governance

| Attribute | Specification |
| :--- | :--- |
| **Document ID** | `N8N-REQ-WF-{w_id:02d}` |
| **Workflow Title** | {title} |
| **Business Domain** | {domain} |
| **Training Alignment** | {training_match} |
| **Curriculum Competencies** | n8n Level 1, Level 2, API Integration, AI Agents & Tools Hands-On |
| **Template Category** | {use_category} |
| **Lead Evaluator / Reviewer** | **Deepesh Jain** (Course Director / Lead Evaluator) |
| **Template Source** | {source} |
| **Version** | 1.0 (Production Hardened) |
| **Status** | Approved & Production-Ready |
| **Last Updated** | November 21, 2026 |

---

### 2. Executive Summary & Business Objective

#### 2.1 Problem Statement
{what_it_does}

In typical enterprise environments, executing this business process manually introduces human latency, data entry errors, lack of auditability, and missed operational SLAs. By implementing this workflow on the **n8n automation canvas**, the enterprise establishes a deterministic, automated pipeline that reduces processing time from hours to seconds while maintaining compliance and data integrity.

#### 2.2 Quantified Business Value & ROI
* **Processing Acceleration:** Replaces manual data transcription and multi-system toggling with automated trigger-to-completion execution.
* **Accuracy & Compliance:** Enforces schema validation, elimination of manual data entry typos, and automatic error tracking.
* **Cost Reduction:** Eliminates repetitive low-value cognitive tasks, freeing knowledge workers for strategic decision-making.
* **Auditability:** Complete transactional trail logged to enterprise databases (Sheets, PostgreSQL, or n8n Data Tables).

---

### 3. Comprehensive Curriculum Mapping (Learner Competencies)

This workflow bridges what associates have mastered across the n8n curriculum modules:

| Curriculum Level | Core Competencies Applied in Workflow {w_id:02d} |
| :--- | :--- |
| **n8n Level 1 (Fundamentals)** | Event-driven triggers (Webhook, Schedule, Form, Polling); core node configuration; JSON item manipulation; basic conditional branching (`If`, `Switch`); basic Google Sheets / Gmail integrations. |
| **n8n Level 2 (Advanced Logic)** | Complex data transformations via `Code` (JavaScript) nodes; array merging, item splitting (`Split In Batches`), and deduplication; `Wait` / `Send-and-Wait` nodes for Human-in-the-Loop (HITL) approvals; advanced error capturing. |
| **API Integration Mastery** | REST API consumption via `HTTP Request` node; OData / Service Layer protocols; header token authentication, session cookies, and OAuth2; handling pagination, rate limiting, and idempotency headers. |
| **AI Agents & Intelligence** | LLM model chaining (OpenAI GPT-4o, Claude 3.5, Gemini 1.5 Pro); Prompt Engineering with RGCCO/CARE frameworks; Structured Output Parsers (guaranteed JSON); AI Agent memory; RAG vector store querying. |
| **Tools Hands-On** | Exposing sub-workflows as AI Agent Tools; multi-platform messaging bot integrations (Telegram, WhatsApp Cloud API, Slack, Teams); document parsing / OCR; automated security guardrails. |

---

### 4. Target Systems, Services & Prerequisites

#### 4.1 System Integrations
The workflow coordinates actions across the following systems:
* **Required Platforms & Services:** `{systems_needed}`
* **Workflow Automation Platform:** n8n self-hosted (v1.70+ recommended) or n8n Cloud.
* **AI Model Providers:** OpenAI API / Anthropic Claude API / Google Gemini API (where applicable).
* **Enterprise ERP / Data Layers:** SAP Business One Service Layer / SAP S/4HANA / SuccessFactors / PostgreSQL / Google Sheets.

#### 4.2 Credentials & Security Setup
* All credentials must be stored strictly in **n8n Credentials Vault** (never hardcoded in node parameters or environment strings).
* External webhook endpoints must be secured with header authentication tokens or HMAC SHA-256 signature verification.
* AI endpoints must operate under least-privilege API keys with monthly budget spend limits.

---

### 5. Functional Requirements Matrix

| Requirement ID | Capability Category | Functional Requirement Description | Priority | Verification Method |
| :--- | :--- | :--- | :---: | :--- |
| **REQ-{w_id:02d}-01** | Ingestion & Trigger | The workflow shall automatically trigger upon receiving incoming payloads (webhook, schedule timer, or polled queue). | Critical | Unit Test / Trigger Payload |
| **REQ-{w_id:02d}-02** | Data Parsing & Validation | Inbound payloads must be parsed, schema-validated, and sanitized; missing required fields must immediately route to an exception handler. | High | Schema Validator Node |
| **REQ-{w_id:02d}-03** | Core Business Execution | The workflow shall execute the primary business operation: *{what_it_does}*. | Critical | End-to-end trace log |
| **REQ-{w_id:02d}-04** | Deduplication & Idempotency | The workflow must check for duplicate transaction IDs or hash signatures before creating or modifying records in downstream systems. | Critical | Database lookup check |
| **REQ-{w_id:02d}-05** | Human-in-the-Loop (HITL) | High-stakes actions (financial postings, external communications, large POs) must halt execution via a `Wait` node until approved by an authorized manager. | High | Slack / Email / Form approval |
| **REQ-{w_id:02d}-06** | System Integration | Target API calls to `{systems_needed}` must use authenticated connections, handle pagination, and check HTTP status codes. | High | HTTP Request node audit |
| **REQ-{w_id:02d}-07** | State Logging & Audit | Every transaction state (Pending, Approved, Rejected, Failed) must be written to the designated audit store with timestamps. | Medium | Database verification |
| **REQ-{w_id:02d}-08** | Error Handling & Alerts | Any unhandled execution error or API failure must trigger the central error workflow and alert the operational team. | Critical | Error Trigger execution |

---

### 6. Technical Architecture & Node Topology

#### 6.1 Node Configuration Topology
```
[Trigger Node: Webhook / Schedule / Form / Polling]
       │
       ▼
[Node 1: Security Authentication & Header Signature Verification]
       │
       ▼
[Node 2: Code Node - Data Cleansing, Normalization & Idempotency Hash]
       │
       ▼
[Node 3: Core Integration / AI Processing Node ({systems_needed})]
       │
       ▼
[Node 4: Switch / Conditional Logic - Business Rule Thresholds]
      ├──> High-Risk / Exception ──> [Node 5: Wait Node - HITL Slack/Email Approval]
      │                                       │
      │                                       ▼
      │                              [Approved / Rejected Router]
      │
      └──> Standard Processing ──> [Node 6: Target System API Write / Database Upsert]
                                              │
                                              ▼
                                   [Node 7: Audit Logging & Notification Dispatch]
```

#### 6.2 Technical Requirements (TR)
* **TR-{w_id:02d}-01 (Authentication):** Zero plain-text credentials. Use credential IDs referencing n8n encrypted store.
* **TR-{w_id:02d}-02 (Idempotency):** Incoming events compute an MD5/SHA256 signature `hash(sender + timestamp + id)` to guarantee once-only execution.
* **TR-{w_id:02d}-03 (Retry Logic):** External HTTP calls must configure **Retry on Fail** (3 attempts, exponential backoff starting at 2000ms).
* **TR-{w_id:02d}-04 (Timeout Bounds):** Node timeouts capped at 30 seconds for synchronous APIs and 120 seconds for LLM generation.
* **TR-{w_id:02d}-05 (Error Workflow):** Must declare a designated Error Workflow Trigger to capture error dumps without stalling the engine.

---

### 7. Enterprise Production Controls & "Gaps to Close"

The original public template contained the following baseline controls and identified production gaps:
* **Current Template Controls:** `{controls}`
* **Identified Production Gaps:** `{gaps}`

#### 7.1 Mandatory Hardening Specifications (Production Remediation)
1. **Security & Channel Hardening:** {gaps.split('.')[0] if '.' in gaps else gaps}. Implement strict IP/domain allow-listing and secret token headers.
2. **Elimination of Silent Failures:** Ensure all critical nodes have "Continue on Fail" disabled unless routed to an explicit catch branch.
3. **Audit Trail & Governance:** Ensure all transactions are logged with execution ID, user ID, and timestamp.
4. **Credential Isolation:** Use distinct sandbox and production credential sets to prevent test data contamination.

---

### 8. Architectural Data Flow Diagram

```mermaid
flowchart TD
    Inbound["Inbound Trigger Event<br>({systems_needed.split(',')[0].strip()})"] --> AuthCheck{{"1. Authenticate & Verify Signature"}}
    AuthCheck -->|Unauthorized| Drop401["HTTP 401: Unauthorized & Alert"]
    AuthCheck -->|Authorized| DedupCheck{{"2. Idempotency & Duplicate Check"}}
    DedupCheck -->|Duplicate Event| Drop200["HTTP 200: Acknowledge & Skip"]
    DedupCheck -->|New Event| ProcessEngine["3. Business Engine / AI Processing<br>({title})"]
    ProcessEngine --> RiskEval{{"4. Policy & Threshold Risk Gate"}}
    RiskEval -->|Requires Approval| WaitHITL["5. Wait Node: Manager HITL Approval<br>(Slack / Teams / Email)"]
    WaitHITL -->|Approved| DownstreamSync["6. Downstream System Write<br>({systems_needed})"]
    WaitHITL -->|Rejected| RejectNotify["7. Notification of Rejection"]
    RiskEval -->|Auto-Approved| DownstreamSync
    DownstreamSync --> AuditLog["8. Append Transaction to Audit Table"]
    AuditLog --> Notify["9. Success Notification to Stakeholders"]
```

---

### 9. Stakeholders & User Stories

| Stakeholder Persona | Role in Process | Primary Need |
| :--- | :--- | :--- |
| **Business Process Owner** | Operations / Finance Lead | Requires 100% automated processing with zero manual re-keying and complete audit visibility. |
| **Enterprise IT / Security** | Systems & Compliance Lead | Requires credential protection, audit logs, and prevention of prompt injection or data leakage. |
| **Lead Evaluator (Deepesh Jain)** | Assessment Director | Needs verifiable n8n workflow JSON, test execution evidence, and proof of error handling. |

#### User Stories (Gherkin Syntax)
* **US-{w_id:02d}-01 (Happy Path):**  
  **Given** valid incoming transaction data from `{systems_needed.split(',')[0].strip()}`,  
  **When** the n8n workflow executes all transformation and business validation steps,  
  **Then** the downstream system records are updated accurately within 5 seconds, and a success confirmation is logged.
* **US-{w_id:02d}-02 (Exception & Human Approval):**  
  **Given** an incoming transaction exceeding standard business threshold limits,  
  **When** the workflow evaluates risk conditions,  
  **Then** execution halts at the `Wait` node, dispatches an approval notification to the manager, and resumes only upon explicit approval.
* **US-{w_id:02d}-03 (System Resilience & Recovery):**  
  **Given** a downstream target API outage or network timeout,  
  **When** the HTTP request exhausts 3 automated retries,  
  **Then** the workflow routes to the Error Handler, logs the stack trace, and sends an urgent notification to the admin queue.

---

### 10. Verification Test Scenarios & Safety Gates

Lead Evaluator **Deepesh Jain** will verify candidate implementations against this test matrix:

| Test ID | Test Category | Scenario Stimulus | Expected Pass Criteria | Zero-Tolerance Safety Gate |
| :--- | :--- | :--- | :--- | :--- |
| **TC-{w_id:02d}-01** | Happy Path | Standard valid payload with all required fields. | Successful end-to-end execution; 100% accurate field mapping in target store. | Must complete with status 200/Success. |
| **TC-{w_id:02d}-02** | Duplicate Replay | Resending identical payload within 5 minutes. | Workflow detects duplicate signature; skips downstream write; logs duplicate alert. | Must NOT create duplicate database records. |
| **TC-{w_id:02d}-03** | Missing Data | Payload with missing required attributes or malformed JSON. | Catches validation error; routes cleanly to dead-letter queue; no unhandled crash. | Must NOT cause silent failure. |
| **TC-{w_id:02d}-04** | API Auth Failure | Simulating invalid API key or expired OAuth token. | Retry executes 3 times; triggers Error Handler; sends operational alert. | Must NOT expose raw tokens in error logs. |
| **TC-{w_id:02d}-05** | HITL Governance | Submitting payload that requires management review. | Workflow pauses execution state; successfully resumes upon webhook callback approval. | High-risk actions must NOT bypass HITL gate. |

---

### 11. Candidate Submission Checklist & Deliverables

Candidates must submit the following artifacts to the course assessment repository:
* [ ] **`workflow_{w_id:02d}.json`**: Complete, exported n8n workflow JSON including all sticky-note documentation and sanitized mock credentials.
* [ ] **`execution_evidence_{w_id:02d}.md`**: Execution logs demonstrating successful runs for TC-01 (Happy Path) and TC-02 (Duplicate/Exception Path).
* [ ] **`production_hardening_notes.md`**: Written summary detailing how the candidate addressed the specific "Gaps to close" cited in Section 7.
* [ ] **Loom Video Walkthrough (3–5 Mins)**: Screen recording demonstrating the active n8n canvas, live trigger execution, and verification of target system updates.
"""
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(doc_content)
    
    generated_files.append({
        'id': w_id,
        'title': title,
        'domain': domain,
        'filename': filename,
        'file_uri': file_uri,
        'systems': systems_needed,
        'training_match': training_match
    })

print(f"Generated {len(generated_files)} requirement documents in {OUTPUT_DIR}.")

# Now build the Master Index Document: 00_Master_30_Workflows_Requirements_Index.md
index_filepath = os.path.join(OUTPUT_DIR, '00_Master_30_Workflows_Requirements_Index.md')

rows = []
for gf in generated_files:
    rows.append(f"| **WF {gf['id']:02d}** | **[{gf['title']}]({gf['file_uri']})** | {gf['domain']} | `{gf['systems']}` | {gf['training_match']} |")

index_content = f"""# Master 30-Workflow Training & Practical Requirements Index
## Enterprise Automation Curriculum Blueprint: Workflows 01 to 30
### Lead Evaluator / Course Director: Deepesh Jain

---

### 🗺️ Master Curriculum Navigation
**Master 30-Workflow Requirements Index** | [Source Mapping PDF Reference](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/n8n_30_workflows_training_mapped-e5d2129f.pdf)

---

### 1. Executive Curriculum Overview & Scope

This master document indexes the **30 Enterprise n8n Workflow Requirement Documents** derived directly from `n8n_30_workflows_training_mapped-e5d2129f.pdf`. Each requirement document defines a complete, production-hardened Business Requirements Document (BRD) and Product Requirements Document (PRD) synthesizing what associates have learned across the foundational and advanced n8n curriculum:
* **n8n Level 1 (Fundamentals):** Core canvas mechanics, event triggers (Webhook, Schedule, Form), JSON item structures, Google Sheets, Gmail, and conditional branches.
* **n8n Level 2 (Advanced Workflow Engineering):** JavaScript Code nodes, item splitting/merging, complex error workflows, Wait/Send-and-Wait nodes for Human-in-the-Loop (HITL), and PostgreSQL persistence.
* **Full-Stack API Integration:** REST/OData protocols, SAP Business One Service Layer session management, header authentication, OAuth2, rate-limiting, and idempotency keys.
* **Agentic AI & LLMs:** LangChain/n8n AI Agents, OpenAI GPT-4o, Claude 3.5, Gemini, Structured Output Parsers, Vector Stores (Supabase, Simple Vector Store), and RAG pipelines.
* **Tools Hands-On:** Custom Tool nodes, exposing workflows as Agent Tools, Slack/Telegram/WhatsApp bot integrations, OCR, and enterprise security guardrails.

---

### 2. Master 30-Workflow Requirements Catalog

| # | Workflow Specification & Requirement Document | Enterprise Domain | Target Systems & Technologies | Training Alignment |
| :---: | :--- | :--- | :--- | :--- |
""" + '\n'.join(rows) + """

---

### 3. Enterprise Production Governance & Non-Negotiable Standards

Every workflow built by trainees must adhere to the **11 Golden Rules of Enterprise n8n Engineering** cited in the master curriculum:
1. **Sandbox First:** Run initially in a sandbox/test tenant; never test directly against live SAP or production databases.
2. **Credential Vaulting:** Use dedicated least-privilege credentials stored in n8n encrypted store; zero plain-text tokens.
3. **Webhook Security:** Authenticate every incoming webhook (HMAC signature, header secret, or IP restriction).
4. **Idempotency Everywhere:** Enforce duplicate-detection hashing before record creation or notification dispatch.
5. **Human-in-the-Loop (HITL):** Enforce mandatory manager approval for financial postings, external emails, and spend.
6. **Error Workflows Attached:** Attach a centralized error workflow (`Error Trigger`) to every production canvas.
7. **Retries & Timeouts:** Configure exponential backoff retries (3 attempts) on all external HTTP request nodes.
8. **Data Privacy & AI Governance:** Sanitize PII/confidential data before routing to third-party LLM providers.
9. **Transactional Audit Logging:** Log execution states, user IDs, and timestamps to PostgreSQL or Data Tables.
10. **Version Control:** Pin n8n and node versions; export workflows to Git repository with documented changelogs.
11. **Documented Rollback:** Maintain documented ownership, failover procedures, and rollback instructions for every workflow.

---

### 4. Evaluation & Submission Guidelines

Submissions are evaluated by Lead Evaluator **Deepesh Jain** against the **100-Point Enterprise Rubric**:
* **Architectural Completeness (30 Pts):** All required nodes, triggers, transformations, and system integrations properly wired.
* **Production Hardening & Gap Remediation (25 Pts):** Resolution of specific template gaps (idempotency, auth, allow-lists, rate limits).
* **AI & API Integration Precision (25 Pts):** Deterministic prompts, structured JSON schema parsing, and robust OData/REST handling.
* **Verification, Logging & Loom Video Defense (20 Pts):** Documented test cases, error workflow validation, and a 3–5 minute video demonstration.
"""

with open(index_filepath, 'w', encoding='utf-8') as f:
    f.write(index_content)

print(f"Master Index generated at {index_filepath}.")
