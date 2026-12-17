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
