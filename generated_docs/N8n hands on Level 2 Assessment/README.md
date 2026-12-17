# n8n Automation Engineering (Level 2 / Intermediate) — Industry Assessment Suite
## 9 Production Projects & Midterm Capstone Certification (Curriculum Topics 1 to 8)

### 🗺️ Master Directory & Quick Navigation
* [📋 Master Assessment Charter, Scoring & Schedule](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md)
* [Project 01: Fault-Tolerant Payment & Ingestion Orchestrator (Topic 1)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_01_Fault_Tolerant_Payment_Orchestrator.md)
* [Project 02: Intelligent Document & PDF Invoice Extractor (Topic 2)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_02_Intelligent_Document_and_PDF_Invoice_Extractor.md)
* [Project 03: Real-Time Lead Hygiene & Fraud Quarantine Gateway (Topic 3)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_03_Real_Time_Data_Hygiene_and_Fraud_Quarantine.md)
* [Project 04: Intelligent Support Ticket Triage & SLA Router (Topic 4)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_04_Intelligent_Support_Ticket_Triage_and_SLA_Router.md)
* [Project 05: High-Throughput Catalog Harvester & Throttler (Topic 5)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_05_High_Throughput_Pagination_and_Rate_Limited_Throttler.md)
* [Project 06: Corporate Customer 360 & Financial Aggregator (Topic 6)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_06_Customer_360_Multi_Source_and_PDF_Financials.md)
* [Project 07: Enterprise Zero-Downtime OAuth2 Token Vault (Topic 7)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_07_Enterprise_OAuth2_Token_Lifecycle_Manager.md)
* [Project 08: Resilient API Failure Monitor & DLQ Engine (Topic 8)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_08_Resilient_API_Failure_Monitor_and_DLQ_Engine.md)
* [Project 09: Unified Settlement & Reconciliation Gateway Capstone (Topics 1–8)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_09_Unified_Financial_Settlement_and_Reconciliation_Gateway.md)

---

## 🏛️ Executive Program Overview

This repository contains the official, **industry-grade enterprise assessment specifications** for **n8n Automation Engineering (Level 2 / Intermediate)** based on the competencies taught across **Topics 1 to 8**.

Every project is contextualized within realistic Fortune 500 corporate scenarios (Fintech Payment Gateways, Freight Logistics, Cybersecurity & Fraud Defense, Cloud ITSM Operations, Omnichannel E-Commerce, Commercial Banking, Identity Governance, and Site Reliability Engineering). Candidates must demonstrate production-hardened engineering standards strictly using the nodes and patterns covered in Topics 1 to 8:
* **Immediate Asynchronous Ingestion & Idempotency (Topic 1):** Webhook intake returning HTTP 202, transaction key deduplication, and SHA-256 state hashing to eliminate financial double-payouts.
* **Intelligent Document Processing / IDP (Topic 2):** Native binary PDF text parsing and JavaScript regular expressions without external OCR licensing costs.
* **Data Hygiene & Fraud Quarantine (Topic 3):** Strict `+E.164` phone formatting, RFC-compliant email validation, disposable email blacklisting, and quarantine routing for bot defense.
* **Complex Decision Systems & SLA Routing (Topic 4):** Multi-branch Switch routing with fallback triage, dynamic SLA weight calculation, and conditional notifications.
* **Resilient Pagination & Throttling (Topic 5):** Cursor/offset pagination harvesting loops, Split in Batches chunking, token bucket wait throttling, and HTTP 429 backoff handling.
* **Multi-Source Synchronization (Topic 6):** Multi-stream merging (CRM, REST orders, PDF expenses) using composite foreign keys (`merchantId`/`customerId`) to formulate unified Customer 360 financial profiles.
* **Enterprise Authentication Lifecycle (Topic 7):** OAuth2 Client Credentials token exchange, encrypted credential storage, proactive token expiration calculation, and zero-downtime refresh loops.
* **Reliability Engineering & Failure Management (Topic 8):** Node-level `Continue on Fail` isolation, HTTP status taxonomy classification (400/401/404/429/503), automated backup gateway failover, and Dead Letter Queue (DLQ) incident paging.
* **Cumulative Midterm Synthesis (Project 09):** A unified enterprise cross-border settlement clearinghouse combining all 8 foundational capabilities into a singular, cohesive end-to-end automation.

```
========================================================================================
                          KEY ASSESSMENT GOVERNANCE PARAMETERS
========================================================================================
  - Assessment Focus:           n8n Automation Engineering (Level 2 / Intermediate)
  - Curriculum Scope:           Topics 1 to 8 Strictly (No out-of-scope Topic 11-15 dependencies)
  - Project Suite:              Project 01 to Project 09 (Industry Scenarios)
  - Lead Assessor & Reviewer:   Deepesh Jain
  - Passing Score Threshold:    Minimum 70.0 / 100.0 Points per Project
  - Zero-Tolerance Gates:       100% Compliance Required (No Hardcoded Secrets, No Silent Crashes)
========================================================================================
```

---

## 📚 Master Index: Projects 01 to 09 (Topics 1 to 8)

| Project # | Project Code | Topic Reference | Industry Domain & Project Title | Allocated Time | Individual Specification File |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **Project 01** | `N8N-L2-PRJ-01` | Topic 1 | **Fault-Tolerant Payment & Asynchronous Ingestion Orchestrator**<br>*(Fintech Payment Gateway, Asynchronous Webhooks, SHA-256 Checksums, Exponential Retries)* | **2.0 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_01_Fault_Tolerant_Payment_Orchestrator.md) |
| **Project 02** | `N8N-L2-PRJ-02` | Topic 2 | **Intelligent Document & Multi-Line PDF Invoice Extractor**<br>*(Supply Chain Document AI, Binary PDF Parsing, HS Codes, Luxon UTC Normalization)* | **2.0 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_02_Intelligent_Document_and_PDF_Invoice_Extractor.md) |
| **Project 03** | `N8N-L2-PRJ-03` | Topic 3 | **Real-Time Data Hygiene, Lead Sanitization & Fraud Quarantine Gateway**<br>*(Cybersecurity & Compliance, +E.164 Phone Formatting, Burner Email Blocker, SHA-256 Deduplication)* | **2.0 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_03_Real_Time_Data_Hygiene_and_Fraud_Quarantine.md) |
| **Project 04** | `N8N-L2-PRJ-04` | Topic 4 | **Intelligent Customer Support Ticket Triage & Dynamic SLA Router**<br>*(ITSM Cloud Operations, Multi-Branch Switch Routing, ARR-Weighted SLA Calculation, On-Call Escalation)* | **1.5 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_04_Intelligent_Support_Ticket_Triage_and_SLA_Router.md) |
| **Project 05** | `N8N-L2-PRJ-05` | Topic 5 | **High-Throughput Omnichannel Catalog Harvester & Rate-Limited Throttler**<br>*(Omnichannel E-Commerce, Cursor Pagination Loops, Split in Batches, Leaky-Bucket 429 Prevention)* | **2.0 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_05_High_Throughput_Pagination_and_Rate_Limited_Throttler.md) |
| **Project 06** | `N8N-L2-PRJ-06` | Topic 6 | **Corporate Customer 360 Multi-Source Aggregator & Financial Reconciler**<br>*(Commercial Banking, CRM + Orders API + PDF Expense Reconciliation, DTI Ratio)* | **2.0 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_06_Customer_360_Multi_Source_and_PDF_Financials.md) |
| **Project 07** | `N8N-L2-PRJ-07` | Topic 7 | **Enterprise Zero-Downtime OAuth2 Token Lifecycle Manager**<br>*(Identity Governance, Client Credentials Grant, 60s Proactive Expiration Buffer, 401 Dynamic Interceptor)* | **2.0 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_07_Enterprise_OAuth2_Token_Lifecycle_Manager.md) |
| **Project 08** | `N8N-L2-PRJ-08` | Topic 8 | **Resilient API Failure Monitor, Circuit Breaker & Dead Letter Queue (DLQ)**<br>*(Site Reliability Engineering, HTTP Status Taxonomy, 429 Header Parsing, 503 Secondary Failover, DLQ Audit)* | **2.0 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_08_Resilient_API_Failure_Monitor_and_DLQ_Engine.md) |
| **Project 09** | `N8N-L2-PRJ-09` | Topics 1–8 | **Global Cross-Border Merchant Settlement & Reconciliation Gateway (Midterm Capstone)**<br>*(Master Midterm Synthesis: Idempotency, PDF Invoices, KYC Firewall, SLA Routing, FX Pagination, OAuth2 & DLQ)* | **3.5 Hours** | [View Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_09_Unified_Financial_Settlement_and_Reconciliation_Gateway.md) |

---

## 📦 Mandatory Candidate Submission Deliverables

Every candidate must bundle and submit the following four mandatory deliverables prior to technical defense sign-off with **Deepesh Jain**:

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

## 🎯 Official 100-Point Assessment Scoring Rubric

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
