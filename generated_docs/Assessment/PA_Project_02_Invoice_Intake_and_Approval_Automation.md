# Microsoft Power Automate —  Assessment Project 2
## Invoice Intake and Approval Automation

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Finance and accounts payable teams receive dozens of vendor invoice PDF documents daily via email and shared folders. Manual data extraction and cross-referencing against vendor records causes payment delays, data entry errors, and vulnerability to duplicate invoicing or fraud.

The goal of this project is to build an **Intelligent Invoice Intake and Approval Automation Hub** that automatically detects uploaded invoice PDFs, uses AI extraction to parse financial and line-item details, verifies model confidence and vendor legitimacy, intercepts duplicates, routes for human review when necessary, and updates corporate ledgers without initiating actual unauthorized banking payments.

### 2. System Components & Architecture
* **Ingestion Layer (SharePoint Online):** Dedicated document library `/Invoices/Intake/` where incoming vendor PDF invoices are deposited.
* **Cognitive Extraction Layer (AI Builder Prebuilt Invoice Model):**
  * Uses the AI Builder *Extract information from invoices* action to automatically extract invoice ID, vendor name, invoice date, due date, subtotal, tax amount, total amount, and line items.
* **Validation & Governance Logic (Power Automate Cloud Flow):**
  * **Confidence Verification:** Verifies that extraction confidence on key financial fields meets or exceeds $0.85$. If confidence is low or fields are absent, diverts the invoice to a human correction gate.
  * **Vendor Verification:** Queries SharePoint list `VendorDirectory` (or Dataverse) to confirm the vendor is an authorized active supplier.
  * **Duplicate Prevention:** Queries `InvoiceRegister` by `InvoiceID` + `VendorName` to prevent paying the same invoice twice.
* **Decision & Routing Engine:**
  * **Straight-Through Processing (STP):** Clean invoices $\le \$5,000$ from registered vendors with high confidence are automatically marked `Approved` and indexed into the register.
  * **Human-in-the-Loop Approval:** Invoices exceeding $\$5,000$, invoices with low confidence, or unlisted vendors trigger a **Microsoft Teams Adaptive Card / Power Automate Approval** to the finance manager with direct link to the source PDF. Approvers can inspect, edit extracted values, and approve or reject.
* **Data Persistence & Notification:**
  * Commits final approved records to SharePoint list `InvoiceRegister`.
  * Moves the PDF from `/Invoices/Intake/` to `/Invoices/Archive/` (or `/Invoices/Disputed/`).
  * Dispatches email notification to the vendor with processing outcome and invoice voucher ID.

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Assessment Start Date** | **Wednesday, October 7, 2026** (Today) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Safety Gates required) |
| **Submission Format** | Exported Power Platform solution package (`.zip`) or Flow template, configuration schema, test run history URLs, and step-by-step Runbook |


### 1. What Gets Assessed for this Project
* **Core Evaluation Focus:** Invoice PDF ingestion; AI extraction and confidence threshold verification; vendor validation; duplicate invoice checking; human-in-the-loop correction gate; Teams Adaptive Card approvals; ledger updates without actual payment (FR-001 to FR-008).
* **Mandatory Evidence to Submit:**
  * Exported cloud flow package and AI model binding references.
  * Sample invoice PDF test set (standard valid, low-confidence, duplicate invoice, and math mismatch).
  * Execution evidence for Straight-Through Processing ($\le $5k), Teams approval ($> $5k), and correction gate for low-confidence reads.
  * SharePoint/Dataverse invoice archive records with recorded confidence scores.

### 📦 Mandatory Submission Package Specifications

Every candidate must prepare, bundle, and submit the following three mandatory deliverables prior to their scheduled assessment review with **Deepesh Jain**:

```
========================================================================================
                          CANDIDATE SUBMISSION DELIVERABLES
========================================================================================
  [1] SOLUTION ZIP PACKAGE (.zip)        -->  Complete deployable solution & assets
  [2] SUPPORTING DOCUMENTATION (.pdf/.md) -->  Schemas, test matrix & deployment runbook
  [3] RECORDED PROJECT VIDEO (.mp4/link)  -->  5 to 10 min narrated live execution proof
========================================================================================
```

#### 1. Solution ZIP Package (`.zip`)
* **Exported Solution Package:** Unmanaged Power Platform Solution `.zip` (or packaged flow `.zip`) containing the cloud flow(s), connection references, and environment variables.
* **Desktop / Configuration Files:** For hybrid/desktop projects (such as Project 5), include the Power Automate Desktop script file (`.pad`), sample input folder templates, and baseline Excel workbooks. Zero hardcoded personal paths or credentials.

#### 2. Supporting Documentation
* **Data Schema Specifications:** Full field dictionary for all SharePoint lists (e.g., Request Register, Invoice Register, Lead Tracker) including internal column names, types, and choice values.
* **Synthetic Test Dataset:** All sample input files used during testing (valid requests, invalid negative amounts, boundary dates, duplicate emails, and test PDFs).
* **Test Execution Matrix:** Complete verification sheet covering TC-001 through TC-004 with test descriptions, execution steps, expected outcomes, actual outcomes, and direct links to flow run history runs.
* **Second-Maker Deployment Runbook:** Step-by-step setup and import guide allowing another developer to configure connections, environment variables, and run a smoke test within 15 minutes.

#### 3. Recorded Project Walkthrough Video
* **Duration & Format:** **5 to 10 minutes**, 1080p video recording (MP4 file or unlisted Loom / SharePoint video link) with clear English voiceover narration.
* **Required Video Demonstration Flow:**
  1. **Architecture Overview (1–2 min):** Brief explanation of trigger choice, state transitions, connector actions, and WDL expressions.
  2. **Live Happy-Path Demonstration (2–3 min):** Live execution of the primary success scenario from trigger to final status update and notification dispatch.
  3. **Validation & Exception Handling (2–3 min):** Live demonstration of input validation, duplicate interception, or overdue escalation logic.
  4. **Scope Try/Catch Resilience Proof (1–2 min):** Demonstration of simulated connector or data failure showing that the Catch block captures error details, sends an alert, and prevents silent failure.
* **Submission Rule:** Video must show actual screen recordings of the live Power Platform environment with active browser URL bars visible to verify authenticity.

---

### 2. How the Assessment Is Conducted
1. **Artifact Package Submission:** Learner uploads exported solution, test data sheets, and execution evidence to the designated assessment repository.
2. **Live Functional Demonstration:** 15-minute live demonstration before **Deepesh Jain** executing:
   * Standard happy-path workflow execution.
   * Input validation and boundary exception triggering.
   * Failure recovery and alerting path (Scope Try/Catch).
3. **Test Matrix & Traceability Audit:** Reviewer audits expected vs actual results across all specified functional and non-functional requirements.
4. **Code Inspection & Oral Defense:** Candidate explains WDL expressions, trigger conditions, run-after settings, and concurrency limits, followed by a simulated live troubleshooting diagnosis.
5. **Handover & Second-Maker Verification:** Reviewer verifies that all connection references, environment variables, and setup instructions allow a clean second-maker deployment.
6. **Official Scoring & Feedback Sign-Off:** Reviewer records points per rubric criterion, notes any corrective action items, and signs off on final project status.

### 3. Who Reviews It
* **Primary Reviewer:** **Deepesh Jain** (Course Lead / Lead Evaluator)
  * Responsible for evaluating live demonstration, verifying run history evidence, scoring rubric criteria, and conducting oral technical defense.

### 4. How It Is Scored (Official 100-Point Rubric)

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Core functional requirements (FR-001 to FR-008) and user stories operate without failure; triggers, routing, and data updates are accurate. |
| **Data & Integration Design** | **15** | Data schemas, formulas/expressions, connector selections, and field type mappings are production-grade. |
| **Reliability & Safety** | **20** | Scope Try/Catch/Finally error handling, input validation, duplicate prevention, and zero exposed credentials. |
| **Test Evidence & Traceability** | **15** | Inspectable run-history logs, valid/invalid execution proof, and documented test matrix matching requirements. |
| **Documentation & Handover** | **10** | Runbook, setup guide, environment variable documentation, and clean second-maker importability. |
| **Explanation & Troubleshooting** | **5** | Candidate demonstrates deep technical understanding during oral defense and accurately diagnoses a simulated run failure. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)

| Gate # | Quality Gate Name | Strict Failure Condition |
| :---: | :--- | :--- |
| **Gate 1** | **Bypassed Approvals / Review Gates** | Automatically approving high-risk transactions or committing low-confidence AI extractions ($< 0.85$) directly to production ledgers without human review. |
| **Gate 2** | **Exposed Credentials & Secrets** | Hardcoding plaintext passwords, API client secrets, or private tokens inside action bodies, variables, or expressions. |
| **Gate 3** | **Unhandled Flow Crashes** | Flows failing abruptly without Scope Try/Catch recovery alerts, leaving orphaned transactions in limbo. |
| **Gate 4** | **Fabricated Execution Proof** | Submitting static mockups or fabricated run tables without verifiable live execution run histories in the Power Platform admin portal. |



---

## Project Requirements Specification

# Microsoft Power Automate Project 2: Invoice Intake and Approval Automation



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Invoice Intake and Approval Automation |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Approved for Learner Assessment|
| Assessment Start Date | October 7, 2026 (Today) |
| **Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |


### 2. Objectives & Scope



#### 2.1 Course Objective


Build a sandbox invoice workflow triggered by a PDF uploaded to SharePoint. AI Builder extracts supported fields and confidence values. The flow validates vendor and amount, preserves the source, routes uncertain values for reviewer correction and requests approval only after validation. It never pays an invoice.


#### 2.2 Learning Scope


In Scope:

Test PDF library and approved-vendor list.

AI Builder invoice/document model with field and confidence mapping.

Validation, duplicate checks and a reviewer correction path.

Approval, audit trail and exception handling.

Out of Scope:

Payments, bank details, ERP posting and production tax compliance.

Assuming every model returns identical fields or confidence properties.


### 3. Target Audience Requirements (Pre-requisites)


Sandbox accounts for Outlook, Teams and OneDrive/SharePoint; synthetic test data only.

Check maker permissions, connections, DLP policies and required licenses before building.

Complete AI Builder fundamentals and document processing. Confirm usable AI Builder capacity/credits, model access and required licenses. For a custom model, train and publish it before flow integration.

Assumption: schemas, routing rules and tests below are proposed exercises, not an existing client specification.

Training-plan coverage: AI Builder fundamentals; document processing; data handling; approvals; reliability and governance.


### 4. Business Requirements Document (BRD)


| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| BRD-001 | Structured invoice register | Keep PDF sources and extracted values traceable. | High |
| BRD-002 | Reliable validation | Stop incomplete or duplicate invoices from approval. | High |
| BRD-003 | Human correction and approval | People correct extraction and decide before any next step. | High |
| BRD-004 | Exception visibility | Model failures and changes remain inspectable. | High |


### 5. Product Requirements Document (PRD)


| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| PRD-001 | PDF intake | Finance trainees upload synthetic documents. | High |
| PRD-002 | Extraction and validation | Reviewers see fields, confidence and reasons together. | High |
| PRD-003 | Correction and approval queue | People fix exceptions and record decisions. | High |
| PRD-004 | Audit register | Owners inspect originals, corrections and failures. | High |


### 6. Software Requirements Specification (SRS)



#### 6.1 Functional Requirements


| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| FR-001 | Intake | Start on a new test PDF and retrieve its content; check source item ID for replay. | High |
| FR-002 | Extraction | Call the selected AI Builder model and map supported fields and available confidence values. | High |
| FR-003 | Registration | Save extracted values with a source file link, source item ID and original output. | High |
| FR-004 | Validation | Check required invoice fields, positive total, currency and one match to the test vendor list. | High |
| FR-005 | Duplicate control | Check a normalized vendor-plus-invoice-number key; flag potential duplicates for review. | High |
| FR-006 | Correction | Missing or below-threshold fields enter NeedsReview; preserve original and corrected values, reviewer and correction time. Revalidate before approval. | High |
| FR-007 | Approval | Request approval only for valid records; save decision, comments and timestamp without payment. | High |
| FR-008 | Recovery | Log validation reasons and final status; AI/connector failure sets Error and alerts the test owner, never Approved. | High |


#### 6.2 Non-Functional Requirements


| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| NFR-001 | Reliability | Replays and failures shall not silently create duplicate business records or inconsistent state. | Replay/failure test evidence |
| NFR-002 | Security | Use restricted sandbox access and safe notification payloads; keep credentials out of logs. | Permissions and payload review |
| NFR-003 | Performance | Measure system processing time separately from human waiting; no fixed SLA is assumed. | Flow run history |
| NFR-004 | Maintainability | Use named actions, configurable values and a runbook that another maker can follow. | Peer review and setup test |


### 7. Technical Requirements


TR-001 (Data Schema)

Invoices: SourceItemID (text), SourceFileLink (link), VendorName, InvoiceNumber (text), InvoiceDate (date), Total (number), Currency, InvoiceKey (text), ExtractionJSON/ConfidenceJSON (multiline), ValidationReason, Status (New/NeedsReview/PendingApproval/Approved/Rejected/Duplicate/Error), CorrectedBy, CorrectedAt (date-time). Vendors: VendorCode, VendorName, Active.

TR-002 (Flow Sequence)

File trigger > Retrieve content > Extract > Map fields > Validate/duplicate check > Save record > NeedsReview or PendingApproval. A correction flow revalidates when a reviewer submits corrected data; ensure the status transition issues only one approval.

Figure 2: Project 2 workflow: Invoice Intake and Approval Automation. Blue = trigger, orange = decision, green = outcome, red = error or review path, dashed = failure handling. FR IDs refer to Section 6.1.

TR-003 (Configuration and Integration)

Choose an available prebuilt invoice or trained custom document model. Inspect a real test run before binding field paths. Confidence threshold is configurable and chosen after evaluation; absent confidence is not high confidence.

TR-004 (Test Evidence and Deliverables)

Valid PDF; missing total; unknown vendor; low confidence; correction; rejection; duplicate invoice; AI/connector failure. Compare expected and extracted fields on labeled samples.

Deliverables: flow export or solution where supported; schema and configuration notes; sample data; runbook; test matrix with expected/actual results, screenshots and run-history references. Capstone additionally includes desktop artifacts, sample workbook, manifest and support checklist.


### 8. User Stories


| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| US-001 | As a finance trainee, I want to capture a source invoice. | Given a PDF, when extraction finishes, then its file link and supported fields are stored. | High | FR-001, FR-002, FR-003 |
| US-002 | As a reviewer, I want to correct uncertain extraction. | Given invalid or uncertain values, when corrected, then revalidation occurs before approval. | High | FR-004, FR-006 |
| US-003 | As a approver, I want to decide on validated invoices. | Given a validated record, when approval completes, then the decision is stored without payment. | High | FR-007 |
| US-004 | As a support maker, I want to spot duplicates and failures. | Given a duplicate or failed model call, when processed, then a review/error state and audit evidence exist. | High | FR-005, FR-008 |


### 9. Traceability Matrix


| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| PDF register | BRD-001 | PRD-001 | FR-001, FR-002, FR-003 | US-001 |
| Validation and duplicates | BRD-002 | PRD-002 | FR-004, FR-005 | US-002, US-004 |
| Correction and approval | BRD-003 | PRD-003 | FR-006, FR-007 | US-002, US-003 |
| Audit and recovery | BRD-004 | PRD-004 | FR-008 | US-004 |

IDs are local to this project. Technical requirements implement these functions; the test matrix includes NFR checks. All priorities are proposed for the core learner exercise.


### 10. References


Content basis: Power Automate + AI Builder training plan supplied by Deepesh Jain on October 2, 2026. Format basis: supplied Tayana Academy Level 2 requirement document. No client names, savings metrics or production guarantees are assumed.

Use AI Builder to process invoice formshttps://learn.microsoft.com/en-us/training/modules/use-ai-builder-process-invoice/

Use AI Builder in Power Automatehttps://learn.microsoft.com/en-us/training/modules/ai-builder-power-automate/

Build approval flows with Power Automatehttps://learn.microsoft.com/training/modules/build-approval-flows/

Microsoft Learn references checked October 2, 2026. Environment capabilities, licensing and capacity must be confirmed before implementation. The status remains Draft pending trainer review.

Requirement Document: Microsoft Power Automate Hands-On Course