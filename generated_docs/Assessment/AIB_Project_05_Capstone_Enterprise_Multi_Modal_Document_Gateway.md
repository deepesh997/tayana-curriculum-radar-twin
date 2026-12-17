# Microsoft AI Builder (Level 2) —  Assessment Project 5
## Capstone: Enterprise Multi-Modal Document Intake & Verification Gateway
*Reference Curriculum: Microsoft AI Builder Level 2 —  Topic 5 & Topic 9*

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Enterprise shared services centers receive thousands of mixed business documents every week in a single shared intake stream. These documents include supplier Purchase Orders, commercial Invoices, and vendor Contracts. Building separate, uncoordinated intake flows creates maintenance nightmares, while manual pre-sorting is slow and error-prone.

The goal of this flagship capstone project is to architect an **Enterprise Multi-Modal Document Intake & Verification Gateway** referencing **AI Builder Level 2 Topics 5 & 9**. The system acts as a central cognitive gateway: a Tier 1 Document Classifier identifies document type, routes to specialized Tier 2 models, reconciles line items against Microsoft Dataverse master records, enforces strict confidence score gating ($\ge 0.85$), provides human-in-the-loop exception handling, and logs full operational telemetry to a central Run Ledger.

### 2. System Components & Architecture
* **Central Intake Repository (SharePoint Online):** Unsorted intake library `/EnterpriseIntake/Inbound/` receiving all inbound commercial documents.
* **Two-Tier Cognitive Routing Architecture (AI Builder):**
  * **Tier 1 — Document Classifier:** Classifies incoming file into `PurchaseOrder`, `Invoice`, or `Contract` with confidence threshold $\ge 0.80$.
  * **Tier 2 — Specialized Domain Models:**
    * *Branch 1 (Purchase Order):* Custom Form Processing model (`Contoso PO Extractor`) extracting PO Number, Vendor, Date, and dynamic Line Items table.
    * *Branch 2 (Invoice):* Prebuilt Invoice model extracting financial breakdown and line items.
    * *Branch 3 (Contract):* Entity extraction and key phrase clause validation.
* **2-Way Master Data Reconciliation (Microsoft Dataverse):**
  * Queries Dataverse tables `cr001_POMaster` and `cr001_VendorMaster`.
  * Verifies that extracted PO number exists, vendor is authorized, and line item quantities match purchase authorizations.
* **Human-in-the-Loop Confidence Gate:**
  * Checks overall extraction confidence: if confidence $< 0.85$ or discrepancy detected, pauses straight-through processing and dispatches an interactive **Teams Adaptive Card** to operational leads for manual review and correction.
* **Central Telemetry Ledger & ALM Packaging:**
  * Records every transaction into Dataverse table `cr001_DocumentGatewayLedger` capturing `RunID`, `FileName`, `ClassifiedType`, `ConfidenceScore`, `ReconciliationStatus`, and `DurationSec`.
  * Archives document to `/EnterpriseIntake/Processed/{DocumentType}/`.
  * Solution is packaged into an unmanaged Power Platform Solution (`.zip`) with environment variables and connection references, ready for ALM deployment and second-maker verification.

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
* **Core Cognitive Evaluation Focus:** Enterprise multi-class cognitive document gateway; Tier 1 Document Classifier (PO, Invoice, Contract); Tier 2 specialized domain model invocation; 2-way Dataverse reconciliation (PO line items and active vendor); strict confidence threshold gating (>= 0.85); Human-in-the-Loop review card; centralized Run Ledger logging (FR-AIB-501 to FR-AIB-508).
* **Mandatory Evidence to Submit:**
  * Exported Power Platform solution package (`.zip`) with environment variables and connection references.
  * Complete test pack (clean PO, low-confidence PO, commercial invoice, legal contract, unclassified document).
  * Flow run logs showing multi-tier routing, Dataverse 2-way match, low-confidence Teams review card, and Scope Try/Catch error alerts.
  * Central Dataverse `cr001_DocumentGatewayLedger` records capturing execution durations, confidence scores, and reconciliation statuses.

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

*(Reference: Microsoft AI Builder Level 2 —  Topic 5 & Topic 9)*

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Capstone: Enterprise Multi-Modal Document Intake & Verification Gateway |
| **Course** | Microsoft AI Builder Hands-on for Power Automate —  Level 2 |
| **Target Audience** | Enterprise Solution Architect / Lead Automation Engineer / Principal Consultant |
| **Version** | 2.0 (Assessment Specification) |
| **Status** | Approved for Learner Assessment |
| **Reviewer** | Deepesh Jain |
| **Assessment Start Date** | October 8, 2026 |

### 2. Objectives & Scope

#### 2.1 Course Objective
Architect and deliver the flagship Capstone solution for Microsoft AI Builder Level 2: an enterprise-grade, two-tier cognitive document gateway that intercepts unclassified commercial documents from a central intake repository, classifies each document into its distinct business type (`Purchase Order`, `Commercial Invoice`, `Legal Contract`) using an AI Builder Document Classification Model, routes the payload to specialized extraction sub-models, performs 2-way relational reconciliation against Microsoft Dataverse master records, enforces strict confidence score gating ($\ge 0.85$), routes low-confidence extractions to human reviewers via Teams Adaptive Cards, and logs full operational telemetry to a central Run Ledger.

#### 2.2 Learning Scope
* **In Scope:**
  * Central intake monitoring on SharePoint library `/EnterpriseIntake/Inbound/`.
  * Tier 1 Cognitive Classifier: AI Builder Document Classification model sorting files into PO, Invoice, or Contract.
  * Tier 2 Specialized Extraction:
    * If `Purchase Order`: Custom trained PO model extracting `PONumber`, `Vendor`, `PODate`, and `POLineItems`.
    * If `Commercial Invoice`: Prebuilt Invoice model extracting financial breakdown and line items.
    * If `Legal Contract`: Entity extraction and clause verification.
  * 2-Way Master Data Reconciliation: verifying PO/Invoice items against Dataverse table `cr001_POMaster` and `cr001_VendorMaster`.
  * Confidence Score Thresholding: requiring confidence $\ge 0.85$ across all extracted keys.
  * Human-in-the-Loop (HITL) exception gate: routing low-confidence ($< 0.85$) or unclassified files to Teams review cards.
  * Central Run Ledger in Dataverse `cr001_DocumentGatewayLedger` capturing execution telemetry, confidence scores, and processing latencies.
  * Second-maker packaging: unmanaged solution export `.zip` with environment variables and connection references.
* **Out of Scope:**
  * Live hardware scanner barcode decoding.

### 3. Target Audience Requirements (Pre-requisites)
* Power Platform sandbox with Dataverse and AI Builder capacity credits.
* Published Document Classification model (Tier 1 Router).
* Published Custom Purchase Order Extractor model (Tier 2 PO Model).
* Dataverse tables `cr001_VendorMaster`, `cr001_POMaster`, and `cr001_DocumentGatewayLedger`.
* Complete test pack: clean PO, low-confidence PO, standard invoice, contract, and unclassified document.

### 4. AI Model Architecture & Multi-Tier Hierarchy
* **Tier 1 —  Document Classifier:**
  * Model Type: Document Processing (Document Classification).
  * Classes: `PurchaseOrder`, `Invoice`, `Contract`.
  * Confidence Gate: $\ge 0.80$. If $< 0.80$, route to manual classification queue.
* **Tier 2 —  Domain Extraction Engines:**
  * **Branch 1 (PO):** Custom Form Processing Model (`Contoso PO Extractor`).
  * **Branch 2 (Invoice):** Prebuilt Invoice Model (`Extract information from invoices`).
  * **Branch 3 (Contract):** Unstructured Document Entity Extraction.
* **Confidence Gate:** All critical fields must satisfy $\ge 0.85$.

### 5. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-AIB-501** | Unified Multi-Type Intake Gateway | Enterprise back-offices receive thousands of mixed documents daily; a single cognitive gateway prevents building fragmented, disconnected intake flows. | Critical |
| **BRD-AIB-502** | Automated Master Data Reconciliation | Inbound POs and invoices must reconcile directly against Dataverse ERP records to intercept rogue procurement. | Critical |
| **BRD-AIB-503** | Zero-Hallucination Confidence Gating | Machine learning models must never guess financial figures; low confidence must safely fall back to human verification. | Critical |
| **BRD-AIB-504** | Complete Operational Observability | Every processed file must log processing latency, model version, confidence scores, and routing outcomes to a central ledger. | High |

### 6. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-AIB-501** | Dynamic 2-Tier Cognitive Router | Automatically routes document to the correct specialized machine learning model without manual sorting. | High |
| **PRD-AIB-502** | Dataverse 2-Way Match Engine | Automatically matches extracted line items and quantities against pre-existing purchase order records. | High |
| **PRD-AIB-503** | Interactive Human Correction Gate | Enables business users to correct extracted values via Teams Adaptive Cards and retrain the model. | High |
| **PRD-AIB-504** | ALM Solution Packaging | Packaged into an exportable solution containing connection references and environment variables for seamless multi-environment staging. | High |

### 7. Software Requirements Specification (SRS)

#### 7.1 Functional Requirements
* **FR-AIB-501 (Intake Trigger):** Trigger upon document arrival in SharePoint `/EnterpriseIntake/Inbound/`.
* **FR-AIB-502 (Tier 1 Classification):** Call AI Builder Document Classifier model; obtain predicted document type and confidence score.
* **FR-AIB-503 (Switch Routing):** Evaluate document type:
  * Case `PurchaseOrder`: call Custom PO Extractor model.
  * Case `Invoice`: call Prebuilt Invoice model.
  * Case `Contract`: call Entity Extraction and Key Phrase models.
  * Default: route to `#Intake-Exceptions` channel for manual classification.
* **FR-AIB-504 (Confidence Verification):** Evaluate overall extraction confidence. If `confidence < 0.85`, divert to human correction card in Teams.
* **FR-AIB-505 (2-Way Dataverse Reconciliation):** Query Dataverse `cr001_POMaster` matching `cr001_PONumber`. Verify vendor name and order status is `Active`.
* **FR-AIB-506 (Ledger Recording):** Insert execution log into Dataverse table `cr001_DocumentGatewayLedger` storing: `RunID`, `FileName`, `DocumentType`, `ConfidenceScore`, `ProcessingStatus`, `ReconciliationOutcome`.
* **FR-AIB-507 (File Archival):** Move document to `/EnterpriseIntake/Processed/{DocumentType}/` folder.
* **FR-AIB-508 (Alerting):** Post operational notification in Teams `#Gateway-Operations` summarizing processing outcome and latency.

#### 7.2 Non-Functional Requirements
* **NFR-AIB-501 (Resilience):** Flow must incorporate Scope Try/Catch/Finally blocks; AI timeouts or Dataverse throttling must be caught gracefully.
* **NFR-AIB-502 (Throughput):** End-to-end processing of a 5-page document through both cognitive tiers must execute within 35 seconds.
* **NFR-AIB-503 (ALM Compliance):** Zero hardcoded URLs or GUIDs; all SharePoint site URLs, library IDs, and Teams channel IDs must use Environment Variables.

### 8. Technical Architecture & Data Schema

#### Dataverse Table: `cr001_DocumentGatewayLedger`
* `cr001_GatewayLedgerId` (GUID, Primary Key)
* `cr001_RunId` (Text 100, Required)
* `cr001_FileName` (Text 250, Required)
* `cr001_ClassifiedType` (Choice: Purchase Order, Commercial Invoice, Legal Contract, Unclassified)
* `cr001_ClassifierConfidence` (Decimal)
* `cr001_ExtractionConfidence` (Decimal)
* `cr001_ReconciliationStatus` (Choice: Matched, Discrepancy Found, Unregistered Vendor)
* `cr001_HumanReviewRequired` (Two Options: Yes, No)
* `cr001_ExecutionDurationSec` (Integer)
* `cr001_ProcessingTimestamp` (Date and Time)
* `cr001_ErrorReference` (Multiple Lines of Text)

### 9. User Stories & Acceptance Criteria

| Story ID | User Story | Acceptance Criteria |
| :--- | :--- | :--- |
| **US-AIB-501** | As an enterprise clerk, I want all mixed documents sent to one inbox sorted automatically so that I do not spend hours manually separating POs, invoices, and contracts. | Given an unclassified PDF upload, when processed, the gateway classifies document type with $\ge 0.80$ confidence and routes it to the specialized model. |
| **US-AIB-502** | As a procurement auditor, I want PO line items reconciled against Dataverse so that invoices exceeding ordered quantities are immediately stopped. | Given an extracted PO, when cross-referenced against `cr001_POMaster`, matching line items are committed; discrepancies alert Teams `#Procurement-Ops`. |
| **US-AIB-503** | As an IT administrator, I want low-confidence extractions sent to Teams for human review so that faulty OCR reads do not contaminate core business systems. | Given an extraction where confidence $< 0.85$, when processed, an Adaptive Card is dispatched to Teams allowing the user to review, edit, and approve. |
| **US-AIB-504** | As a solution owner, I want the solution packaged with environment variables so that it can be deployed to production without manual flow editing. | Given the solution package `.zip`, when imported into a clean test environment, second makers can configure environment variables and verify full execution within 15 minutes. |

### 10. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Type Document Classifier | BRD-AIB-501 | PRD-AIB-501 | FR-AIB-502, FR-AIB-503 | US-AIB-501 |
| Dataverse 2-Way Match | BRD-AIB-502 | PRD-AIB-502 | FR-AIB-505 | US-AIB-502 |
| Confidence Score Guardrail | BRD-AIB-503 | PRD-AIB-503 | FR-AIB-504 | US-AIB-503 |
| Central Run Ledger & ALM | BRD-AIB-504 | PRD-AIB-504 | FR-AIB-506, FR-AIB-508 | US-AIB-504 |

---