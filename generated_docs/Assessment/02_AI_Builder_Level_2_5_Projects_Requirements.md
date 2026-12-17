# Microsoft AI Builder (Level 2) —  5 Core Hands-On Assessment Projects
## Enterprise Cognitive Automation Specification

### Executive Overview

This specification sets out the five mandatory, production-grade hands-on assessment projects for **Microsoft AI Builder (Level 2)**, directly referencing and advancing the enterprise curriculum established in the **Microsoft AI Builder Hands-on for Power Automate Level 2** repository. 

These projects test the candidate's capability to design, train, evaluate, deploy, and govern cognitive models integrated into mission-critical Power Automate workflows. Across these five projects, learners must implement:
1. **Document Processing (Form Processing)** for complex multi-page structured invoices and purchase orders with tabular line-item extraction.
2. **Unstructured Document Processing & Entity Extraction** for legal agreements, Master Services Agreements (MSAs), and regulatory compliance audits.
3. **Custom Category Text Classification & Sentiment Analysis** for multi-channel customer support ticket triage and SLA routing.
4. **Text Recognition (OCR) chained with Custom Generative AI Prompts (GPT)** for autonomous resume parsing, candidate skill extraction, and objective qualification scoring.
5. **Enterprise Multi-Class Document Gateway Capstone** combining document type routing, 2-way reconciliation against Microsoft Dataverse, confidence-score gating (threshold $\ge 0.85$), and human-in-the-loop exception handling.

Assessments for these five AI Builder projects commence on **Thursday, October 8, 2026** under the direct review and evaluation of **Deepesh Jain**.

---

### Project Portfolio Overview

| Project ID | Project Title | AI Builder Model Architecture | Core Integration & Governance |
| :--- | :--- | :--- | :--- |
| **AIB-PROJ-01** | Intelligent Accounts Payable & Multi-Line Invoice Extraction Engine | Prebuilt / Custom Invoice Processing Model (Table & Line-Item Extraction) | Mathematical balance verification, Dataverse Vendor Master check, Straight-Through Processing ($\le \$5,000$) vs Teams Approval |
| **AIB-PROJ-02** | AI-Powered Contract Intelligence & Legal Risk Compliance Analyzer | Unstructured Document Model + Prebuilt Entity Extraction + Key Phrase Generation | Mandatory legal clause validation (Indemnity/Confidentiality), liability threshold gating ($> \$50,000$), Dataverse Contract Registry |
| **AIB-PROJ-03** | Cognitive Customer Support & Sentiment Triage System | Custom Multiclass Category Classifier + Sentiment Analysis + Entity Extraction | Chained cognitive pipeline, dynamic SLA priority calculation (Negative $
ightarrow$ Urgent), Dataverse ticket creation, Teams channel alerts |
| **AIB-PROJ-04** | Autonomous HR Resume Screening & Talent Intelligence Shortlisting Engine | Text Recognition (OCR) + Custom Generative AI Prompt (GPT) Template | Candidate credentials parsing, job requirement match scoring ($0-100\%$), objective qualification gating ($\ge 75\%$), Dataverse Shortlist ledger |
| **AIB-PROJ-05** | Capstone: Enterprise Multi-Modal Document Intake & Verification Gateway | Document Classification Model + Custom PO Extractor + Entity Extraction | Two-tier routing architecture, 2-way Dataverse reconciliation, confidence gating ($< 0.85$), human-in-the-loop review, audit logging |

---

## Project 1 —  Intelligent Accounts Payable & Multi-Line Invoice Extraction Engine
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

## Project 2 —  AI-Powered Contract Intelligence & Legal Risk Compliance Analyzer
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

## Project 3 —  Cognitive Customer Support & Sentiment Triage System
*(Reference: Microsoft AI Builder Level 2 —  Topic 3)*

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Cognitive Customer Support & Sentiment Triage System |
| **Course** | Microsoft AI Builder Hands-on for Power Automate —  Level 2 |
| **Target Audience** | Customer Operations Engineer / Power Platform Developer / AI Specialist |
| **Version** | 2.0 (Assessment Specification) |
| **Status** | Approved for Learner Assessment |
| **Reviewer** | Deepesh Jain |
| **Assessment Start Date** | October 8, 2026 |

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an omnichannel cognitive customer support triage orchestrator that intercepts incoming customer emails from an Outlook shared mailbox, sanitizes HTML formatting, executes a chained three-model AI pipeline (Custom Multiclass Category Classifier, Prebuilt Sentiment Analysis, and Entity Extraction), computes a composite dynamic ticket priority (`Urgent`, `High`, `Standard`) based on emotion and intent, registers a relational support ticket in Microsoft Dataverse, and dispatches actionable Teams cards to departmental support channels with strict SLA tracking.

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring Office 365 Outlook shared mailbox `support@contoso.com`.
  * HTML body conversion and text sanitization.
  * Model 1: **Custom Category Classification** (`Billing`, `Technical`, `Sales`, `Account Management`).
  * Model 2: **Prebuilt Sentiment Analysis** (detecting negative sentiment, urgency, emotional frustration).
  * Model 3: **Prebuilt Entity Extraction** (extracting customer account numbers, product names, dates).
  * Dynamic SLA priority matrix:
    * `Sentiment == 'Negative'` $
ightarrow$ `Urgent` (1-hour response SLA).
    * `Category == 'Technical'` AND `Sentiment == 'Neutral'` $
ightarrow$ `High` (4-hour SLA).
    * Otherwise $
ightarrow$ `Standard` (24-hour SLA).
  * Creating relational ticket rows in Dataverse table `cr001_SupportTickets`.
  * Routing formatted Adaptive Cards to `#Support-Billing`, `#Support-Tech`, or `#Support-Sales`.
  * Auto-acknowledgment email to customer with unique Ticket ID.
* **Out of Scope:**
  * Telephony IVR voice transcription.

### 3. Target Audience Requirements (Pre-requisites)
* Power Platform Developer sandbox with Dataverse.
* Custom Category Classification model trained with $\ge 10$ examples per category.
* Shared Outlook mailbox or dedicated testing inbox.
* Microsoft Teams channels: `#Support-Billing`, `#Support-Tech`, `#Support-Sales`, `#Support-Urgent`.
* Test email dataset covering neutral technical questions, billing disputes with high negative sentiment, and sales inquiries.

### 4. AI Model Architecture & Specifications
* **Chained Cognitive Pipeline:**
  1. *Classify text into categories with your custom model* (Categories: `Billing`, `Technical`, `Sales`, `Account`).
  2. *Analyze sentiment of text with the prebuilt model* (Sentiment labels: `Positive`, `Neutral`, `Negative` with confidence probabilities).
  3. *Extract entities from text with the prebuilt model*.
* **Confidence Gate:** Category classification confidence must be $\ge 0.75$. If $< 0.75$, route to `#Support-Triage` for manual category confirmation.

### 5. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-AIB-301** | Zero-Touch Ticket Generation | Eliminate manual inbox triage delays, creating structured tickets within 10 seconds of customer email arrival. | Critical |
| **BRD-AIB-302** | Churn & Frustration Fast-Tracking | Emotionally distressed customers must be flagged immediately as `Urgent` to prevent account cancellations. | Critical |
| **BRD-AIB-303** | Departmental Precision Routing | Technical queries must route directly to Tier 2 engineers, while invoice queries go to billing accountants. | High |
| **BRD-AIB-304** | Traceable SLA Monitoring | Every ticket must record predicted sentiment, category confidence, and target resolution deadlines. | High |

### 6. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-AIB-301** | Tri-Model Cognitive Engine | Synthesizes intent, emotional temperature, and account entities into one unified operational payload. | High |
| **PRD-AIB-302** | Dynamic SLA Calculator | Programmatically sets ticket urgency and deadline using sentiment probability scores. | High |
| **PRD-AIB-303** | Interactive Teams Claim Card | Support reps can claim tickets directly from Teams without toggling back into an external portal. | High |
| **PRD-AIB-304** | Instant Customer Receipt | Reassures customers by emailing an automated tracking receipt with their unique ticket number. | High |

### 7. Software Requirements Specification (SRS)

#### 7.1 Functional Requirements
* **FR-AIB-301 (Trigger):** Trigger on new email arrival in test support mailbox.
* **FR-AIB-302 (Text Sanitization):** Execute *Html to text* action to strip HTML tags, CSS styling, and signature noise.
* **FR-AIB-303 (Category Classification):** Call custom AI Builder category model; extract predicted category and probability.
* **FR-AIB-304 (Sentiment Analysis):** Call prebuilt sentiment model; extract sentiment label and negative score.
* **FR-AIB-305 (Entity Recognition):** Call entity extraction model; extract key account and date entities.
* **FR-AIB-306 (Priority Calculation):** Compute composite priority:
  ```text
  if(equals(outputs('Sentiment')?['body/responsev2/predictionOutput/result/sentiment'], 'negative'), 'Urgent',
    if(and(equals(outputs('Category')?['body/responsev2/predictionOutput/classification/category'], 'Technical'),
           equals(outputs('Sentiment')?['body/responsev2/predictionOutput/result/sentiment'], 'neutral')), 'High', 'Standard'))
  ```
* **FR-AIB-307 (Dataverse Creation):** Insert row into Dataverse table `cr001_SupportTickets` with fields: `Title`, `CustomerEmail`, `Category`, `Sentiment`, `Priority`, `Status`, `SLA_Deadline`.
* **FR-AIB-308 (Teams Card Dispatch & Auto-reply):** Post Adaptive Card to matching Teams channel; send confirmation email to customer with Ticket ID.

#### 7.2 Non-Functional Requirements
* **NFR-AIB-301 (Latency):** Total pipeline processing time from email arrival to Teams card dispatch must be $< 15$ seconds.
* **NFR-AIB-302 (Model Accuracy):** Custom category model must demonstrate $\ge 80\%$ precision and recall on evaluation set.
* **NFR-AIB-303 (Exception Resilience):** In case of AI service degradation, fallback to category `Unclassified` and priority `High` without dropping the ticket.

### 8. Technical Architecture & Data Schema

#### Dataverse Table: `cr001_SupportTickets`
* `cr001_SupportTicketId` (GUID, Primary Key)
* `cr001_TicketNumber` (Auto-Number: `TICK-{SEQNUM:6}`)
* `cr001_CustomerEmail` (Text 150, Required)
* `cr001_Subject` (Text 250, Required)
* `cr001_CleanBody` (Multiple Lines of Text)
* `cr001_PredictedCategory` (Choice: Billing, Technical, Sales, Account Management, Unclassified)
* `cr001_CategoryConfidence` (Decimal)
* `cr001_SentimentLabel` (Choice: Positive, Neutral, Negative)
* `cr001_CalculatedPriority` (Choice: Urgent, High, Standard)
* `cr001_SLADeadline` (Date and Time)
* `cr001_AssignedAgent` (Text 150)
* `cr001_Status` (Choice: New, Claimed, In Progress, Resolved)

---

## Project 4 —  Autonomous HR Resume Screening & Talent Intelligence Shortlisting Engine
*(Reference: Microsoft AI Builder Level 2 —  Topic 4)*

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Autonomous HR Resume Screening & Talent Intelligence Shortlisting Engine |
| **Course** | Microsoft AI Builder Hands-on for Power Automate —  Level 2 |
| **Target Audience** | HR Automation Specialist / Power Platform Developer / AI Solution Architect |
| **Version** | 2.0 (Assessment Specification) |
| **Status** | Approved for Learner Assessment |
| **Reviewer** | Deepesh Jain |
| **Assessment Start Date** | October 8, 2026 |

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an enterprise HR talent pipeline automation solution that ingests candidate resumes/CVs (PDF format) uploaded to SharePoint Online, extracts unstructured credentials using AI Builder Text Recognition (OCR), chains a custom Generative AI Prompt template (GPT) to evaluate candidate skills and experience against target job requirements, generates a normalized suitability match score ($0\%$ to $100\%$), commits candidate profiles to Microsoft Dataverse, and automatically triggers interview invitations for candidates meeting the shortlist threshold ($\ge 75\%$).

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint document library `/HRRecruitment/CandidateResumes/`.
  * AI Builder OCR: *Recognize text in image or document*.
  * Chaining Generative AI: AI Builder *Run a prompt* using custom prompt template *Evaluate Candidate Resume Against Job Specification*.
  * Parsing structured JSON response from prompt: Candidate Name, Years of Relevant Experience, Key Technical Skills, Match Score (0-100), and Recruiter Evaluation Summary.
  * Conditional qualification gating: Match Score $\ge 75\%$ flags candidate as `Shortlisted`; $< 75\%$ flags as `Archived`.
  * Storing profile data in Dataverse table `cr001_CandidateShortlist`.
  * Dispatching personalized interview invitation email via Outlook to shortlisted candidates.
  * Archiving non-matching resumes with feedback notes.
* **Out of Scope:**
  * Video facial analysis or psychometric scoring.

### 3. Target Audience Requirements (Pre-requisites)
* Power Platform Developer environment with Dataverse.
* AI Builder Generative AI prompt template created and published in AI Hub.
* SharePoint document library `/HRRecruitment/CandidateResumes/`.
* Sample resume dataset: strong matches (Power Platform, Dataverse, Flow, SQL), borderline candidates, and unqualified candidates.

### 4. AI Model Architecture & Prompt Template
* **Model 1:** AI Builder Text Recognition (OCR).
* **Model 2:** AI Builder Generative Prompt Template (`Evaluate_Resume_v2`).
* **Prompt Template Specification:**
  ```text
  You are an expert HR Talent Acquisition Specialist evaluating a candidate for the position: Senior Power Platform Automation Engineer.
  
  Job Requirements:
  - Minimum 3 years experience with Power Automate, SharePoint Online, and Microsoft Dataverse.
  - Demonstrated hands-on expertise with AI Builder, Expressions, and API integrations.
  - Experience in enterprise ALM and error handling.
  
  Candidate Resume Content:
  {{ResumeText}}
  
  Evaluate the resume objectively. Return a valid JSON object strictly matching this schema:
  {
    "CandidateName": "string",
    "YearsOfExperience": number,
    "ExtractedSkills": ["string"],
    "MatchScore": number (0 to 100),
    "Justification": "string (max 150 words)",
    "Recommendation": "Shortlist" | "Archive"
  }
  ```

### 5. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-AIB-401** | Rapid Candidate Screening | Corporate job postings receive hundreds of applicant CVs; manual screening creates multi-week hiring bottlenecks. | Critical |
| **BRD-AIB-402** | Objective Merit-Based Evaluation | Candidates must be evaluated strictly against standard technical competencies without unconscious demographic bias. | High |
| **BRD-AIB-403** | Accelerated Talent Acquisition | Qualified candidates ($\ge 75\%$ match) must be advanced to scheduling within hours before competitors secure them. | High |
| **BRD-AIB-404** | Structured Talent Repository | All applicant skills, scores, and recruiter rationales must be indexed in Dataverse for talent pool re-engagement. | High |

### 6. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-AIB-401** | Multi-Page Resume Parsing | Accurately extracts full text across complex multi-column and graphical CV designs. | High |
| **PRD-AIB-402** | Generative Suitability Grading | Delivers a standardized 0-100% suitability score accompanied by a professional justification paragraph. | High |
| **PRD-AIB-403** | Automated Interview Dispatch | Immediately sends interview scheduling links to qualifying candidates. | High |
| **PRD-AIB-404** | Candidate Anonymization Support | Capable of evaluating technical skills independently of personal demographic identifiers. | High |

### 7. Software Requirements Specification (SRS)

#### 7.1 Functional Requirements
* **FR-AIB-401 (Intake Trigger):** Trigger upon resume upload to SharePoint `/HRRecruitment/CandidateResumes/`.
* **FR-AIB-402 (OCR Text Extraction):** Invoke AI Builder *Recognize text in image or document* to extract text buffer.
* **FR-AIB-403 (Generative AI Prompt):** Invoke AI Builder *Run a prompt* passing extracted text to `Evaluate_Resume_v2`.
* **FR-AIB-404 (JSON Parsing):** Execute *Parse JSON* on the AI Builder response matching the defined output schema.
* **FR-AIB-405 (Shortlist Gating):** If `MatchScore >= 75`:
  * Set CandidateStatus to `Shortlisted`.
  * Send interview scheduling email via Office 365 Outlook.
  * Else set CandidateStatus to `Archived`.
* **FR-AIB-406 (Dataverse Record Creation):** Insert row into Dataverse table `cr001_CandidateShortlist`.
* **FR-AIB-407 (Recruiter Alert):** Post summary notification to Teams channel `#Recruitment-Alerts` highlighting top candidate profiles.
* **FR-AIB-408 (File Archival):** Move resume file to `/HRRecruitment/Processed/` with appended Candidate Name.

#### 7.2 Non-Functional Requirements
* **NFR-AIB-401 (Reliability):** Parse JSON action must include schema validation; malformed LLM outputs must trigger automated retry with temperature 0.
* **NFR-AIB-402 (Privacy):** Candidate resume files and extracted PII must comply with GDPR/data privacy policies (Secure Inputs/Outputs enabled).
* **NFR-AIB-403 (Consistency):** Prompt temperature must be set to $0.0$ to ensure deterministic, reproducible match scoring across identical inputs.

### 8. Technical Architecture & Data Schema

#### Dataverse Table: `cr001_CandidateShortlist`
* `cr001_CandidateShortlistId` (GUID, Primary Key)
* `cr001_CandidateName` (Text 150, Required)
* `cr001_CandidateEmail` (Text 150)
* `cr001_YearsOfExperience` (Decimal)
* `cr001_KeySkills` (Multiple Lines of Text)
* `cr001_MatchScore` (Integer, 0 to 100, Required)
* `cr001_RecruiterJustification` (Multiple Lines of Text)
* `cr001_Recommendation` (Choice: Shortlist, Archive, Manual Review)
* `cr001_InterviewStatus` (Choice: Invitation Sent, Interview Scheduled, Declined)
* `cr001_ResumeStorageUrl` (URL)

---

## Project 5 —  Capstone: Enterprise Multi-Modal Document Intake & Verification Gateway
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
