# Microsoft Power Automate —  Assessment Project 3
## Smart Email Triage

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Customer support and operations teams receive large volumes of inbound customer emails in shared mailboxes. These emails contain mixed intents: technical software bugs, critical billing disputes, sales inquiries, and account access issues. Manually reading, triaging, and routing these emails leads to slow response times, missed SLAs, and frustrated customers.

The goal of this project is to build an autonomous **Smart Email Triage & Support Incident Automation System** that intercepts incoming emails, cleans HTML formatting, classifies customer intent using a custom AI Builder classification model, checks model confidence, routes requests to the proper departmental Teams channels, maintains a human review queue for uncertain classifications, and tracks false-positive metrics for continuous AI training.

### 2. System Components & Architecture
* **Ingestion Layer (Office 365 Outlook):** Monitors a designated shared support mailbox (or test email inbox) using the *When a new email arrives (V3)* trigger.
* **Text Preprocessing & Sanitization:** Converts raw HTML email bodies into clean plain text using *Html to text*, stripping inline styles and signature noise.
* **AI Classification Layer (AI Builder Custom Category Model):**
  * Invokes the custom-trained *Customer Support Classifier* model to categorize the email into `Billing`, `Technical`, `Sales`, or `Account Management`, outputting the predicted category and confidence probability score.
* **Routing & Confidence Gating Logic (Power Automate Cloud Flow):**
  * **High Confidence ($\ge 0.75$):** Directly dispatches a formatted card to the dedicated Microsoft Teams channel (`#Support-Billing`, `#Support-Tech`, `#Support-Sales`) alerting on-duty agents with customer details, email summary, and urgency.
  * **Low Confidence ($< 0.75$) or Ambiguous:** Diverts the email to a human review queue in `#Support-Triage` where support leads review and manually select the correct category.
* **Auditing & Evaluation Framework:**
  * Logs every email into SharePoint list `EmailTriageAudit` recording: `MessageID`, `Sender`, `Subject`, `PredictedCategory`, `ConfidenceScore`, `FinalCategory`, `Reviewer`, and `Status`.
  * Enables weekly calculation of per-category accuracy and false-positive rates to improve training data.
* **Resilience:** Wrapped in Scope Try/Catch blocks; mail service or AI capacity timeouts generate an alert in `#Ops-Alerts` without dropping customer inquiries.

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
* **Core Evaluation Focus:** Shared mailbox intake; HTML sanitization; custom AI Builder category classification; confidence score gating; dynamic Teams channel routing; human review queue; false-positive measurement; Scope Try/Catch recovery (FR-001 to FR-008).
* **Mandatory Evidence to Submit:**
  * Exported cloud flow package and category model ID references.
  * Separate labelled evaluation set comparing expected vs predicted categories.
  * Documented confusion matrix / false-positive counts per category.
  * Flow run logs for high-confidence auto-routing, low-confidence human review, and invalid HTML handling.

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

# Microsoft Power Automate Project 3: Smart Email Triage



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Smart Email Triage |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Approved for Learner Assessment|
| Assessment Start Date | October 7, 2026 (Today) |
| **Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |


### 2. Objectives & Scope



#### 2.1 Course Objective


Build an Outlook-triggered flow for synthetic Support, Finance, HR and Sales emails. A trained and published custom AI Builder classification model predicts category and confidence. Valid confident results notify the mapped internal Teams destination; uncertain or unmapped results enter manual review. Reviewer labels support false-positive measurement. No external reply is sent.


#### 2.2 Learning Scope


In Scope:

Dedicated test Outlook folder and synthetic labeled email data.

Custom classification model for the four department labels.

Configurable confidence gate, Teams route map and manual review queue.

Reviewer corrections, false-positive evaluation and error logs.

Out of Scope:

Automatic customer replies, production inbox processing and unsupervised retraining.

Assuming the standard prebuilt classifier has these four department labels.


### 3. Target Audience Requirements (Pre-requisites)


Sandbox accounts for Outlook, Teams and OneDrive/SharePoint; synthetic test data only.

Check maker permissions, connections, DLP policies and required licenses before building.

Complete AI Builder fundamentals and classification. Confirm model access, AI capacity/credits and required licenses. Prepare training data and a separate evaluation set; publish the model before routing-flow use.

Assumption: schemas, routing rules and tests below are proposed exercises, not an existing client specification.

Training-plan coverage: Prediction and classification; AI Builder fundamentals; data handling; cloud flow basics; reliability and governance.


### 4. Business Requirements Document (BRD)


| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| BRD-001 | Consistent triage | Every message has a category or review state. | High |
| BRD-002 | Human review of uncertainty | Uncertain output must not silently choose a department. | High |
| BRD-003 | Internal team visibility | Teams receive only the context needed to act. | High |
| BRD-004 | Measured quality and operations | Makers can explain false positives and failures. | High |


### 5. Product Requirements Document (PRD)


| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| PRD-001 | Outlook intake | Every test message receives a tracking record. | High |
| PRD-002 | Category and confidence | Makers inspect predictions and their scores. | High |
| PRD-003 | Routing and review queue | Staff handle confident and uncertain output differently. | High |
| PRD-004 | Evaluation and audit view | Owners inspect corrected labels and run errors. | High |


### 6. Software Requirements Specification (SRS)



#### 6.1 Functional Requirements


| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| FR-001 | Intake | Start on a new message in the test Outlook folder; extract message ID, subject and plain-text body. | High |
| FR-002 | Input checks | Empty text enters NeedsReview; check message ID to prevent duplicate triage records. | High |
| FR-003 | Classification | Call the published custom model and store category, available confidence and model version/reference. | High |
| FR-004 | Confidence gate | Validate a mapped category and compare confidence with the configured threshold; absent score or label enters review. | High |
| FR-005 | Routing | High-confidence mapped results notify the correct test Teams channel with safe metadata and a record reference. | High |
| FR-006 | Manual review | Uncertain results enter a reviewer queue; record a final category and reviewer, then route according to the corrected label. | High |
| FR-007 | Evaluation | Compare predicted labels with expected/reviewer labels and count false positives per category on a separate evaluation set. | High |
| FR-008 | Recovery | Log AI/Teams errors and notify the owner; check routing state before retrying to limit duplicate alerts. | High |


#### 6.2 Non-Functional Requirements


| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| NFR-001 | Reliability | Replays and failures shall not silently create duplicate business records or inconsistent state. | Replay/failure test evidence |
| NFR-002 | Security | Use restricted sandbox access and safe notification payloads; keep credentials out of logs. | Permissions and payload review |
| NFR-003 | Performance | Measure system processing time separately from human waiting; no fixed SLA is assumed. | Flow run history |
| NFR-004 | Maintainability | Use named actions, configurable values and a runbook that another maker can follow. | Peer review and setup test |


### 7. Technical Requirements


TR-001 (Data Schema)

EmailTriage: SourceMessageID (unique text), Subject, PredictedCategory, Confidence (number), FinalCategory, Status (New/NeedsReview/Routed/Error), RoutingState, Reviewer, ReviewedAt (date-time), ModelVersion, RunID. CategoryRoutes: Category, TeamID, ChannelID, ReviewerEmail. Evaluation: MessageID, ExpectedCategory, PredictedCategory, FinalCategory, Confidence, Correct/Incorrect.

TR-002 (Flow Sequence)

Outlook trigger > Convert body to text > Input/replay checks > Classify > Save output > Confidence gate > Teams route or manual queue. Reviewer updates retain both predicted and final labels.

Figure 3: Project 3 workflow: Smart Email Triage. Blue = trigger, orange = decision, green = outcome, red = error or review path, dashed = failure handling. FR IDs refer to Section 6.1.

TR-003 (Configuration and Integration)

Use a trained/published custom category classification model for Support, Finance, HR and Sales. Microsoft documents confidence on a 0-to-1 scale. Select the threshold after evaluating sample data; verify actual model output properties in run history.

TR-004 (Test Evidence and Deliverables)

All four categories; mixed-topic text; empty body; low confidence; unmapped category; manual correction; replay; failed AI/Teams call. Report confusion counts without claiming a production accuracy rate.

Deliverables: flow export or solution where supported; schema and configuration notes; sample data; runbook; test matrix with expected/actual results, screenshots and run-history references. Capstone additionally includes desktop artifacts, sample workbook, manifest and support checklist.


### 8. User Stories


| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| US-001 | As a triage analyst, I want to register and classify test mail. | Given labeled mail, when processed, then prediction and confidence are recorded once. | High | FR-001, FR-002, FR-003 |
| US-002 | As a team owner, I want to receive only mapped confident items. | Given valid output above threshold, when routed, then the correct internal channel receives a safe notification. | High | FR-004, FR-005 |
| US-003 | As a reviewer, I want to correct uncertain categories. | Given uncertain output, when reviewed, then the final label is stored and used for routing. | High | FR-006 |
| US-004 | As a model owner, I want to measure errors and diagnose failures. | Given evaluation labels or failed calls, when inspected, then quality counts and failure evidence exist. | High | FR-007, FR-008 |


### 9. Traceability Matrix


| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| Intake and prediction | BRD-001 | PRD-001, PRD-002 | FR-001, FR-002, FR-003 | US-001 |
| Confident routing | BRD-002, BRD-003 | PRD-003 | FR-004, FR-005 | US-002 |
| Manual correction | BRD-002 | PRD-003 | FR-006 | US-003 |
| Evaluation and recovery | BRD-004 | PRD-004 | FR-007, FR-008 | US-004 |

IDs are local to this project. Technical requirements implement these functions; the test matrix includes NFR checks. All priorities are proposed for the core learner exercise.


### 10. References


Content basis: Power Automate + AI Builder training plan supplied by Deepesh Jain on October 2, 2026. Format basis: supplied Tayana Academy Level 2 requirement document. No client names, savings metrics or production guarantees are assumed.

Use category classification model in Power Automatehttps://learn.microsoft.com/en-us/ai-builder/text-classification-model-in-flow

Use AI Builder in Power Automatehttps://learn.microsoft.com/en-us/training/modules/ai-builder-power-automate/

Best practices for error handlinghttps://learn.microsoft.com/training/modules/error-handling/

Microsoft Learn references checked October 2, 2026. Environment capabilities, licensing and capacity must be confirmed before implementation. The status remains Draft pending trainer review.

Requirement Document: Microsoft Power Automate Hands-On Course