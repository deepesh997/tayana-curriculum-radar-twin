# Master Assessment Framework, Scoring Methodology & Execution Schedule
## Microsoft Power Automate & AI Builder (Level 2) —  10 Enterprise Projects

## Executive Summary & Program Charter

This comprehensive governance document defines the standardized evaluation framework, review methodology, scoring criteria, and operational execution calendar for the **10 Enterprise Hands-On Assessment Projects** spanning:
* **Track A:** Microsoft Power Automate (5 Enterprise Projects —  Level 2)
* **Track B:** Microsoft AI Builder (5 Cognitive Automation Projects —  Level 2 Reference)

The entire assessment program is governed under the direct technical leadership and evaluation of **Deepesh Jain**.

```
========================================================================================
                          OFFICIAL ASSESSMENT TIMELINE
========================================================================================
TRACK A: MICROSOFT POWER AUTOMATE (5 PROJECTS)
  - Official Assessment Kickoff:   Wednesday, October 7, 2026 (TODAY)
  - Primary Reviewer:             Deepesh Jain
  - Evaluation Window:            October 7, 2026 – October 9, 2026

TRACK B: MICROSOFT AI BUILDER LEVEL 2 (5 PROJECTS)
  - Official Assessment Kickoff:   Thursday, October 8, 2026
  - Primary Reviewer:             Deepesh Jain
  - Evaluation Window:            October 8, 2026 – October 10, 2026
========================================================================================
```

---

## 1. What Gets Assessed

Every learner must deliver and demonstrate a fully functional, production-ready implementation for each assigned project. Evaluation assesses the working automation, data design, fault tolerance, test evidence, documentation, and the candidate's oral defense.

### 1.1 Track A: Microsoft Power Automate Projects (5 Documents)

| Project ID | Project Title | Assessment Core Capabilities | Mandatory Evidence Artifacts |
| :--- | :--- | :--- | :--- |
| **PA-01** | [Leave & Purchase Approval Hub](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/PA_Project_01_Leave_and_Purchase_Approval_Hub.md) | Forms input validation, manager routing table lookup, duplicate check, Teams/Outlook notification, scheduled overdue escalation, Scope Try/Catch/Finally. | Exported flow package, SharePoint schemas, run logs for valid/invalid requests, overdue run history, error alerting screenshots. |
| **PA-02** | [Invoice Intake & Approval Automation](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/PA_Project_02_Invoice_Intake_and_Approval_Automation.md) | Invoice PDF parsing, confidence thresholding, vendor active lookup, duplicate invoice interception, human correction gate, Teams card approvals. | Exported flow, sample invoice PDFs (clean, low-confidence, duplicate, math error), execution logs for STP and exception approval. |
| **PA-03** | [Smart Email Triage Automation](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/PA_Project_03_Smart_Email_Triage.md) | Shared mailbox ingestion, HTML body sanitization, custom category classification, confidence gating, Teams channel routing, human review queue, false-positive metrics. | Exported flow, model ID reference, separate labelled evaluation dataset with false-positive matrix, run logs for high and low confidence. |
| **PA-04** | [Lead Intake & CRM Tracker](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/PA_Project_04_Lead_Intake_and_CRM_Tracker.md) | Webhook/form intake, schema validation, email deduplication, internal Teams notifications, external HTTP CRM integration, LeadID/RunID traceability. | Exported flow, CRM/SharePoint schema, HTTP request/response logs, duplicate interception tests, malformed JSON recovery proof. |
| **PA-05** | [Capstone: Back-Office Automation Suite](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/PA_Project_05_Capstone_Back_Office_Automation_Suite.md) | Attended Power Automate Desktop (PAD) file processing and Excel reporting + Cloud Flow orchestration with unified RunID ledger, second-maker packaging. | Desktop script (`.pad`), cloud solution (`.zip`), sample workbook, manifest table, locked-file handling logs, second-maker deployment guide. |

### 1.2 Track B: Microsoft AI Builder Level 2 Projects (5 Documents)

| Project ID | Project Title | Cognitive Model Architecture | Mandatory Evidence Artifacts |
| :--- | :--- | :--- | :--- |
| **AIB-01** | [Intelligent Accounts Payable Automation](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/AIB_Project_01_Intelligent_Accounts_Payable_Automation.md) | Invoice Processing model, mathematical balance verification, Dataverse Vendor Master check, STP ($\le \$5k$) vs Teams Card ($> \$5k$). | Exported solution package, sample PDFs, Dataverse `cr001_APLedger` records, Excel line-item table with confidence scores. |
| **AIB-02** | [Contract Intelligence & Risk Compliance](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/AIB_Project_02_Contract_Intelligence_and_Risk_Compliance.md) | Unstructured Document model + Prebuilt Entity Extraction + Key Phrase Generation for mandatory legal clause compliance and liability threshold gating. | Exported solution, sample contract corpus, Dataverse `cr001_ContractRegistry` records, approval logs, secure inputs/outputs evidence. |
| **AIB-03** | [Customer Support Ticket & Sentiment Triage](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/AIB_Project_03_Customer_Support_Ticket_and_Sentiment_Triage.md) | Multiclass Category Classifier + Sentiment Analysis + Entity Extraction; dynamic SLA priority calculation (Negative $
ightarrow$ Urgent). | Exported solution, model ID, evaluation dataset with precision/recall matrix, Dataverse `cr001_SupportTickets` records, Teams cards. |
| **AIB-04** | [HR Resume Screening & Talent Shortlisting](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/AIB_Project_04_HR_Resume_Screening_and_Talent_Shortlisting.md) | Text Recognition OCR + Custom Generative AI Prompt (GPT) template; JSON schema parsing; qualification match score ($\ge 75\%$) shortlisting. | Exported solution, AI Hub prompt template JSON, sample candidate resumes, Dataverse `cr001_CandidateShortlist` rows, email invitations. |
| **AIB-05** | [Capstone: Enterprise Multi-Modal Gateway](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/AIB_Project_05_Capstone_Enterprise_Multi_Modal_Document_Gateway.md) | Document Classifier (Tier 1) + Custom PO Extractor (Tier 2) + 2-way Dataverse reconciliation + confidence gating ($< 0.85$) + Central Run Ledger. | Exported unmanaged solution (`.zip`) with environment variables, test pack, Dataverse `cr001_DocumentGatewayLedger` records, smoke-test logs. |

---

## 📦 Mandatory Candidate Submission Deliverables

Every candidate must bundle and submit the following three core deliverables prior to their scheduled review with **Deepesh Jain**:

```
========================================================================================
                          OFFICIAL SUBMISSION BUNDLE CHECKLIST
========================================================================================
  [1] SOLUTION ZIP PACKAGE (.zip)        -->  Complete deployable solution & assets
  [2] SUPPORTING DOCUMENTATION (.pdf/.md) -->  Schemas, test matrix & deployment runbook
  [3] RECORDED PROJECT VIDEO (.mp4/link)  -->  5 to 10 min narrated live execution proof
========================================================================================
```

### 1. Solution ZIP Package (`.zip`)
* **Deployable Power Platform Solution:** Unmanaged solution `.zip` file containing all Cloud Flows, Dataverse custom entities, model bindings, and connection references.
* **Zero Hardcoded Configuration:** Must utilize Environment Variables for all SharePoint site URLs, library names, Dataverse entity names, and Teams channel IDs.
* **Desktop / Auxiliary Assets:** For desktop projects (PA Project 5), include the Power Automate Desktop script file (`.pad`), input folder templates, and baseline Excel workbooks.

### 2. Supporting Documentation Package
* **Data Schemas & Data Dictionaries:** Detailed field lists, data types, choice options, and relationships for all SharePoint lists, Dataverse tables, or Excel tables.
* **Test Dataset & Input Samples:** The full corpus of test files used (valid requests, boundary dates, invalid negative amounts, duplicate records, clean invoices, low-confidence scans, and edge-case contracts).
* **Test Execution Matrix:** Formal document covering all test cases (TC-001 through TC-004) detailing preconditions, step-by-step test execution, expected results, actual observed results, and direct hyperlinks to live execution runs.
* **Second-Maker Deployment Runbook:** Clear, reproducible guide allowing another engineer to import the solution into an empty sandbox, bind connections, and run a successful smoke test in under 15 minutes.

### 3. Recorded Project Walkthrough Video
* **Duration:** **5 to 10 minutes** high-definition screen recording (MP4 file or unlisted Loom/SharePoint video link).
* **Audio:** Clear, professional voiceover narration explaining the system design and live execution.
* **Required Demonstration Chapters:**
  1. **Solution Architecture & Triggers (1–2 min):** High-level walkthrough of flow design, data sources, and AI models.
  2. **End-to-End Happy Path Execution (2–3 min):** Live execution of the primary success scenario from trigger to database persistence.
  3. **Boundary Validation & Approval Gates (2–3 min):** Testing invalid inputs, duplicate checks, low-confidence AI extractions ($< 0.85$), or high-value thresholds ($> \$5,000$) demonstrating interactive Teams Adaptive Cards and reviewer actions.
  4. **Scope Try/Catch Error Handling Proof (1–2 min):** Inducing a controlled failure to demonstrate that the Catch block traps errors, sends admin alerts, and preserves audit logs.
  5. **Live Verification Proof:** The video must clearly show the browser address bar with the Power Platform environment URL to confirm authenticity.

---

## 2. How the Assessment Is Done

Each assessment is conducted as a structured, 30-minute evaluation session with **Deepesh Jain**, following a rigorous 6-step protocol:

```mermaid
graph TD
    A[Step 1: Submission Package Audit] --> B[Step 2: Live Functional Demonstration]
    B --> C[Step 3: Systematic Test Matrix Verification]
    C --> D[Step 4: Architectural Defense & Live Troubleshooting]
    D --> E[Step 5: Handover & Second-Maker Verification]
    E --> F[Step 6: Official Scoring & Feedback Sign-Off]
```

### Step 1 —  Submission Package Audit (Asynchronous Pre-Check)
* The candidate submits the complete artifact bundle at least 2 hours prior to their scheduled demonstration slot.
* Reviewer audits:
  1. Presence of exported solution (`.zip`) or flow definition files.
  2. Data schema definitions (SharePoint list columns, Dataverse entity metadata, Excel tables).
  3. Sample test files and input datasets.
  4. Execution run history URLs and verifiable timestamped evidence.

### Step 2 —  Live Functional Demonstration (10 Minutes)
* The candidate shares their screen in the Power Platform environment and executes:
  1. **Core Success Path (Happy Path):** Submitting clean, valid input and demonstrating straight-through execution to ledger/notification outputs.
  2. **Boundary & Validation Path:** Submitting invalid, negative, or malformed inputs to demonstrate automated validation guardrails.
  3. **Human-in-the-Loop Exception Path:** Triggering low-confidence extractions ($< 0.85$) or high-value thresholds ($> \$5,000$), displaying the resulting Teams Adaptive Card / Approval request.
  4. **Failure & Recovery Path:** Intentionally inducing a connector failure or simulated API outage to verify Scope Try/Catch execution.

### Step 3 —  Systematic Test Matrix Verification (5 Minutes)
* The reviewer compares the candidate's live results against the project's Test Matrix (TC-001 through TC-004).
* The reviewer confirms:
  * Are status codes, choice columns, and calculated dates exact?
  * Are outputs verified in the target databases (SharePoint / Dataverse / Excel), not merely in flow run histories?

### Step 4 —  Architectural Defense & Live Troubleshooting (5 Minutes)
* The candidate defends their technical choices before **Deepesh Jain**:
  * *Why was this specific connector/trigger selected?*
  * *How are WDL expressions preventing runtime type conversion errors?*
  * *How are confidence score thresholds enforced to eliminate AI hallucination?*
  * *Where are Scope Try/Catch blocks capturing failures and what state is recorded?*
* **Simulated Troubleshooting Challenge:** The reviewer introduces a simulated failure scenario (e.g., "The manager lookup returns two active managers," or "The invoice PDF has unparseable table rows"). The candidate must locate the exact action card in their flow and explain how their logic recovers safely.

### Step 5 —  Handover & Second-Maker Verification (5 Minutes)
* The reviewer verifies the deployability of the candidate's solution:
  * Are Environment Variables used for all SharePoint URLs, Dataverse references, and Teams IDs?
  * Are Connection References cleanly decoupled without personal hardcoded credentials?
  * Can a second engineer follow the provided Runbook to deploy and smoke-test the solution in under 15 minutes?

### Step 6 —  Official Scoring & Feedback Sign-Off (5 Minutes)
* The reviewer tallies criterion points according to the 100-point rubric.
* Feedback is delivered immediately:
  * **Pass ($\ge 70.0$):** Candidate receives official completion sign-off for that project.
  * **Revision Required ($< 70.0$ or Safety Gate Breach):** Candidate receives an itemized corrective punch list and a 48-hour re-evaluation window.

---

## 3. Who Reviews It

```
========================================================================================
                            OFFICIAL REVIEWER PROFILE
========================================================================================
Lead Assessor & Primary Evaluator:  DEEPESH JAIN
Role & Authority:                   Course Lead, Enterprise Solution Architect
Responsibilities:
  - Presides over all live candidate demonstration sessions.
  - Audits solution packages, Dataverse schemas, and AI Builder models.
  - Formulates technical defense questions and simulated troubleshooting scenarios.
  - Scores candidate submissions according to the official 100-point rubric.
  - Issues final pass/revision verdicts and signs off on LMS readiness records.
========================================================================================
```

### Reviewer Expectations & Integrity Standards
1. **Direct Evaluator Interaction:** Candidates must directly demonstrate and defend their own solutions to Deepesh Jain. Proxy presentations or third-party demonstrations are strictly prohibited.
2. **Independence of Roles:** The assessment reviewer is distinct from the functional approvers or test managers configured inside workflow runs. Receiving an automated "Approved" email in a test inbox does not constitute passing the assessment.
3. **Audit Trail Accountability:** Every scored rubric row, point calculation, and feedback note is permanently recorded in the Master Curriculum Tracker.

---

## 4. How It Is Scored (Official 100-Point Rubric)

Each project is evaluated independently on a **100-point scale**. 

### 4.1 Evaluation Dimensions & Weighting

| Dimension # | Evaluation Dimension | Weight (Points) | Description & Focus Areas |
| :---: | :--- | :---: | :--- |
| **D1** | **Functional Delivery** | **35** | Core functional requirements (FR-001 to FR-008) and User Stories operate without flaw. Automated intake, validation, business rule execution, notifications, and ledger updates execute accurately. |
| **D2** | **Data, AI & Integration Architecture** | **15** | Relational data schema design, field type discipline, WDL expression efficiency, connector choices, AI Builder model training/evaluation discipline, and confidence score gating ($\ge 0.85$). |
| **D3** | **Reliability, Error Handling & Safety** | **20** | Scope Try/Catch/Finally architecture, idempotent retry logic, duplicate submission prevention, input sanitation, and strict enforcement of Secure Inputs/Outputs on sensitive actions. |
| **D4** | **Test Evidence & Traceability** | **15** | Verifiable execution history for success, edge-case, and failure paths. Labelled AI evaluation metrics (Precision/Recall). Full traceability from BRD through FR to Test Cases. |
| **D5** | **Documentation & Second-Maker Handover** | **10** | Comprehensive Runbook, schema dictionary, connection reference binding guide, environment variable inventory, and verified second-maker smoke-test instructions. |
| **D6** | **Technical Explanation & Troubleshooting** | **5** | Candidate's depth of architectural understanding during live defense and speed/accuracy in diagnosing simulated system faults. |
| **TOTAL** | **Comprehensive Project Score** | **100** | **Minimum Passing Standard: 70.0 / 100.0 Points** |

### 4.2 Rating Scale per Dimension
Each dimension is scored using a standardized **0 to 4 Rating Scale**:
* **Rating 0 (Absent / Not Demonstrated —  0%):** Capability is completely missing, unconfigured, or results in immediate flow termination.
* **Rating 1 (Major Gaps —  25%):** Basic skeleton exists, but critical requirements fail, data types are malformed, or error handling is absent.
* **Rating 2 (Partial Delivery —  50%):** Core flow runs partially, but material flaws exist in boundary handling, confidence scores, or data consistency.
* **Rating 3 (Meets Industry Standard —  75%):** All requirements, validations, error scopes, and test proofs meet enterprise standards with clean execution.
* **Rating 4 (Exceeds Standard / Production-Grade —  100%):** Flawless implementation with optimized expressions, robust telemetry, comprehensive documentation, and master-level defense.

$$	ext{Dimension Points} = 	ext{Dimension Weight} 	imes \left(rac{	ext{Rating}}{4}
ight)$$

### 4.3 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
Regardless of total points accumulated, a candidate receives an immediate **"Not Yet Passed"** verdict if any of the following critical safety gates are breached:

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)

| Gate # | Quality Gate Name | Strict Failure Condition |
| :---: | :--- | :--- |
| **Gate 1** | **Bypassed Approvals / Review Gates** | Automatically approving high-risk transactions or committing low-confidence AI extractions ($< 0.85$) directly to production ledgers without human review. |
| **Gate 2** | **Exposed Credentials & Secrets** | Hardcoding plaintext passwords, API client secrets, or private tokens inside action bodies, variables, or expressions. |
| **Gate 3** | **Unhandled Flow Crashes** | Flows failing abruptly without Scope Try/Catch recovery alerts, leaving orphaned transactions in limbo. |
| **Gate 4** | **Fabricated Execution Proof** | Submitting static mockups or fabricated run tables without verifiable live execution run histories in the Power Platform admin portal. |



### 4.4 Reassessment & Remediation Policy
* Candidates scoring below 70.0 or failing a Zero-Tolerance Gate are issued an itemized corrective remediation notice by Deepesh Jain.
* A **48-hour revision window** is granted to refactor the solution and submit updated run histories.
* Reassessment targets only the failed criteria and affected execution paths.

---

## 5. Official Assessment Execution Calendar & Slots

Assessments are conducted according to the following official schedule:

```
========================================================================================
                           DAILY ASSESSMENT SCHEDULE
========================================================================================
DAY 1: WEDNESDAY, OCTOBER 7, 2026 (TODAY) —  POWER AUTOMATE KICKOFF
  - 10:00 AM – 10:30 AM:   Track A Orientation & Submission Portal Opening
  - 11:00 AM – 01:00 PM:   PA-PROJ-01 (Leave & Purchase Approval Hub) Live Reviews
  - 02:00 PM – 04:00 PM:   PA-PROJ-02 (Invoice Intake Automation) Live Reviews
  - 04:30 PM – 06:30 PM:   PA-PROJ-03 (Smart Email Triage) Live Reviews

DAY 2: THURSDAY, OCTOBER 8, 2026 —  AI BUILDER KICKOFF & PA WRAP-UP
  - 09:30 AM – 10:00 AM:   Track B Orientation (AI Builder Level 2 Cognitive Standards)
  - 10:00 AM – 12:00 PM:   PA-PROJ-04 & PA-PROJ-05 (Capstone) Live Reviews
  - 01:00 PM – 03:00 PM:   AIB-PROJ-01 (Intelligent AP Extraction) Live Reviews
  - 03:30 PM – 05:30 PM:   AIB-PROJ-02 (Contract Intelligence) Live Reviews
  - 06:00 PM – 07:30 PM:   AIB-PROJ-03 (Customer Support Triage) Live Reviews

DAY 3: FRIDAY, OCTOBER 9, 2026 —  AI BUILDER SHORTLIST & CAPSTONE
  - 10:00 AM – 12:30 PM:   AIB-PROJ-04 (HR Resume Shortlisting) Live Reviews
  - 01:30 PM – 04:30 PM:   AIB-PROJ-05 (Enterprise Multi-Modal Gateway Capstone) Live Reviews
  - 05:00 PM – 06:30 PM:   Master Scoring Consolidation & LMS Upload Verification
========================================================================================
```

---

## 6. Learner Submission Checklist

Before requesting a review slot with Deepesh Jain, ensure your submission contains:
- [ ] Exported solution package (`.zip`) or Flow template files.
- [ ] Documented list of Environment Variables and Connection References.
- [ ] Data schemas for all SharePoint lists, Dataverse tables, or Excel tables.
- [ ] Verifiable run-history URLs demonstrating successful, exception, and failure paths.
- [ ] (For AI Builder) Labelled evaluation dataset and documented accuracy/confidence scores.
- [ ] Step-by-step Second-Maker Runbook with import and setup instructions.

---
