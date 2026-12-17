# n8n Automation Engineering (Level 2 / Intermediate) — Assessment Charter & Master Requirements
## 9 Industry Hands-On Assessment Projects (Curriculum Topics 1 to 8)

### 📋 Executive Overview & Assessment Charter

This document establishes the official enterprise assessment framework and comprehensive project requirement specifications for the **n8n Automation Engineering Level 2 / Intermediate Assessment Suite (Curriculum Topics 1 to 8)**.

The program evaluates an automation engineer's ability to architect, build, debug, test, and document production-ready, fault-tolerant business automation workflows strictly adhering to the competencies taught in Topics 1 to 8:
* **Topic 1 (Production Workflow Planning & Design Patterns):** Asynchronous HTTP 202 webhook intake, cryptographic SHA-256 state hashing to eliminate duplicate transactions, and exponential backoff retry policies.
* **Topic 2 (Advanced Expressions & PDF Extraction):** Native binary PDF text extraction (`Extract from File`), custom JavaScript regex tokenizers, and Luxon UTC ISO 8601 timestamp normalization without paid OCR dependencies.
* **Topic 3 (Data Validation, Hygiene & Duplicate Prevention):** Strict telephone sanitization into `+E.164` international format, RFC-compliant email regex validation, disposable burner email blacklists, and SHA-256 fingerprint deduplication.
* **Topic 4 (Conditional Logic & Priority Routing):** Multi-branch `Switch` nodes with fallback triage, sentiment/urgency weighting, and dynamic SLA deadline math based on operating schedules.
* **Topic 5 (Loop Processing, Pagination & Rate-Limited Batching):** Cursor and offset pagination loops, `Split in Batches` chunking, and token-bucket `Wait` node pacing to eliminate HTTP 429 rate limit violations.
* **Topic 6 (Multi-Source Aggregation & Data Synchronization):** Multi-stream `Merge` nodes joining disparate datasets (CRM records, order transactions, and binary PDF expense receipts) using composite foreign keys.
* **Topic 7 (API Integration & OAuth2 Token Lifecycle):** OAuth2 Client Credentials grant automation, proactive token expiration calculation with a 60-second safety buffer, and dynamic re-authentication interceptors.
* **Topic 8 (API Failure Detection & Resilient Error Management):** Node-level `Continue on Fail`, HTTP status code taxonomy classification (400/401/404/429/503), automated secondary gateway failover, and Dead Letter Queue (DLQ) exception buffering.
* **Project 9 (Midterm Capstone):** A comprehensive enterprise cross-border financial settlement and reconciliation gateway synthesizing all 8 core competencies into an end-to-end, production-grade architecture.

Assessments are governed and reviewed under the direct evaluation of **Deepesh Jain** (Course Lead / Lead Evaluator).

---

### ⏱️ Master Project Matrix (Projects 1 to 9 — Topics 1 to 8)

| Project # | Project Code | Topic Alignment | Industry Domain & Project Title | Allocated Time | Core Topics 1–8 Technology Stack | Specification File |
| :---: | :--- | :---: | :--- | :---: | :--- | :--- |
| **Project 01** | `N8N-L2-PRJ-01` | **Topic 1** | **Fault-Tolerant Payment & Asynchronous Ingestion Orchestrator** | 2.0 Hours | Webhook (Immediate 202), SHA-256 Idempotency Checksum, Exponential Retries | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_01_Fault_Tolerant_Payment_Orchestrator.md) |
| **Project 02** | `N8N-L2-PRJ-02` | **Topic 2** | **Intelligent Document & Multi-Line PDF Invoice Extractor** | 2.0 Hours | `Extract from File (PDF)`, Regex Parsing Engine, Luxon UTC ISO 8601 Dates | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_02_Intelligent_Document_and_PDF_Invoice_Extractor.md) |
| **Project 03** | `N8N-L2-PRJ-03` | **Topic 3** | **Real-Time Data Hygiene, Lead Sanitization & Fraud Quarantine Gateway** | 2.0 Hours | `+E.164` Phone Sanitization, RFC Email Regex, Disposable Domain Filter, Hash Deduplication | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_03_Real_Time_Data_Hygiene_and_Fraud_Quarantine.md) |
| **Project 04** | `N8N-L2-PRJ-04` | **Topic 4** | **Intelligent Customer Support Ticket Triage & Dynamic SLA Router** | 1.5 Hours | Multi-Branch `Switch` Node, Sentiment/Urgency Matrix, Dynamic Luxon SLA Math | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_04_Intelligent_Support_Ticket_Triage_and_SLA_Router.md) |
| **Project 05** | `N8N-L2-PRJ-05` | **Topic 5** | **High-Throughput Omnichannel Catalog Harvester & Rate-Limited Throttler** | 2.0 Hours | Cursor Pagination Loop, `Split in Batches`, `Wait` Node Throttling, HTTP 429 Prevention | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_05_High_Throughput_Pagination_and_Rate_Limited_Throttler.md) |
| **Project 06** | `N8N-L2-PRJ-06` | **Topic 6** | **Corporate Customer 360 Multi-Source Aggregator & Financial Reconciler** | 2.0 Hours | Multi-Stream `Merge` Node by Composite Key, CRM + REST Order API + PDF Receipts | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_06_Customer_360_Multi_Source_and_PDF_Financials.md) |
| **Project 07** | `N8N-L2-PRJ-07` | **Topic 7** | **Enterprise Zero-Downtime OAuth2 Token Lifecycle Manager** | 2.0 Hours | OAuth2 Client Credentials Grant, 60s Proactive Expiration Buffer, Dynamic Re-Auth | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_07_Enterprise_OAuth2_Token_Lifecycle_Manager.md) |
| **Project 08** | `N8N-L2-PRJ-08` | **Topic 8** | **Resilient API Failure Monitor, Circuit Breaker & Dead Letter Queue (DLQ)** | 2.0 Hours | `Error Trigger` Node, Node-Level `Continue on Fail`, HTTP Taxonomy (429/503), DLQ Dispatch | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_08_Resilient_API_Failure_Monitor_and_DLQ_Engine.md) |
| **Project 09** | `N8N-L2-PRJ-09` | **Topics 1–8** | **Global Cross-Border Merchant Settlement & Reconciliation Gateway (Midterm Capstone)** | 3.5 Hours | End-to-End Synthesis: Idempotency, PDF Invoices, KYC Firewall, SLA Routing, FX Pagination, OAuth2 & DLQ | [Open Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_09_Unified_Financial_Settlement_and_Reconciliation_Gateway.md) |

---

## 🏛️ Assessment Governance, Methodology & Evaluation Charter

### 1. Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Target Audience** | Enterprise Automation Engineers, Integration Developers, Systems Architects |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Curriculum Scope** | **Topics 1 to 8** (n8n Hands-On Level 2 / Intermediate) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** per project (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs required. All projects execute using native n8n nodes, Free Mock APIs ([DummyJSON](https://dummyjson.com/custom-response)), or Postman Mock Servers. |

---

### 2. Mandatory Candidate Submission Package

Every candidate must bundle and submit the following four core deliverables prior to their defense evaluation with **Deepesh Jain**:

```
========================================================================================
                          CANDIDATE SUBMISSION DELIVERABLES
========================================================================================
  [1] N8N WORKFLOW JSON (.json)          --> Complete deployable workflow export
  [2] TEST EXECUTION EVIDENCE (.pdf/.md) --> Payloads, live n8n execution IDs, output logs
  [3] SYNTHETIC MOCK ASSET PACK (.zip)   --> Test PDF documents, mock JSON data schemas
  [4] NARRATED WALKTHROUGH VIDEO (.mp4)  --> 7 to 10 min live execution, error demo & defense
========================================================================================
```

---

### 3. Official 100-Point Assessment Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **1. Functional Completeness & Architecture** | **35** | Workflow executes end-to-end without unhandled interruptions; triggers, logic conditions, PDF extraction, API integrations, and state handling perform strictly as specified. |
| **2. Data Mapping & Expression Precision** | **20** | Rigorous use of Code nodes, JavaScript regex, Luxon date functions, and canonical JSON mapping. Zero raw unhandled string errors or array indexing faults. |
| **3. Reliability, Retries & Error Handling** | **15** | Effective use of `Continue on Fail`, exponential backoff retries, error taxonomy classification, and Dead Letter Queue (DLQ) exception buffering. |
| **4. Security, Secrets & Idempotency** | **15** | SHA-256 state hashing to eliminate duplicate transactions, OAuth2 token expiration management with 60s buffer, zero plaintext credentials on canvas. |
| **5. Testing Evidence & Verification** | **10** | Comprehensive test execution matrix submitted with verifiable live n8n execution IDs covering happy path, duplicate/malformed inputs, and recovery. |
| **6. Code Hygiene & Technical Defense** | **5** | Descriptive `Action_TargetName` node naming, color-coded Sticky Notes demarcating workflow zones, and articulate defense with Deepesh Jain. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

---

### 🛑 Zero-Tolerance Quality Gates (Immediate Failure)
* **Gate 1: Exposed Plaintext Credentials:** Storing raw API tokens, passwords, or OAuth2 secrets in canvas node parameters or code scripts.
* **Gate 2: Silent Flow Failures:** Allowing unexpected API faults, network drops, or document parsing errors to crash without recording an audit event or alerting an engineer.
* **Gate 3: Fabricated Execution Evidence:** Submitting mock run summaries without verifiable live n8n execution IDs and timestamped execution records.
* **Gate 4: Unbounded Batch Loops:** Implementing batch looping or pagination without validated exit conditions, inducing infinite execution cycles.

---

*Lead Evaluator & Program Director: **Deepesh Jain***
