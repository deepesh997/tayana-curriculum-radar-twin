# Microsoft AI Builder (Level 2) —  Assessment Project 2
## AI-Powered Contract Intelligence & Legal Risk Compliance Analyzer
*Reference Curriculum: Microsoft AI Builder Level 2 —  Topic 2*

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Commercial agreements, Master Services Agreements (MSAs), Statements of Work (SOWs), and Non-Disclosure Agreements (NDAs) are often 30 to 50 pages long. Legal teams struggle to manually read every uploaded agreement to identify counterparties, expiration dates, contract values, and ensure mandatory protective clauses (such as indemnification and confidentiality) are included.

The goal of this project is to build an **AI-Powered Contract Intelligence & Legal Risk Compliance Analyzer** referencing **AI Builder Level 2 Topic 2**. The system automatically ingests legal agreements, extracts contractual entities using AI Builder Entity Extraction, validates the presence of mandatory legal clauses using Key Phrase Generation, enforces liability threshold governance ($> \$50,000$), routes high-risk contracts to Legal Counsel for digital sign-off, and populates a central Dataverse Contract Registry.

### 2. System Components & Architecture
* **Ingestion Layer (SharePoint Online):** Document library `/LegalContracts/Intake/` receiving Word and PDF legal contracts.
* **Chained Cognitive Pipeline (AI Builder):**
  * **Model 1 (Entity Extraction):** Scans the contract text using the prebuilt entity extraction model to identify entities including `Organization` (Counterparty), `DateTime` (Effective & Expiry dates), `Money` (Contract value & liability caps), and `Person` (Designated signatories).
  * **Model 2 (Key Phrase Generation):** Generates key phrases across the agreement body to evaluate semantic concepts.
* **Legal Compliance & Risk Analysis (Power Automate Cloud Flow):**
  * **Entity Filtering:** Filters the extracted entity array into strongly typed variables using Power Automate *Filter array* actions.
  * **Clause Verification:** Checks key phrases for mandatory corporate protections (`indemnity`, `indemnification`, `confidentiality`, `intellectual property`, `limitation of liability`). If critical clauses are absent, marks compliance as `Non-Compliant`.
  * **Liability Gating:** Evaluates extracted contract value. If value $> \$50,000$ or compliance is `Non-Compliant`, routes the agreement to corporate Legal Counsel via Power Automate Approvals.
* **Dataverse Registry & Archival:**
  * Inserts complete metadata into Dataverse table `cr001_ContractRegistry` storing contract title, counterparty, signatory, dates, value, compliance flags, and approval comments.
  * Moves approved documents to `/LegalContracts/Executed/` or non-compliant rejected files to `/LegalContracts/NonCompliant/`.
  * Enforces Secure Inputs/Outputs to protect contractual terms and sensitive PII from appearing in execution run histories.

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
* **Core Cognitive Evaluation Focus:** Unstructured contract analysis; entity extraction (Organization, DateTime, Money, Signatory); key phrase generation for mandatory clause compliance (Indemnity, Confidentiality); liability threshold routing (> $50,000) to Legal Counsel; Dataverse Contract Registry persistence (FR-AIB-201 to FR-AIB-208).
* **Mandatory Evidence to Submit:**
  * Exported Power Platform solution package (`.zip`).
  * Sample legal contract corpus (Standard NDA, Consulting MSA under $50k, Vendor SOW over $50k, Non-compliant agreement missing indemnity).
  * Execution logs demonstrating automated clause validation, approval card dispatch, and secure inputs/outputs.
  * Dataverse `cr001_ContractRegistry` rows showing extracted entities and compliance statuses.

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

*(Reference: Microsoft AI Builder Level 2 —  Topic 2)*

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: AI-Powered Contract Intelligence & Legal Risk Compliance Analyzer |
| **Course** | Microsoft AI Builder Hands-on for Power Automate —  Level 2 |
| **Target Audience** | Legal Tech Engineer / Enterprise Automation Consultant / Power Platform Architect |
| **Version** | 2.0 (Assessment Specification) |
| **Status** | Approved for Learner Assessment |
| **Reviewer** | Deepesh Jain |
| **Assessment Start Date** | October 8, 2026 |

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an automated contract lifecycle and compliance analysis system that ingests Master Services Agreements (MSAs), Statements of Work (SOWs), and Non-Disclosure Agreements (NDAs) uploaded to SharePoint Online, extracts structured legal entities (`Counterparty`, `Signatory`, `EffectiveDate`, `TerminationDate`, `ContractValue`, `GoverningLaw`) using AI Builder Entity Extraction, validates mandatory legal clauses using Key Phrase Generation, routes agreements exceeding liability thresholds ($> \$50,000$) to corporate legal counsel via Power Automate Approvals, and archives validated records in Microsoft Dataverse.

#### 2.2 Learning Scope
* **In Scope:**
  * Ingesting Word/PDF legal agreements from `/LegalContracts/Intake/`.
  * AI Builder model chaining: *Extract entities from text with the prebuilt model* + *Generate key phrases*.
  * Array filtering for specific entity categories: `Organization`, `DateTime`, `Money`, `Person`.
  * Compliance check for mandatory clauses (Confidentiality, Indemnification, Intellectual Property, Limitation of Liability).
  * High-liability governance gating: routing agreements $> \$50,000$ to Legal Counsel for formal sign-off.
  * Persistence to Dataverse table `cr001_ContractRegistry` and moving executed documents to `/LegalContracts/Executed/`.
  * Email notifications to procurement and contract owners.
* **Out of Scope:**
  * Cryptographic signature application (e.g., DocuSign / Adobe Acrobat Sign API integration).

### 3. Target Audience Requirements (Pre-requisites)
* Power Platform Developer sandbox with Dataverse.
* AI Builder capacity credits.
* SharePoint document libraries `/LegalContracts/Intake/`, `/LegalContracts/Executed/`, and `/LegalContracts/NonCompliant/`.
* Sample contract corpus (Standard NDA, Consulting MSA under $50k, Vendor SOW over $50k, and Non-compliant agreement missing indemnity).

### 4. AI Model Architecture & Specifications
* **Model Pipeline:** 
  1. AI Builder Entity Extraction (Prebuilt Text Model).
  2. AI Builder Key Phrase Extraction.
* **Entities Filtered:**
  * `Organization` $
ightarrow$ Counterparty legal name.
  * `DateTime` $
ightarrow$ Effective Date & Termination Date.
  * `Money` $
ightarrow$ Total Contract Value & Liability Ceiling.
  * `Person` $
ightarrow$ Designated Signatory.
* **Compliance Clause Keywords:** `indemnification`, `confidentiality`, `intellectual property`, `governing law`, `limitation of liability`.

### 5. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-AIB-201** | Rapid Contract Intake & Discovery | Manual reading of 30+ page legal contracts delays commercial procurement cycles by weeks. | Critical |
| **BRD-AIB-202** | Mandatory Clause Compliance | Executing agreements missing required corporate indemnification or confidentiality clauses creates unacceptable legal exposure. | Critical |
| **BRD-AIB-203** | High-Liability Legal Review | Agreements exceeding $50,000 liability must undergo mandatory review by senior legal counsel. | High |
| **BRD-AIB-204** | Centralized Searchable Registry | Contracts must be indexed into a single Dataverse repository with renewal dates and key terms. | High |

### 6. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-AIB-201** | Automated Entity Parsing | Instantly extracts dates, monetary values, counterparties, and signatories into structured fields. | High |
| **PRD-AIB-202** | Mandatory Protection Gate | Automatically detects absent protective clauses before any agreement can be approved. | High |
| **PRD-AIB-203** | Value-Based Approval Routing | Automatically dispatches approval cards to legal counsel based on extracted dollar values. | High |
| **PRD-AIB-204** | Automated Lifecycle Archiving | Moves approved files to executed archives and flags non-compliant files for legal remediation. | High |

### 7. Software Requirements Specification (SRS)

#### 7.1 Functional Requirements
* **FR-AIB-201 (Trigger):** Trigger upon document upload to SharePoint `/LegalContracts/Intake/`.
* **FR-AIB-202 (Text Extraction):** Extract document body text and execute AI Builder *Extract entities from text with the prebuilt model*.
* **FR-AIB-203 (Key Phrases):** Execute AI Builder *Generate key phrases* on full text.
* **FR-AIB-204 (Entity Filtering):** Execute Power Automate *Filter array* to extract:
  * Counterparty (`Type == 'Organization'`)
  * Effective Date & Expiry (`Type == 'DateTime'`)
  * Contract Value (`Type == 'Money'`)
* **FR-AIB-205 (Clause Verification):** Evaluate key phrases array; verify presence of `indemnity` or `indemnification`, and `confidentiality`. If missing, set compliance status to `Non-Compliant`.
* **FR-AIB-206 (Approval Routing):** If `ContractValue > 50000` OR `ComplianceStatus == 'Non-Compliant'`:
  * Trigger Power Automate *Start and wait for an approval* to Legal Counsel.
  * Else auto-approve for operational execution.
* **FR-AIB-207 (Dataverse Commitment):** Create row in Dataverse table `cr001_ContractRegistry` storing metadata, compliance flags, and approval status.
* **FR-AIB-208 (File Migration):** Move file to `/LegalContracts/Executed/` on approval, or `/LegalContracts/NonCompliant/` on rejection.

#### 7.2 Non-Functional Requirements
* **NFR-AIB-201 (Confidentiality):** Enforce Secure Inputs/Outputs across all flow cards to prevent legal contract text leakage in run histories.
* **NFR-AIB-202 (Accuracy):** Entity extraction confidence must achieve $\ge 0.80$ on standard business contract templates.
* **NFR-AIB-203 (Audit Trail):** Every contract review outcome must record reviewer UPN, approval comments, and timestamp in Dataverse.

### 8. Technical Architecture & Data Schema

#### Dataverse Table: `cr001_ContractRegistry`
* `cr001_ContractRegistryId` (GUID, Primary Key)
* `cr001_ContractTitle` (Text 200, Required)
* `cr001_Counterparty` (Text 200, Required)
* `cr001_SignatoryName` (Text 150)
* `cr001_EffectiveDate` (Date Only)
* `cr001_TerminationDate` (Date Only)
* `cr001_ContractValue` (Currency / Decimal)
* `cr001_ComplianceStatus` (Choice: Compliant, Non-Compliant, Under Legal Review)
* `cr001_MissingClauses` (Text 500)
* `cr001_ApprovalStatus` (Choice: Auto-Approved, Legal-Approved, Rejected)
* `cr001_LegalApprover` (Text 150)
* `cr001_ExecutedFileUrl` (URL)

---