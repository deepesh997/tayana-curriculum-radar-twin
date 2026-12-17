# SAP & n8n Hands-On Course: Master Assessment Document
## Complete 20-Topic Practical Assessment Specifications & Evaluation Blueprint
### *Calibrated with Official SAP Discovery Center AI Agents & Joule Studio Architecture*

---

### 📋 Executive Assessment Charter & Governance
| Parameter | Specification |
| :--- | :--- |
| **Course Title** | SAP Joule Studio & n8n: Agentic Enterprise Automation |
| **Lead Evaluator** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Curriculum Scope** | 20 Enterprise AI Agent Topics (AD.1 to AD.7) |
| **Passing Threshold** | 70.0 / 100.0 Points (100% on Zero-Tolerance Gates) |
| **Submission Deliverables** | n8n Workflow JSON, Test Evidence Matrix, Loom/YouTube Walkthrough Video |

---

### 📑 Master Assessment Index
* **Topic 1 (AD.1.4):** [Accounts Payable Orchestration Agent (Cloud ERP)](#topic-1--assessment) — *Domain: Autonomous Finance*
* **Topic 2 (AD.1.2):** [Accounting Accruals Agent (Cloud ERP)](#topic-2--assessment) — *Domain: Autonomous Finance*
* **Topic 3 (AD.1.5):** [Accounts Receivable Orchestration Agent](#topic-3--assessment) — *Domain: Autonomous Finance*
* **Topic 4 (AD.1.2):** [AP Exception Agent](#topic-4--assessment) — *Domain: Autonomous Finance*
* **Topic 5 (AD.2.2):** [Central Purchase Contract Agent](#topic-5--assessment) — *Domain: Autonomous Spend*
* **Topic 6 (AD.2):** [Contract Leakage and Price Compliance Agent](#topic-6--assessment) — *Domain: Autonomous Spend*
* **Topic 7 (AD.2):** [Category Sourcing Opportunity Agent](#topic-7--assessment) — *Domain: Autonomous Spend*
* **Topic 8 (AD.2):** [Commercial Procurement Request Agent](#topic-8--assessment) — *Domain: Autonomous Spend*
* **Topic 9 (AD.3.4):** [Delivery Creation Agent](#topic-9--assessment) — *Domain: Autonomous SCM*
* **Topic 10 (AD.3):** [Component Availability Risk Agent](#topic-10--assessment) — *Domain: Autonomous SCM*
* **Topic 11 (AD.3.5):** [Batch Optimization Agent](#topic-11--assessment) — *Domain: Autonomous SCM*
* **Topic 12 (AD.3):** [Cycle Count Optimization Agent](#topic-12--assessment) — *Domain: Autonomous SCM*
* **Topic 13 (AD.4.4):** [Employee Data Integration Agent](#topic-13--assessment) — *Domain: Autonomous HCM*
* **Topic 14 (AD.4.4):** [Compensation Guidance Agent](#topic-14--assessment) — *Domain: Autonomous HCM*
* **Topic 15 (AD.5.2):** [Conversational Sales Order Creation Agent](#topic-15--assessment) — *Domain: Autonomous CX*
* **Topic 16 (AD.5.3):** [Case Management Orchestration Agent](#topic-16--assessment) — *Domain: Autonomous CX*
* **Topic 17 (AD.6.2):** [ALM Alert Resolution Agent](#topic-17--assessment) — *Domain: Business AI Platform*
* **Topic 18 (AD.6):** [Days Sales Outstanding (DSO) Insights Agent](#topic-18--assessment) — *Domain: Business AI Platform*
* **Topic 19 (AD.7):** [Spare Parts Request Processing Agent](#topic-19--assessment) — *Domain: Industry AI*
* **Topic 20 (AD.7):** [Tender Analysis Agent](#topic-20--assessment) — *Domain: Industry AI*

---

<a name="topic-1--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 1 — ASSESSMENT
### Accounts Payable Orchestration Agent (Cloud ERP)
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.1.4 • Domain: Autonomous Finance*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Accounts Payable Orchestration Agent (Cloud ERP)** (SAP Discovery Center Process Code: `AD.1.4`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_SUPPLIERINVOICE_PROCESS_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Finance addressed by SAP Agent `AD.1.4`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-ap-orchestration`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_SUPPLIERINVOICE_PROCESS_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Verifies unit price tolerances, delivered quantities vs invoiced quantities, and payment block codes (R = Verification block, ZL = Manual hold).), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 1 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 1 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 1 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic1-ap-orchestration` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Accounts Payable Orchestration Agent (Cloud ERP) intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-ap-orchestration`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_SUPPLIERINVOICE_PROCESS_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_SupplierInvoice, A_SupplierInvoiceItemPurOrd, A_PurchaseOrderItem`).
  2. Implement deterministic evaluation: Verifies unit price tolerances, delivered quantities vs invoiced quantities, and payment block codes (R = Verification block, ZL = Manual hold)..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Finance identified and scoped under Process Code `AD.1.4` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_SUPPLIERINVOICE_PROCESS_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Verifies unit price tolerances, delivered quantities vs invoiced quantities, and payment block codes (R = Verification block, ZL = Manual hold).) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic1-ap-orchestration` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Finance.
* **OData Integrity & Security:** Target SAP entities (`A_SupplierInvoice, A_SupplierInvoiceItemPurOrd, A_PurchaseOrderItem`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_1_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_1_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-2--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 2 — ASSESSMENT
### Accounting Accruals Agent (Cloud ERP)
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.1.2 • Domain: Autonomous Finance*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Accounting Accruals Agent (Cloud ERP)** (SAP Discovery Center Process Code: `AD.1.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_JOURNALENTRY_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Finance addressed by SAP Agent `AD.1.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-accruals-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_JOURNALENTRY_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Computes unbilled liability: (DeliveredQty - InvoicedQty) * NetPrice; routes amounts >= $5,000 for manager approval; formats double-entry accounting records (Debit Expense, Credit Accruals).), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 2 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 2 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 2 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic2-accounting-accruals` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Accounting Accruals Agent (Cloud ERP) intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-accruals-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_JOURNALENTRY_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_JOURNALENTRY_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_PurchaseOrderItem, A_JournalEntryCreateRequest, A_JournalEntryItemBasic`).
  2. Implement deterministic evaluation: Computes unbilled liability: (DeliveredQty - InvoicedQty) * NetPrice; routes amounts >= $5,000 for manager approval; formats double-entry accounting records (Debit Expense, Credit Accruals)..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Finance identified and scoped under Process Code `AD.1.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_JOURNALENTRY_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Computes unbilled liability: (DeliveredQty - InvoicedQty) * NetPrice; routes amounts >= $5,000 for manager approval; formats double-entry accounting records (Debit Expense, Credit Accruals).) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic2-accounting-accruals` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Finance.
* **OData Integrity & Security:** Target SAP entities (`A_PurchaseOrderItem, A_JournalEntryCreateRequest, A_JournalEntryItemBasic`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_2_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_2_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-3--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 3 — ASSESSMENT
### Accounts Receivable Orchestration Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.1.5 • Domain: Autonomous Finance*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Accounts Receivable Orchestration Agent** (SAP Discovery Center Process Code: `AD.1.5`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_OPERATIONAL_ACCRECVBL_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Finance addressed by SAP Agent `AD.1.5`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-ar-orchestration`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_OPERATIONAL_ACCRECVBL_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Calculates net overdue days from BaselineDueDate, partitions open receivables into 4 aging tiers, flags disputed deductions, and computes credit utilization percentage against approved limit.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 3 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 3 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 3 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic3-ar-orchestration` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Accounts Receivable Orchestration Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-ar-orchestration`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_OPERATIONAL_ACCRECVBL_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_OPERATIONAL_ACCRECVBL_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_OperationalAcctsRecvblItem, A_Customer, A_BusinessPartner`).
  2. Implement deterministic evaluation: Calculates net overdue days from BaselineDueDate, partitions open receivables into 4 aging tiers, flags disputed deductions, and computes credit utilization percentage against approved limit..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Finance identified and scoped under Process Code `AD.1.5` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_OPERATIONAL_ACCRECVBL_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Calculates net overdue days from BaselineDueDate, partitions open receivables into 4 aging tiers, flags disputed deductions, and computes credit utilization percentage against approved limit.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic3-ar-orchestration` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Finance.
* **OData Integrity & Security:** Target SAP entities (`A_OperationalAcctsRecvblItem, A_Customer, A_BusinessPartner`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_3_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_3_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-4--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 4 — ASSESSMENT
### AP Exception Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.1.2 • Domain: Autonomous Finance*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **AP Exception Agent** (SAP Discovery Center Process Code: `AD.1.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_SUPPLIERINVOICE_PROCESS_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Finance addressed by SAP Agent `AD.1.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-ap-exception-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_SUPPLIERINVOICE_PROCESS_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Evaluates cash discount expiry deadlines against current system date; scores financial risk of lost discounts (e.g. 2/10 Net 30); identifies price variances exceeding tolerance keys (PP).), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 4 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 4 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 4 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic4-ap-exception` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the AP Exception Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-ap-exception-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_SUPPLIERINVOICE_PROCESS_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_SupplierInvoice, A_SupplierInvoiceItemPurOrd, A_PurchaseOrderItem`).
  2. Implement deterministic evaluation: Evaluates cash discount expiry deadlines against current system date; scores financial risk of lost discounts (e.g. 2/10 Net 30); identifies price variances exceeding tolerance keys (PP)..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Finance identified and scoped under Process Code `AD.1.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_SUPPLIERINVOICE_PROCESS_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Evaluates cash discount expiry deadlines against current system date; scores financial risk of lost discounts (e.g. 2/10 Net 30); identifies price variances exceeding tolerance keys (PP).) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic4-ap-exception` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Finance.
* **OData Integrity & Security:** Target SAP entities (`A_SupplierInvoice, A_SupplierInvoiceItemPurOrd, A_PurchaseOrderItem`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_4_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_4_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-5--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 5 — ASSESSMENT
### Central Purchase Contract Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.2.2 • Domain: Autonomous Spend*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Central Purchase Contract Agent** (SAP Discovery Center Process Code: `AD.2.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_PURCHASECONTRACT_PROCESS_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Spend addressed by SAP Agent `AD.2.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-purchase-contract-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_PURCHASECONTRACT_PROCESS_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Calculates contract consumption ratio: (ReleasedQuantity / TargetQuantity) * 100; evaluates remaining days until ValidityEndDate; triggers renegotiation alerts when consumption exceeds 85%.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 5 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 5 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 5 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic5-purchase-contract` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Central Purchase Contract Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-purchase-contract-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_PURCHASECONTRACT_PROCESS_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASECONTRACT_PROCESS_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_PurchaseContract, A_PurchaseContractItem, A_PurContractItemCondition`).
  2. Implement deterministic evaluation: Calculates contract consumption ratio: (ReleasedQuantity / TargetQuantity) * 100; evaluates remaining days until ValidityEndDate; triggers renegotiation alerts when consumption exceeds 85%..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Spend identified and scoped under Process Code `AD.2.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_PURCHASECONTRACT_PROCESS_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Calculates contract consumption ratio: (ReleasedQuantity / TargetQuantity) * 100; evaluates remaining days until ValidityEndDate; triggers renegotiation alerts when consumption exceeds 85%.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic5-purchase-contract` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Spend.
* **OData Integrity & Security:** Target SAP entities (`A_PurchaseContract, A_PurchaseContractItem, A_PurContractItemCondition`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_5_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_5_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-6--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 6 — ASSESSMENT
### Contract Leakage and Price Compliance Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.2 • Domain: Autonomous Spend*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Contract Leakage and Price Compliance Agent** (SAP Discovery Center Process Code: `AD.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_PURCHASEORDER_PROCESS_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Spend addressed by SAP Agent `AD.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-contract-leakage-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_PURCHASEORDER_PROCESS_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Cross-references purchase order line net prices against active contract price matrices; calculates price variance leakages: (POPrice - ContractPrice) * OrderedQty; flags non-linked POs.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 6 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 6 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 6 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic6-contract-leakage` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Contract Leakage and Price Compliance Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-contract-leakage-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_PURCHASEORDER_PROCESS_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_PurchaseOrder, A_PurchaseOrderItem, A_PurchaseContractItem`).
  2. Implement deterministic evaluation: Cross-references purchase order line net prices against active contract price matrices; calculates price variance leakages: (POPrice - ContractPrice) * OrderedQty; flags non-linked POs..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Spend identified and scoped under Process Code `AD.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_PURCHASEORDER_PROCESS_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Cross-references purchase order line net prices against active contract price matrices; calculates price variance leakages: (POPrice - ContractPrice) * OrderedQty; flags non-linked POs.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic6-contract-leakage` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Spend.
* **OData Integrity & Security:** Target SAP entities (`A_PurchaseOrder, A_PurchaseOrderItem, A_PurchaseContractItem`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_6_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_6_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-7--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 7 — ASSESSMENT
### Category Sourcing Opportunity Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.2 • Domain: Autonomous Spend*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Category Sourcing Opportunity Agent** (SAP Discovery Center Process Code: `AD.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_PURCHASINGSOURCE_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Spend addressed by SAP Agent `AD.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-category-sourcing-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_PURCHASINGSOURCE_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Clusters supplier spend by Material Group / UNSPC codes; identifies tail-spend suppliers (< $50k annual spend); calculates projected cost savings (5-12%) from category consolidation.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 7 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 7 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 7 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic7-category-sourcing` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Category Sourcing Opportunity Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-category-sourcing-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_PURCHASINGSOURCE_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASINGSOURCE_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_PurchasingSource, A_PurchaseOrderItem, A_BusinessPartner`).
  2. Implement deterministic evaluation: Clusters supplier spend by Material Group / UNSPC codes; identifies tail-spend suppliers (< $50k annual spend); calculates projected cost savings (5-12%) from category consolidation..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Spend identified and scoped under Process Code `AD.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_PURCHASINGSOURCE_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Clusters supplier spend by Material Group / UNSPC codes; identifies tail-spend suppliers (< $50k annual spend); calculates projected cost savings (5-12%) from category consolidation.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic7-category-sourcing` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Spend.
* **OData Integrity & Security:** Target SAP entities (`A_PurchasingSource, A_PurchaseOrderItem, A_BusinessPartner`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_7_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_7_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-8--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 8 — ASSESSMENT
### Commercial Procurement Request Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.2 • Domain: Autonomous Spend*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Commercial Procurement Request Agent** (SAP Discovery Center Process Code: `AD.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_PURCHASEREQUISITION_PROCESS_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous Spend addressed by SAP Agent `AD.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-commercial-pr-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_PURCHASEREQUISITION_PROCESS_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Validates requisition total against cost center available balance; verifies GL account mapping; routes low-value requests (< $1,000) for auto-approval, high-value for dual manager sign-off.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 8 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 8 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 8 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic8-commercial-pr` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Commercial Procurement Request Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-commercial-pr-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_PURCHASEREQUISITION_PROCESS_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASEREQUISITION_PROCESS_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_PurchaseRequisitionHeader, A_PurchaseRequisitionItem, A_CostCenter`).
  2. Implement deterministic evaluation: Validates requisition total against cost center available balance; verifies GL account mapping; routes low-value requests (< $1,000) for auto-approval, high-value for dual manager sign-off..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous Spend identified and scoped under Process Code `AD.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_PURCHASEREQUISITION_PROCESS_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Validates requisition total against cost center available balance; verifies GL account mapping; routes low-value requests (< $1,000) for auto-approval, high-value for dual manager sign-off.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic8-commercial-pr` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous Spend.
* **OData Integrity & Security:** Target SAP entities (`A_PurchaseRequisitionHeader, A_PurchaseRequisitionItem, A_CostCenter`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_8_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_8_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-9--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 9 — ASSESSMENT
### Delivery Creation Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.3.4 • Domain: Autonomous SCM*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Delivery Creation Agent** (SAP Discovery Center Process Code: `AD.3.4`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_OUTBOUND_DELIVERY_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous SCM addressed by SAP Agent `AD.3.4`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-delivery-creation-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_OUTBOUND_DELIVERY_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Checks confirmed schedule line delivery dates against current shipping window; verifies picking location availability; executes BAPI/OData delivery creation without warehouse bottleneck.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 9 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 9 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 9 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic9-delivery-creation` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Delivery Creation Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-delivery-creation-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_OUTBOUND_DELIVERY_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_OUTBOUND_DELIVERY_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_OutbDeliveryHeader, A_OutbDeliveryItem, A_SalesOrderScheduleLine`).
  2. Implement deterministic evaluation: Checks confirmed schedule line delivery dates against current shipping window; verifies picking location availability; executes BAPI/OData delivery creation without warehouse bottleneck..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous SCM identified and scoped under Process Code `AD.3.4` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_OUTBOUND_DELIVERY_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Checks confirmed schedule line delivery dates against current shipping window; verifies picking location availability; executes BAPI/OData delivery creation without warehouse bottleneck.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic9-delivery-creation` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous SCM.
* **OData Integrity & Security:** Target SAP entities (`A_OutbDeliveryHeader, A_OutbDeliveryItem, A_SalesOrderScheduleLine`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_9_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_9_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-10--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 10 — ASSESSMENT
### Component Availability Risk Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.3 • Domain: Autonomous SCM*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Component Availability Risk Agent** (SAP Discovery Center Process Code: `AD.3`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_PRODUCTION_ORDER_2_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous SCM addressed by SAP Agent `AD.3`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-component-risk-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_PRODUCTION_ORDER_2_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Compares required component quantities against unrestricted plant stock and in-transit POs; calculates production line stoppage risk score (Low, Medium, Critical); generates expediting alerts.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 10 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 10 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 10 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic10-component-risk` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Component Availability Risk Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-component-risk-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_PRODUCTION_ORDER_2_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PRODUCTION_ORDER_2_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_ProductionOrder2, A_ProductionOrderItem2, A_MaterialStock`).
  2. Implement deterministic evaluation: Compares required component quantities against unrestricted plant stock and in-transit POs; calculates production line stoppage risk score (Low, Medium, Critical); generates expediting alerts..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous SCM identified and scoped under Process Code `AD.3` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_PRODUCTION_ORDER_2_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Compares required component quantities against unrestricted plant stock and in-transit POs; calculates production line stoppage risk score (Low, Medium, Critical); generates expediting alerts.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic10-component-risk` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous SCM.
* **OData Integrity & Security:** Target SAP entities (`A_ProductionOrder2, A_ProductionOrderItem2, A_MaterialStock`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_10_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_10_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-11--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 11 — ASSESSMENT
### Batch Optimization Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.3.5 • Domain: Autonomous SCM*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Batch Optimization Agent** (SAP Discovery Center Process Code: `AD.3.5`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_BATCH_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous SCM addressed by SAP Agent `AD.3.5`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-batch-optimization-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_BATCH_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Sorts available batches by ShelfLifeExpirationDate; filters out restricted/quarantined status codes; allocates oldest viable compliant batches to minimize scrap and write-offs.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 11 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 11 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 11 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic11-batch-optimization` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Batch Optimization Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-batch-optimization-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_BATCH_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_BATCH_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_Batch, A_BatchCharacteristic, A_MaterialStock`).
  2. Implement deterministic evaluation: Sorts available batches by ShelfLifeExpirationDate; filters out restricted/quarantined status codes; allocates oldest viable compliant batches to minimize scrap and write-offs..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous SCM identified and scoped under Process Code `AD.3.5` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_BATCH_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Sorts available batches by ShelfLifeExpirationDate; filters out restricted/quarantined status codes; allocates oldest viable compliant batches to minimize scrap and write-offs.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic11-batch-optimization` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous SCM.
* **OData Integrity & Security:** Target SAP entities (`A_Batch, A_BatchCharacteristic, A_MaterialStock`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_11_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_11_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-12--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 12 — ASSESSMENT
### Cycle Count Optimization Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.3 • Domain: Autonomous SCM*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Cycle Count Optimization Agent** (SAP Discovery Center Process Code: `AD.3`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_PHYSICAL_INVENTORY_DOC_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous SCM addressed by SAP Agent `AD.3`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-cycle-count-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_PHYSICAL_INVENTORY_DOC_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Analyzes picking transaction velocity and variance history to assign count priority; creates physical inventory docs; evaluates count differences against tolerance thresholds ($100 / 5%).), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 12 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 12 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 12 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic12-cycle-count` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Cycle Count Optimization Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-cycle-count-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_PHYSICAL_INVENTORY_DOC_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PHYSICAL_INVENTORY_DOC_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_PhysicalInventoryDocHeader, A_PhysicalInventoryDocItem, A_MaterialStock`).
  2. Implement deterministic evaluation: Analyzes picking transaction velocity and variance history to assign count priority; creates physical inventory docs; evaluates count differences against tolerance thresholds ($100 / 5%)..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous SCM identified and scoped under Process Code `AD.3` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_PHYSICAL_INVENTORY_DOC_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Analyzes picking transaction velocity and variance history to assign count priority; creates physical inventory docs; evaluates count differences against tolerance thresholds ($100 / 5%).) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic12-cycle-count` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous SCM.
* **OData Integrity & Security:** Target SAP entities (`A_PhysicalInventoryDocHeader, A_PhysicalInventoryDocItem, A_MaterialStock`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_12_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_12_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-13--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 13 — ASSESSMENT
### Employee Data Integration Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.4.4 • Domain: Autonomous HCM*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Employee Data Integration Agent** (SAP Discovery Center Process Code: `AD.4.4`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_BUSINESS_PARTNER`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous HCM addressed by SAP Agent `AD.4.4`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-employee-integration-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_BUSINESS_PARTNER`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Validates national ID and tax formatting; checks existence of BP records; synchronizes employee employment status, cost center assignment, and generates employee vendor ledger accounts.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 13 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 13 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 13 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic13-employee-integration` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Employee Data Integration Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-employee-integration-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_BUSINESS_PARTNER` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_BUSINESS_PARTNER` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_BusinessPartner, A_BusinessPartnerRole, EmpEmployment, PerPersonal`).
  2. Implement deterministic evaluation: Validates national ID and tax formatting; checks existence of BP records; synchronizes employee employment status, cost center assignment, and generates employee vendor ledger accounts..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous HCM identified and scoped under Process Code `AD.4.4` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_BUSINESS_PARTNER`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Validates national ID and tax formatting; checks existence of BP records; synchronizes employee employment status, cost center assignment, and generates employee vendor ledger accounts.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic13-employee-integration` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous HCM.
* **OData Integrity & Security:** Target SAP entities (`A_BusinessPartner, A_BusinessPartnerRole, EmpEmployment, PerPersonal`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_13_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_13_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-14--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 14 — ASSESSMENT
### Compensation Guidance Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.4.4 • Domain: Autonomous HCM*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Compensation Guidance Agent** (SAP Discovery Center Process Code: `AD.4.4`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_BUSINESS_PARTNER`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous HCM addressed by SAP Agent `AD.4.4`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-compensation-guidance-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_BUSINESS_PARTNER`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Calculates employee Compa-Ratio = (CurrentSalary / PayGradeMidpoint) * 100; evaluates proposed merit percentage against performance rating matrix; checks department total budget pool.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 14 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 14 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 14 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic14-compensation-guidance` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Compensation Guidance Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-compensation-guidance-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_BUSINESS_PARTNER` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_BUSINESS_PARTNER` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`EmpCompensation, CompSalary, PayGradeLevel, A_BusinessPartner`).
  2. Implement deterministic evaluation: Calculates employee Compa-Ratio = (CurrentSalary / PayGradeMidpoint) * 100; evaluates proposed merit percentage against performance rating matrix; checks department total budget pool..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous HCM identified and scoped under Process Code `AD.4.4` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_BUSINESS_PARTNER`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Calculates employee Compa-Ratio = (CurrentSalary / PayGradeMidpoint) * 100; evaluates proposed merit percentage against performance rating matrix; checks department total budget pool.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic14-compensation-guidance` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous HCM.
* **OData Integrity & Security:** Target SAP entities (`EmpCompensation, CompSalary, PayGradeLevel, A_BusinessPartner`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_14_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_14_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-15--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 15 — ASSESSMENT
### Conversational Sales Order Creation Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.5.2 • Domain: Autonomous CX*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Conversational Sales Order Creation Agent** (SAP Discovery Center Process Code: `AD.5.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_SALES_ORDER_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous CX addressed by SAP Agent `AD.5.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-sales-order-creation-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_SALES_ORDER_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Calculates order net value with customer discount conditions; performs Available-to-Promise (ATP) stock confirmation; checks credit limit block; returns confirmed SAP sales order number.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 15 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 15 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 15 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic15-sales-order-creation` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Conversational Sales Order Creation Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-sales-order-creation-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_SALES_ORDER_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_SALES_ORDER_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_SalesOrder, A_SalesOrderItem, A_CustomerMaterial`).
  2. Implement deterministic evaluation: Calculates order net value with customer discount conditions; performs Available-to-Promise (ATP) stock confirmation; checks credit limit block; returns confirmed SAP sales order number..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous CX identified and scoped under Process Code `AD.5.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_SALES_ORDER_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Calculates order net value with customer discount conditions; performs Available-to-Promise (ATP) stock confirmation; checks credit limit block; returns confirmed SAP sales order number.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic15-sales-order-creation` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous CX.
* **OData Integrity & Security:** Target SAP entities (`A_SalesOrder, A_SalesOrderItem, A_CustomerMaterial`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_15_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_15_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-16--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 16 — ASSESSMENT
### Case Management Orchestration Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.5.3 • Domain: Autonomous CX*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Case Management Orchestration Agent** (SAP Discovery Center Process Code: `AD.5.3`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_EQUIPMENT_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Autonomous CX addressed by SAP Agent `AD.5.3`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-case-management-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_EQUIPMENT_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Evaluates ticket priority against customer SLA tiers (Platinum, Gold, Standard); checks active equipment warranty expiration dates; generates S/4HANA Service Order with target response time.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 16 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 16 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 16 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic16-case-management` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Case Management Orchestration Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-case-management-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_EQUIPMENT_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_EQUIPMENT_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_Equipment, A_ServiceOrder, ServiceCaseCollection`).
  2. Implement deterministic evaluation: Evaluates ticket priority against customer SLA tiers (Platinum, Gold, Standard); checks active equipment warranty expiration dates; generates S/4HANA Service Order with target response time..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Autonomous CX identified and scoped under Process Code `AD.5.3` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_EQUIPMENT_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Evaluates ticket priority against customer SLA tiers (Platinum, Gold, Standard); checks active equipment warranty expiration dates; generates S/4HANA Service Order with target response time.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic16-case-management` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Autonomous CX.
* **OData Integrity & Security:** Target SAP entities (`A_Equipment, A_ServiceOrder, ServiceCaseCollection`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_16_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_16_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-17--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 17 — ASSESSMENT
### ALM Alert Resolution Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.6.2 • Domain: Business AI Platform*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **ALM Alert Resolution Agent** (SAP Discovery Center Process Code: `AD.6.2`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_S4HANA_ODATA_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Business AI Platform addressed by SAP Agent `AD.6.2`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-alm-alert-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_S4HANA_ODATA_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Parses error stack traces (e.g. CX_SY_REF_IS_NULL, HTTP 504); classifies alert into transient network failure vs data mapping defect; triggers automated re-try or escalation to basis team.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 17 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 17 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 17 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic17-alm-alert-resolution` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the ALM Alert Resolution Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-alm-alert-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_S4HANA_ODATA_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_S4HANA_ODATA_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`ALMAlertCollection, AIFMessageMonitoring, SystemLogEvents`).
  2. Implement deterministic evaluation: Parses error stack traces (e.g. CX_SY_REF_IS_NULL, HTTP 504); classifies alert into transient network failure vs data mapping defect; triggers automated re-try or escalation to basis team..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Business AI Platform identified and scoped under Process Code `AD.6.2` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_S4HANA_ODATA_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Parses error stack traces (e.g. CX_SY_REF_IS_NULL, HTTP 504); classifies alert into transient network failure vs data mapping defect; triggers automated re-try or escalation to basis team.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic17-alm-alert-resolution` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Business AI Platform.
* **OData Integrity & Security:** Target SAP entities (`ALMAlertCollection, AIFMessageMonitoring, SystemLogEvents`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_17_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_17_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-18--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 18 — ASSESSMENT
### Days Sales Outstanding (DSO) Insights Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.6 • Domain: Business AI Platform*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Days Sales Outstanding (DSO) Insights Agent** (SAP Discovery Center Process Code: `AD.6`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_JOURNALENTRY_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Business AI Platform addressed by SAP Agent `AD.6`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-dso-insights-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_JOURNALENTRY_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Computes DSO formula: (Total Open Receivables / Gross Credit Sales) * 365; clusters delinquency by customer industry and geography; simulates cash inflow impact of 5-day DSO reduction.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 18 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 18 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 18 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic18-dso-insights` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Days Sales Outstanding (DSO) Insights Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-dso-insights-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_JOURNALENTRY_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_JOURNALENTRY_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_OperationalAcctsRecvblItem, A_Customer, AnalyticsReceivablesView`).
  2. Implement deterministic evaluation: Computes DSO formula: (Total Open Receivables / Gross Credit Sales) * 365; clusters delinquency by customer industry and geography; simulates cash inflow impact of 5-day DSO reduction..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Business AI Platform identified and scoped under Process Code `AD.6` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_JOURNALENTRY_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Computes DSO formula: (Total Open Receivables / Gross Credit Sales) * 365; clusters delinquency by customer industry and geography; simulates cash inflow impact of 5-day DSO reduction.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic18-dso-insights` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Business AI Platform.
* **OData Integrity & Security:** Target SAP entities (`A_OperationalAcctsRecvblItem, A_Customer, AnalyticsReceivablesView`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_18_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_18_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-19--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 19 — ASSESSMENT
### Spare Parts Request Processing Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.7 • Domain: Industry AI*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Spare Parts Request Processing Agent** (SAP Discovery Center Process Code: `AD.7`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_MAINTENANCEORDER_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Industry AI addressed by SAP Agent `AD.7`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-spare-parts-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_MAINTENANCEORDER_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Matches technician spare parts description against equipment BOM; checks plant unrestricted stock; reserves inventory or automatically generates purchase requisition (PR) for zero-stock parts.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 19 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 19 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 19 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic19-spare-parts` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Spare Parts Request Processing Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-spare-parts-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_MAINTENANCEORDER_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_MAINTENANCEORDER_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_MaintenanceOrder, A_MaintenanceOrderComponent, A_MaterialStock`).
  2. Implement deterministic evaluation: Matches technician spare parts description against equipment BOM; checks plant unrestricted stock; reserves inventory or automatically generates purchase requisition (PR) for zero-stock parts..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Industry AI identified and scoped under Process Code `AD.7` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_MAINTENANCEORDER_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Matches technician spare parts description against equipment BOM; checks plant unrestricted stock; reserves inventory or automatically generates purchase requisition (PR) for zero-stock parts.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic19-spare-parts` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Industry AI.
* **OData Integrity & Security:** Target SAP entities (`A_MaintenanceOrder, A_MaintenanceOrderComponent, A_MaterialStock`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_19_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_19_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---

<a name="topic-20--assessment"></a>
# Lesson 5: Practical Hands-On Assessment
## TOPIC 20 — ASSESSMENT
### Tender Analysis Agent
*Comprehensive Implementation Guide, Technical Exercises & Assessment Criteria • Process Code: AD.7 • Domain: Industry AI*

---

### 1. Assessment Overview
This assessment evaluates your ability to design, build, test, and validate an enterprise-grade agentic automation pipeline bridging **SAP Joule Studio** with **n8n** for **Tender Analysis Agent** (SAP Discovery Center Process Code: `AD.7`).

You will implement an end-to-end workflow on the n8n canvas that receives structured conversational parameters via webhook, queries SAP S/4HANA OData services (`API_PURCHASEREQUISITION_PROCESS_SRV`), executes deterministic business calculations in JavaScript, enforces exception routing, and packages actionable response cards formatted for enterprise users. The assessment is based on the provided Requirement Document and Implementation Plan.

---

### 2. Assessment Objective
Demonstrate your ability to complete a full workflow following course best practices. The solution should include:
* Identifying and scoping the specific business challenge in Industry AI addressed by SAP Agent `AD.7`.
* Defining a secure OpenAPI 3.0 input webhook contract (`POST /webhook/sap-tender-analysis-agent`) with Header Token Authentication.
* Integrating target SAP S/4HANA OData services (`API_PURCHASEREQUISITION_PROCESS_SRV`) or activating the zero-blocker in-n8n mock server.
* Implementing deterministic JavaScript logic to handle data normalization, calculations (Evaluates technical compliance score (%) between tender line items and SAP material master specs; computes total manufacturing cost and simulates bid price margins at 15%, 20%, 25% levels.), and business rules without LLM hallucination.
* Designing Human-in-the-Loop (HITL) exception routing and building structured JSON & Markdown cards for Joule Studio.
* Validating the solution against precision, security, resilience, and business logic criteria across happy path and edge-case test runs.

---

### 3. Prerequisites
* Review the Topic 20 Requirement Document (`requirement_document.md`) before starting the project.
* Review the Topic 20 Implementation Plan (`implementation_plan.md`) for the step-by-step setup and configuration flow.
* Have access to a web browser and a stable internet connection.
* Have completed the Topic 20 Concept Guide (`concept_guide.md`).
* Have a running instance of n8n (Desktop, Docker, or Cloud).
* Have access to an SAP S/4HANA tenant (or utilize the built-in in-n8n mock server).
* Prepare a local folder on your computer named `sap-n8n-topic20-tender-analysis` to organize your deliverables.

---

### 4. Assessment Tasks & Answers

#### Exercise 1 — Webhook Intake & Schema Sanitization
* **Task:** Configure the n8n Webhook trigger node for the Tender Analysis Agent intake contract and implement a defensive JavaScript sanitization node.
* **Answer — Setup Steps:**
  1. Add a **Webhook Node** on the n8n canvas set to HTTP Method `POST`, Path `sap-tender-analysis-agent`, and Response Mode `Using 'Respond to Webhook' Node`.
  2. Configure **Header Auth** security with credential header `X-API-Key` and secret token `sap-secret-token-2026`.
  3. Connect a **Code Node** titled `Sanitize & Validate Input` that extracts the payload, strips illegal characters, normalizes identifiers, validates required fields, and returns a clean item object with an `is_valid: true` flag.

#### Exercise 2 — SAP S/4HANA OData Integration & Mock Provisioning
* **Task:** Configure the HTTP Request node to interact with SAP S/4HANA service `API_PURCHASEREQUISITION_PROCESS_SRV` and establish the zero-blocker mock server fallback.
* **Answer — Setup Steps:**
  1. Add an **HTTP Request Node** titled `Query SAP S/4HANA OData` using method `GET` (or `POST`) targeting `{{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASEREQUISITION_PROCESS_SRV` with proper query options (`$filter`, `$expand=...`, `$format=json`).
  2. Configure authentication credentials (Basic Auth technical user or OAuth2 Client Credentials) and enable the **Never Error** toggle to ensure resilient exception trapping.
  3. For offline/self-paced practice, activate the 60-second in-n8n mock server webhook returning the standardized mock payload from the Implementation Plan, ensuring `SAP_BASE_URL` can switch seamlessly to production.

#### Exercise 3 — Deterministic Business Logic & Exception Evaluation
* **Task:** Implement the core business logic engine in a JavaScript Code Node to execute domain calculations and classify discrepancies.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Business Logic & Evaluation Engine` that processes the returned SAP entities (`A_Product, A_ProductDescription, A_PurchasingInfoRecord`).
  2. Implement deterministic evaluation: Evaluates technical compliance score (%) between tender line items and SAP material master specs; computes total manufacturing cost and simulates bid price margins at 15%, 20%, 25% levels..
  3. Attach an **IF / Switch Node** to segregate clean, automated transactions from exception items that breach enterprise risk limits, routing high-risk records to an escalation branch.

#### Exercise 4 — Response Card Packaging & Joule Studio Delivery
* **Task:** Format the final output into structured JSON and an actionable Markdown card, returning HTTP 200 to SAP Joule Studio.
* **Answer — Setup Steps:**
  1. Add a **Code Node** titled `Format Response Card` that constructs a rich Markdown response card featuring status badges (`✅ PROCESSED`, `⚠️ ATTENTION REQUIRED`), formatted data tables, and recommended action buttons.
  2. Connect a **Respond to Webhook Node** returning HTTP status `200` with response data set to JSON, delivering both the machine-readable payload and the rendered markdown presentation.
  3. Execute an end-to-end test using cURL or Postman to confirm sub-second execution and verified payload receipt.

---

### 5. Practical Assessment Checklist

| Status | Requirement / Task Description |
| :---: | :--- |
| [ ] | Real-world enterprise problem in Industry AI identified and scoped under Process Code `AD.7` |
| [ ] | Webhook trigger configured with HTTP POST and Header Token Authentication (`X-API-Key`) |
| [ ] | Input parameters defensive sanitized against SQL/OData injection and malformed formats |
| [ ] | SAP S/4HANA OData service (`API_PURCHASEREQUISITION_PROCESS_SRV`) connected and validated against live or mock endpoints |
| [ ] | Deterministic business logic (Evaluates technical compliance score (%) between tender line items and SAP material master specs; computes total manufacturing cost and simulates bid price margins at 15%, 20%, 25% levels.) implemented without LLM hallucination |
| [ ] | Human-in-the-Loop (HITL) exception routing triggered for records exceeding risk thresholds |
| [ ] | Structured JSON output and rich Markdown summary card formatted for SAP Joule Studio |
| [ ] | Complete workflow exported as clean `.json` file and verified through 3 distinct test executions |
| [ ] | Final deliverables organized inside folder `sap-n8n-topic20-tender-analysis` |

---

### 6. Assessment Success Criteria
* **Problem Precision & Relevance:** The business problem is grounded in real-world enterprise operations, addressing quantifiable pain points in Industry AI.
* **OData Integrity & Security:** Target SAP entities (`A_Product, A_ProductDescription, A_PurchasingInfoRecord`) are correctly queried with proper query options, sanitized parameters, and secure header authentication.
* **Zero Hallucination Guarantee:** All mathematical calculations, status classifications, and tolerance checks are executed deterministically within JavaScript code nodes.
* **Resilience & Graceful Degradation:** The workflow traps HTTP 404/500 errors, null values, and edge-case inputs without unexpected canvas termination.
* **Conversational UX Excellence:** Output cards are visually polished, clear for business users, and provide actionable next steps.

---

### 7. Required Deliverables

| Deliverable Item | Requirement Status | Description / Additional Comments |
| :--- | :---: | :--- |
| **n8n Workflow JSON Export** | Mandatory | Complete exported workflow (`topic_20_workflow.json`) containing all configured nodes, sticky note annotations, and sanitized credential placeholders. |
| **Test Execution Evidence** | Mandatory | Markdown report or execution log documenting at least 3 test runs: Happy Path, Boundary/Tolerance breach, and Error recovery. |
| **Walkthrough Demonstration Video** | Mandatory | 5–7 minute Loom or YouTube video link demonstrating live trigger execution, node-by-node data flow, and card generation. |
| **Supporting Architectural Notes** | Optional | Any custom JavaScript helper snippets, SAP BTP destination configurations, or mock server mappings considered. |

---

### 8. Submission Guidelines
After completing the assessment, submit the following through the LMS:
* Upload the completed workflow JSON export (`topic_20_workflow.json`) and test execution evidence document.
* In the LMS Submission Description field, paste the **Loom or YouTube video walkthrough link**.
* Include concise comments describing any challenges encountered during OData mapping or formula implementation, how they were resolved, and assumptions made regarding system configuration.

---

### 9. Final Submission Checklist
* [ ] Completed all four assessment exercises.
* [ ] Confirmed webhook paths and JSON schemas conform to the OpenAPI 3.0 specification.
* [ ] Confirmed SAP OData queries or mock server payloads return deterministic responses.
* [ ] Confirmed JavaScript code nodes handle edge cases and null inputs gracefully.
* [ ] Reviewed the solution against all five evaluation criteria.
* [ ] Verified that credentials and sensitive tokens are replaced with environment variable placeholders.

---

### 10. Important Note

> [!IMPORTANT]
> **CRITICAL SUBMISSION REQUIREMENT:**
> Before clicking Submit in the LMS, ensure that you have provided:
> 1. A **Loom or YouTube video link** demonstrating the topic workflow execution end-to-end.
> 2. The **completed workflow JSON export** and test evidence document.
> 3. Additional comments in the Description field describing any challenges faced, how they were resolved, assumptions made, or alternative design patterns considered.
> 
> *Submissions without the required video demonstration or accessible configuration evidence may be considered incomplete and may not be evaluated.*


---
