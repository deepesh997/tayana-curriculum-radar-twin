# Microsoft AI Builder (Level 2) —  Assessment Project 3
## Cognitive Customer Support & Sentiment Triage System
*Reference Curriculum: Microsoft AI Builder Level 2 —  Topic 3*

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Customer service departments handle hundreds of emails every hour across technical questions, billing disputes, and sales inquiries. Frustrated or angry customers with urgent issues often wait in line behind simple general questions, leading to customer churn, missed SLA response deadlines, and overwhelmed support agents.

The goal of this project is to build a **Cognitive Customer Support & Sentiment Triage System** referencing **AI Builder Level 2 Topic 3**. The system intercepts emails from an Outlook shared mailbox, sanitizes text, executes a three-model cognitive pipeline (Custom Category Classifier + Sentiment Analysis + Entity Extraction), computes a composite dynamic ticket priority based on emotion and intent, registers a relational ticket in Microsoft Dataverse, and dispatches interactive claim cards to specialized Teams channels.

### 2. System Components & Architecture
* **Ingestion Layer (Office 365 Outlook):** Monitors a customer support inbox using the *When a new email arrives (V3)* trigger.
* **HTML Sanitization:** Converts raw email bodies into clean text via *Html to text*, stripping HTML tags, styling, and signature disclaimers.
* **Tri-Model Cognitive Pipeline (AI Builder):**
  * **Model 1 (Custom Category Classification):** Classifies the message into `Billing`, `Technical`, `Sales`, or `Account Management` with confidence scores.
  * **Model 2 (Prebuilt Sentiment Analysis):** Evaluates emotional tone (`Positive`, `Neutral`, `Negative`) and outputs positive/negative probability scores.
  * **Model 3 (Prebuilt Entity Extraction):** Detects customer account IDs, order numbers, and dates.
* **Dynamic SLA Priority Calculation (Power Automate Cloud Flow):**
  * Uses expressions to calculate ticket priority:
    * If `Sentiment == 'Negative'` $
ightarrow$ **Urgent** (1-hour response SLA to prevent churn).
    * If `Category == 'Technical'` and `Sentiment == 'Neutral'` $
ightarrow$ **High** (4-hour SLA).
    * Otherwise $
ightarrow$ **Standard** (24-hour SLA).
* **Dataverse Registration & Teams Channel Routing:**
  * Inserts the ticket into Dataverse table `cr001_SupportTickets` with an auto-generated ticket ID (`TICK-XXXXXX`), sentiment score, category, and calculated SLA deadline.
  * Evaluates category and routes an Adaptive Card to the matching Teams channel (`#Support-Billing`, `#Support-Tech`, `#Support-Sales`, `#Support-Urgent`) allowing agents to claim the ticket with one click.
  * Sends an automated confirmation email with tracking ticket ID to the customer.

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
* **Core Cognitive Evaluation Focus:** Omnichannel customer support triage; HTML sanitization; chained multi-model cognitive pipeline (Custom Category Classifier + Sentiment Analysis + Entity Extraction); dynamic SLA priority calculation (Negative -> Urgent); Dataverse ticket creation; departmental Teams channel card dispatch (FR-AIB-301 to FR-AIB-308).
* **Mandatory Evidence to Submit:**
  * Exported Power Platform solution package (`.zip`) and Category Classifier model ID.
  * Separate labelled evaluation dataset with measured classification accuracy, precision, and recall.
  * Run logs for Urgent priority escalation (Negative sentiment), Technical inquiry routing, and automated customer receipt emails.
  * Dataverse `cr001_SupportTickets` records with calculated priorities and confidence metrics.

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