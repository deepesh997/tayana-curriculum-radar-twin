# Microsoft AI Builder (Level 2) —  Assessment Project 1
## Intelligent Accounts Payable & Multi-Line Invoice Extraction Engine
*Reference Curriculum: Microsoft AI Builder Level 2 —  Topic 1*

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Manual accounts payable data entry is one of the highest cost centers in finance. Clerks spend hours typing header amounts and multi-line items from vendor invoice PDFs into accounting ledgers. Typos lead to overpayments, math discrepancies, and paying fraudulent invoices from unverified vendors.

The goal of this project is to build an autonomous **Intelligent Accounts Payable & Multi-Line Invoice Extraction Engine** referencing **AI Builder Level 2 Topic 1**. The system ingests invoice PDFs, extracts multi-page header and table line items using AI Builder, enforces mathematical balance checks, validates vendor legitimacy in Microsoft Dataverse, conditionally branches between Straight-Through Processing ($\le \$5,000$) and Teams Adaptive Card approvals ($> \$5,000$), and updates corporate ledgers in Dataverse and Excel Online.

### 2. System Components & Architecture
* **Ingestion Repository (SharePoint Online):** Dedicated library `/AccountsPayable/Intake/` monitored by the flow for new PDF uploads.
* **Cognitive Extraction Engine (AI Builder Invoice Processing Model):**
  * Ingests the PDF binary and extracts header fields (`InvoiceTotal`, `SubTotal`, `TotalTax`, `VendorName`, `InvoiceDate`, `DueDate`) and line items table (`Description`, `Quantity`, `UnitPrice`, `Amount`).
* **Multi-Point Verification & Guardrails (Power Automate Cloud Flow):**
  * **Mathematical Reconciliation:** Verifies that `SubTotal + TotalTax == InvoiceTotal` within a rounding margin of $\pm 0.02$.
  * **Vendor Master Lookup:** Queries Microsoft Dataverse table `cr001_VendorMaster` to verify the extracted vendor name matches an active registered supplier.
  * **Confidence Score Thresholding:** Enforces a strict confidence score gate ($\ge 0.85$) across key financial fields to prevent machine learning hallucinations from entering the ledger.
* **Branching & Approval Mechanics:**
  * **Straight-Through Processing (STP):** If total $\le \$5,000$, confidence $\ge 0.85$, math check passes, and vendor is active, the flow automatically approves the invoice without human intervention.
  * **Teams Adaptive Card Approval:** If total $> \$5,000$, confidence $< 0.85$, or math fails, posts an interactive card to Teams with invoice breakdown and direct link to the PDF, allowing finance managers to approve or reject with audit comments.
* **Relational Persistence & Synchronization:**
  * Inserts the master record into Dataverse table `cr001_APLedger` with status `Auto-Approved` or `Manager-Approved`.
  * Loops through extracted line items and appends each row to Excel Online table `InvoiceLineItems`.
  * Dispatches branded confirmation emails to the vendor and alerts the finance channel in Teams.

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Assessment Start Date** | **Thursday, October 8, 2026** |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Safety Gates required) |
| **Submission Format** | Exported Power Platform solution package (`.zip`), AI Builder model IDs, evaluation dataset, Dataverse schemas, test run history URLs, and step-by-step Runbook |


### 1. What Gets Assessed for this Project
* **Core Cognitive Evaluation Focus:** Multi-page invoice PDF extraction; mathematical balance verification (SubTotal + Tax == Total); Dataverse Vendor Master cross-referencing; confidence score thresholding (>= 0.85); Straight-Through Processing (<= $5,000) vs Teams Adaptive Card approval (> $5,000); Dataverse APLedger and Excel Online line-item synchronization (FR-AIB-101 to FR-AIB-108).
* **Mandatory Evidence to Submit:**
  * Exported Power Platform solution package (`.zip`).
  * Sample invoice PDF test set (standard valid, low-confidence, duplicate invoice, and math mismatch).
  * Execution evidence for Straight-Through Processing, Teams approval card, and exception routing.
  * Dataverse `cr001_APLedger` records and Excel `InvoiceLineItems` table with recorded confidence scores.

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
* **Exported Solution Package:** Unmanaged Power Platform Solution `.zip` containing cloud flows, Dataverse table customizations, connection references, and published AI Builder model component references.
* **AI Model Artifacts & Prompt Templates:** Documented Model IDs, training schema definitions, and published Generative AI prompt template definitions (JSON/YAML).

#### 2. Supporting Documentation
* **Dataverse Schema & Entity Dictionary:** Complete schema of custom tables (e.g., `cr001_APLedger`, `cr001_ContractRegistry`, `cr001_SupportTickets`, `cr001_CandidateShortlist`, `cr001_DocumentGatewayLedger`) including column types and relationships.
* **AI Training & Evaluation Datasets:** Separate sets of training documents and unseen evaluation documents with ground-truth labels and measured accuracy/confidence metrics.
* **Test Execution Matrix:** Verification sheet detailing TC-001 through TC-004 with test descriptions, preconditions, expected outcomes, actual outcomes, and live flow run URLs.
* **Second-Maker Deployment Runbook:** Step-by-step instructions for importing the solution into a fresh sandbox, rebinding AI models, and verifying end-to-end execution.

#### 3. Recorded Project Walkthrough Video
* **Duration & Format:** **5 to 10 minutes**, 1080p video recording (MP4 file or unlisted Loom / SharePoint video link) with clear English voiceover narration.
* **Required Video Demonstration Flow:**
  1. **Architecture & Model Overview (1–2 min):** Overview of AI model design, tagging schema, confidence threshold configuration (>= 0.85), and trigger mechanisms.
  2. **Live Cognitive Extraction (2–3 min):** Live execution on high-confidence data showing AI extraction, mathematical verification, and Dataverse ledger persistence.
  3. **Confidence Gating & Human Approval (2–3 min):** Live test of low-confidence (< 0.85) or high-risk inputs demonstrating the Teams Adaptive Card approval and human-in-the-loop review flow.
  4. **Error Handling & Privacy Proof (1–2 min):** Demonstration of Scope Try/Catch error alerting and verification that Secure Inputs/Outputs are enabled to protect PII and commercial data.
* **Submission Rule:** Video must show actual screen recordings of the live Power Platform environment with active browser URL bars visible to verify authenticity.

---

### 2. How the Assessment Is Conducted
1. **Artifact Package Submission:** Learner uploads exported solution (`.zip`), AI Builder model configurations, training/evaluation datasets, Dataverse solution components, and run logs.
2. **Live Functional Demonstration:** 15-minute live demonstration before **Deepesh Jain** executing:
   * End-to-end cognitive extraction on clean, high-confidence data.
   * Low-confidence ($< 0.85$) or boundary exception handling triggering the Human-in-the-Loop review card.
   * Multi-point mathematical / business rule validation against Dataverse relational tables.
3. **Model Evaluation & Quality Audit:** Reviewer audits model accuracy metrics (Precision, Recall, F1 score, or Document Processing confidence distributions) on an unseen evaluation dataset.
4. **Code Inspection & Oral Defense:** Candidate explains WDL expressions, AI Builder prompt templates, confidence filtering logic, secure inputs/outputs, and diagnoses a simulated failure.
5. **Handover & Second-Maker Verification:** Reviewer validates that another engineer can import the solution package, re-bind environment variables to target AI models, and achieve working execution within 15 minutes.
6. **Official Scoring & Feedback Sign-Off:** Reviewer records rubric points across all six dimensions, notes any corrective action items, and signs off on final project status.

### 3. Who Reviews It
* **Primary Reviewer:** **Deepesh Jain** (Course Lead / Lead Evaluator)
  * Responsible for evaluating live demonstration, verifying AI model performance and training sets, auditing Dataverse schema integrity, and scoring rubric criteria.

### 4. How It Is Scored (Official 100-Point Rubric)

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Core functional requirements (FR-AIB-001 to FR-AIB-008) and user stories operate without failure; AI models extract metadata accurately; routing and ledger updates are verified. |
| **Data, AI & Integration Architecture** | **15** | AI model design, training/evaluation data separation, Dataverse relational schema design, confidence score thresholds ($\ge 0.85$), and prompt templates are production-grade. |
| **Reliability & Safety** | **20** | Scope Try/Catch/Finally error handling, confidence gating to prevent AI hallucination, secure inputs/outputs enabled on PII/financial data, and duplicate detection. |
| **Test Evidence & Traceability** | **15** | Separate evaluation dataset metrics, inspectable run-history logs for high/low confidence cases, and complete test matrix matching requirements. |
| **Documentation & Handover** | **10** | Runbook, model training cards, environment variable documentation, and clean second-maker importability. |
| **Explanation & Troubleshooting** | **5** | Candidate demonstrates deep technical understanding during oral defense and accurately diagnoses an edge-case extraction failure. |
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

*(Reference: Microsoft AI Builder Level 2 —  Topic 1)*

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Intelligent Accounts Payable & Multi-Line Invoice Extraction Engine |
| **Course** | Microsoft AI Builder Hands-on for Power Automate —  Level 2 |
| **Target Audience** | Business Automation Engineer / Power Platform Developer / Solution Architect |
| **Version** | 2.0 (Assessment Specification) |
| **Status** | Approved for Learner Assessment |
| **Reviewer** | Deepesh Jain |
| **Assessment Start Date** | October 8, 2026 |

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an enterprise-grade Accounts Payable automation solution that monitors a SharePoint invoice intake repository, invokes the AI Builder Invoice Processing model to extract header metadata and multi-row line items, performs automated mathematical reconciliation (`SubTotal + TotalTax == InvoiceTotal`), validates vendor registration in Microsoft Dataverse, conditionally routes for human approval via Microsoft Teams Adaptive Cards if total $> \$5,000$ or confidence $< 0.85$, commits records to Dataverse and Excel Online, and alerts stakeholders.

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint document library `/AccountsPayable/Intake/` for PDF invoice uploads.
  * AI Builder model invocation: *Extract information from invoices*.
  * Mathematical verification: calculating extracted subtotal + tax against invoice total with rounding tolerance ($\pm 0.02$).
  * Dataverse lookup on table `cr001_VendorMaster` to verify vendor active registration and payment terms.
  * Confidence score evaluation: requiring confidence $\ge 0.85$ across critical fields (`InvoiceTotal`, `VendorName`, `InvoiceDate`).
  * Straight-Through Processing (STP) branch for clean invoices $\le \$5,000$.
  * Interactive Microsoft Teams Adaptive Card approval with deep links to invoice PDF for invoices $> \$5,000$ or low confidence.
  * Persistence to Dataverse table `cr001_APLedger` and appending individual line items to Excel Online table `InvoiceLineItems`.
  * Automated email dispatch to vendor on successful processing or dispute.
* **Out of Scope:**
  * Direct bidirectional SAP ERP REST API socket synchronization.
  * Banking disbursement automated ACH/wire clearing.

### 3. Target Audience Requirements (Pre-requisites)
* Power Platform Developer environment with Dataverse database provisioned.
* Allocated AI Builder capacity credits.
* SharePoint Online site with `/AccountsPayable/Intake/` and `/AccountsPayable/Archive/` document libraries.
* Excel Online workbook `AP_Ledger_Template.xlsx` with table `InvoiceLineItems`.
* Office 365 Outlook and Microsoft Teams authorized connections.
* Synthetic test invoice PDF pack (standard valid, mathematical discrepancy, unlisted vendor, high-value, and blurred/low-confidence).

### 4. AI Model Architecture & Specifications
* **Model Type:** Prebuilt or Custom Document Processing —  Invoice Processing.
* **Key Fields Extracted:** `VendorName`, `VendorAddress`, `InvoiceId`, `InvoiceDate`, `DueDate`, `SubTotal`, `TotalTax`, `InvoiceTotal`, `BillingAddress`.
* **Tabular Line Items:** `Description`, `Quantity`, `UnitPrice`, `Amount`.
* **Confidence Gate:** Strict threshold of $0.85$. Any extraction where `confidence < 0.85` on core financial fields must force human exception review.

### 5. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-AIB-101** | Straight-Through Processing (STP) | Routine low-risk invoices ($\le \$5,000$) must process autonomously without manual human data entry, reducing processing latency from days to seconds. | Critical |
| **BRD-AIB-102** | High-Value Financial Governance | Invoices exceeding $5,000 require explicit digital approval from finance management before ledger commitment. | Critical |
| **BRD-AIB-103** | Supplier Verification & Fraud Prevention | Invoices from unregistered, suspended, or unverified suppliers must be intercepted to prevent corporate fraud. | High |
| **BRD-AIB-104** | Line-Item Auditability | Line-item quantities, descriptions, and unit prices must be extracted and indexed for granular cost accounting and audit compliance. | High |

### 6. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-AIB-101** | Mathematical Balance Check | Flags mathematical tampering or extraction errors before committing financial records. | High |
| **PRD-AIB-102** | Interactive Teams Approval Card | Finance approvers can inspect invoice totals, vendor details, and approve/reject directly from Teams desktop or mobile. | High |
| **PRD-AIB-103** | Relational Ledger Persistence | Simultaneously updates Dataverse relational tables, SharePoint audit archives, and Excel accounting sheets. | High |
| **PRD-AIB-104** | Low-Confidence Fallback Gate | Diverts low-confidence or blurred scans into a manual verification queue without flow execution crashes. | High |

### 7. Software Requirements Specification (SRS)

#### 7.1 Functional Requirements
* **FR-AIB-101 (Intake Trigger):** Trigger flow upon new invoice file creation in SharePoint `/AccountsPayable/Intake/`.
* **FR-AIB-102 (Extraction):** Retrieve file content and execute AI Builder *Extract information from invoices*.
* **FR-AIB-103 (Dataverse Verification):** Query Dataverse table `cr001_VendorMaster` matching `cr001_VendorName` equal to extracted vendor name; flag if zero or multiple active records found.
* **FR-AIB-104 (Mathematical Verification):** Compute `abs(SubTotal + TotalTax - InvoiceTotal)` using Power Automate expressions; verify difference $\le 0.02$.
* **FR-AIB-105 (Routing Decision):** If `InvoiceTotal <= 5000` AND `Confidence >= 0.85` AND `MathCheck == true` AND `VendorActive == true`:
  * Advance to Straight-Through Processing.
  * Else route to Teams Adaptive Card approval with detailed reason tags (`HighValue`, `LowConfidence`, `MathMismatch`, `UnknownVendor`).
* **FR-AIB-106 (Ledger Commitment):** Create record in Dataverse `cr001_APLedger` with status `Auto-Approved` or `Manager-Approved`.
* **FR-AIB-107 (Line-Item Iteration):** Loop through extracted lines array and append each row to Excel Online table `InvoiceLineItems`.
* **FR-AIB-108 (Dispute & Archival):** Move processed file to `/AccountsPayable/Archive/` (or `/AccountsPayable/Disputed/`) and notify requester/vendor via Outlook email.

#### 7.2 Non-Functional Requirements
* **NFR-AIB-101 (Performance):** Straight-through processing execution time must not exceed 25 seconds from upload to ledger commit.
* **NFR-AIB-102 (Security):** Secure Inputs and Secure Outputs must be enabled on AI Builder and Dataverse actions to safeguard commercial terms.
* **NFR-AIB-103 (Resilience):** Flow must incorporate Scope Try/Catch blocks; unhandled AI failures must generate an administrative alert in Teams `#AP-Ops`.
* **NFR-AIB-104 (Idempotency):** Duplicate invoice submissions (matching `InvoiceId` + `VendorName`) must be detected and rejected without creating duplicate ledger records.

### 8. Technical Architecture & Data Schema

#### Dataverse Table: `cr001_APLedger`
* `cr001_APLedgerId` (GUID, Primary Key)
* `cr001_InvoiceNumber` (Text 100, Required)
* `cr001_VendorName` (Text 200, Required)
* `cr001_InvoiceDate` (Date Only)
* `cr001_DueDate` (Date Only)
* `cr001_SubTotal` (Currency / Decimal)
* `cr001_TaxAmount` (Currency / Decimal)
* `cr001_TotalAmount` (Currency / Decimal, Required)
* `cr001_ConfidenceScore` (Decimal, 0.00 to 1.00)
* `cr001_ProcessingStatus` (Choice: Auto-Approved, Pending Approval, Rejected, Disputed)
* `cr001_ApprovalComments` (Multiple Lines of Text)
* `cr001_SourceDocumentUrl` (URL)

#### Key Power Automate Expressions
```text
// Mathematical check expression
and(
  greaterOrEquals(sub(add(outputs('AI_Extract')?['body/responsev2/predictionOutput/labels/subTotal/value'], outputs('AI_Extract')?['body/responsev2/predictionOutput/labels/totalTax/value']), outputs('AI_Extract')?['body/responsev2/predictionOutput/labels/total/value']), -0.02),
  lessOrEquals(sub(add(outputs('AI_Extract')?['body/responsev2/predictionOutput/labels/subTotal/value'], outputs('AI_Extract')?['body/responsev2/predictionOutput/labels/totalTax/value']), outputs('AI_Extract')?['body/responsev2/predictionOutput/labels/total/value']), 0.02)
)

// Confidence gate check
greaterOrEquals(outputs('AI_Extract')?['body/responsev2/predictionOutput/labels/total/confidence'], 0.85)
```

### 9. User Stories & Acceptance Criteria

| Story ID | User Story | Acceptance Criteria |
| :--- | :--- | :--- |
| **US-AIB-101** | As an AP clerk, I want clean vendor invoices under $5,000 processed instantly so that suppliers are paid on time without manual entry. | Given a valid PDF invoice $\le \$5,000$ from a registered vendor, when uploaded to SharePoint, then Dataverse is updated with `Auto-Approved` and vendor receives confirmation within 30 seconds. |
| **US-AIB-102** | As a finance manager, I want high-value invoices routed to Teams so that I can inspect details and approve spend with one click. | Given an invoice $> \$5,000$, when processed, an Adaptive Card appears in Teams displaying vendor, total, and breakdown, updating Dataverse to `Manager-Approved` upon submission. |
| **US-AIB-103** | As an auditor, I want mathematical discrepancies intercepted so that erroneous invoices cannot enter the corporate general ledger. | Given an invoice where subtotal + tax does not equal total, when processed, the flow flags `MathMismatch`, halts auto-approval, and alerts the AP exception channel. |
| **US-AIB-104** | As an AP lead, I want line items captured in Excel so that cost centers have line-by-line itemization for reconciliation. | Given an invoice with multiple line items, when processed, all lines are appended to Excel Online table `InvoiceLineItems` matching header `InvoiceNumber`. |

### 10. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| Straight-Through Processing | BRD-AIB-101 | PRD-AIB-101 | FR-AIB-105, FR-AIB-106 | US-AIB-101 |
| High-Value Teams Approval | BRD-AIB-102 | PRD-AIB-102 | FR-AIB-105 | US-AIB-102 |
| Supplier Verification | BRD-AIB-103 | PRD-AIB-104 | FR-AIB-103 | US-AIB-101, US-AIB-103 |
| Line-Item Extraction | BRD-AIB-104 | PRD-AIB-103 | FR-AIB-107 | US-AIB-104 |

---