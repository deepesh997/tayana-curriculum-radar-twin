# Microsoft Power Automate —  Assessment Project 4
## Lead Intake and CRM Tracker

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Sales and marketing teams capture prospective customer leads across marketing forms, webinars, and partner channels. When leads are manually entered into CRM systems, duplicates occur, email addresses contain typos, reps receive delayed notifications, and third-party CRM API sync errors go unnoticed.

The goal of this project is to build a reliable **Enterprise Lead Intake and CRM Tracker** that ingests lead submissions, sanitizes and validates data, checks for existing contact records, registers new leads in a local tracking store, syncs them to an external CRM system via REST API (HTTP connector), alerts sales representatives in Microsoft Teams, and provides complete execution traceability.

### 2. System Components & Architecture
* **Intake Layer (Microsoft Forms or Webhook):** Collects lead submission payload containing First Name, Last Name, Company Name, Work Email, Phone Number, and Lead Source.
* **Data Sanitization & Validation Logic (Power Automate Cloud Flow):**
  * Validates required fields and checks email formatting using regex/WDL expressions.
  * Normalizes text inputs (trims extra spaces, lowercases email address for consistent lookup).
* **Deduplication Engine (SharePoint Online / Dataverse):**
  * Queries list `CRM_Leads` using normalized email.
  * If a matching lead exists: increments the interaction counter, logs the new activity note, updates the status, and skips duplicate CRM record creation.
  * If lead is new: generates a unique `LeadID` (e.g. `LEAD-2026-XXXXX`) and creates the initial record.
* **External CRM Integration (HTTP Connector):**
  * Calls an external CRM REST API endpoint (or simulated mock service) using the HTTP action (`POST /api/v1/leads`).
  * Passes structured JSON payload with proper headers (`Authorization: Bearer [Token]`, `Content-Type: application/json`).
  * Inspects HTTP response status code; handles 200/201 success vs 400/500 errors.
* **Team Collaboration & Telemetry:**
  * Posts an interactive card to Microsoft Teams `#Sales-Leads` alerting the assigned sales rep with lead score and direct links.
  * Logs the external CRM response ID and flow `RunID` for complete end-to-end traceability.
  * Uses Scope Try/Catch to handle CRM downtime, retrying transient failures and logging fatal errors for administrative follow-up.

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
* **Core Evaluation Focus:** Forms/webhook intake; clean data model normalization; email deduplication; internal Teams notifications; sandbox HTTP REST API CRM integration; error alerting and reporting placeholder (FR-001 to FR-008).
* **Mandatory Evidence to Submit:**
  * Exported cloud flow package and CRM list/Dataverse schema.
  * Test lead submissions (valid lead, duplicate email lead, malformed JSON, and CRM HTTP 500 error simulation).
  * Execution logs showing idempotent CRM row creation with unique LeadID and RunID traceability.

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

# Microsoft Power Automate Project 4: Lead Intake and CRM Tracker



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Lead Intake and CRM Tracker |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Approved for Learner Assessment|
| Assessment Start Date | October 7, 2026 (Today) |
| **Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |


### 2. Objectives & Scope



#### 2.1 Course Objective


Build Forms lead intake with either SharePoint or Dataverse. Validate and normalize submissions, check potential duplicates, store owner and status, send internal Teams and Outlook summaries and call an approved sandbox HTTP endpoint. Log a Power BI refresh placeholder without claiming an actual dataset refresh.


#### 2.2 Learning Scope


In Scope:

Document the choice of SharePoint or Dataverse for the core build.

Form validation, lead ownership and duplicate review.

Internal Teams/email notification and sandbox HTTP integration.

Parse JSON, correlation logs and Power BI refresh placeholder.

Out of Scope:

Unsolicited outreach, real contact enrichment or production CRM writes.

Claiming that the reporting placeholder actually refreshes Power BI.


### 3. Target Audience Requirements (Pre-requisites)


Sandbox accounts for Outlook, Teams and OneDrive/SharePoint; synthetic test data only.

Check maker permissions, connections, DLP policies and required licenses before building.

Complete integration patterns and data handling. Confirm connector access/licensing for the datastore and HTTP action. Supply an approved test endpoint, secure authentication and documented request/response contract.

Assumption: schemas, routing rules and tests below are proposed exercises, not an existing client specification.

Training-plan coverage: Integration patterns; data handling; cloud flow basics; multiple data sources; reliability and governance.


### 4. Business Requirements Document (BRD)


| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| BRD-001 | Central lead register | Avoid scattered intake records. | High |
| BRD-002 | Consistent data quality | Required fields and duplicates need review. | High |
| BRD-003 | Owner follow-up visibility | Internal owners see assigned leads. | High |
| BRD-004 | Traceable downstream integration | HTTP outcomes and reporting handoff are explicit. | High |


### 5. Product Requirements Document (PRD)


| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| PRD-001 | CRM record intake | Makers maintain structured owner/source data. | High |
| PRD-002 | Duplicate review | Owners inspect potential matches safely. | High |
| PRD-003 | Internal summaries | Owners receive a record reference. | High |
| PRD-004 | Integration status | Makers see HTTP results and reporting placeholder state. | High |


### 6. Software Requirements Specification (SRS)



#### 6.1 Functional Requirements


| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| FR-001 | Intake | Start on a Forms response and retrieve lead fields. | High |
| FR-002 | Validation | Trim text, normalize email casing and validate required name, email, source and owner fields. | High |
| FR-003 | Duplicate check | Check source response ID and normalized email; matches enter review rather than silently overwrite a record. | High |
| FR-004 | Registration | Store valid unique leads with New status, owner, source and submission time. | High |
| FR-005 | Notifications | Send a Teams alert and Outlook summary to the internal test owner, never to the lead. | High |
| FR-006 | HTTP call | Call only the approved sandbox endpoint using its documented method, authentication and permitted payload. | High |
| FR-007 | Response handling | Parse a successful response with an example-based JSON schema; store correlation/result and route non-success or malformed JSON to an exception path. | High |
| FR-008 | Reporting and recovery | Log RefreshRequestedPlaceholder and integration failures with LeadID and RunID; do not blindly retry non-idempotent HTTP writes. | High |


#### 6.2 Non-Functional Requirements


| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| NFR-001 | Reliability | Replays and failures shall not silently create duplicate business records or inconsistent state. | Replay/failure test evidence |
| NFR-002 | Security | Use restricted sandbox access and safe notification payloads; keep credentials out of logs. | Permissions and payload review |
| NFR-003 | Performance | Measure system processing time separately from human waiting; no fixed SLA is assumed. | Flow run history |
| NFR-004 | Maintainability | Use named actions, configurable values and a runbook that another maker can follow. | Peer review and setup test |


### 7. Technical Requirements


TR-001 (Data Schema)

Leads: SourceResponseID, Name, NormalizedEmail, Company (optional), Source, OwnerEmail (text), Status (New/NeedsReview/Qualified/Closed), SubmittedAt (date-time), IntegrationStatus, ExternalReference. IntegrationAudit: LeadID, RunID, CorrelationID, HTTPStatus, Outcome, Timestamp. Use Dataverse native primary key or SharePoint built-in item ID.

TR-002 (Flow Sequence)

Forms trigger > Retrieve > Normalize/validate > Duplicate check > Save lead > Notify owner > HTTP call > Parse/record outcome > Write reporting placeholder. Use Try/Catch/Finally around integration steps.

Figure 4: Project 4 workflow: Lead Intake and CRM Tracker. Blue = trigger, orange = decision, green = outcome, red = error or review path, dashed = failure handling. FR IDs refer to Section 6.1.

TR-003 (Configuration and Integration)

Choose one datastore implementation and document permissions, relationships, licensing and maintenance trade-offs. Define the HTTP request/response contract before implementing Parse JSON. Keep authentication in approved secure connections. Power BI placeholder is an audit row only.

TR-004 (Test Evidence and Deliverables)

Valid lead; invalid email; duplicate response; existing email; missing owner; successful HTTP call; timeout; non-success response; malformed JSON; internal notifications.

Deliverables: flow export or solution where supported; schema and configuration notes; sample data; runbook; test matrix with expected/actual results, screenshots and run-history references. Capstone additionally includes desktop artifacts, sample workbook, manifest and support checklist.


### 8. User Stories


| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| US-001 | As a intake owner, I want to store clean new leads. | Given valid unique form data, when processed, then a New record with owner and source exists. | High | FR-001, FR-002, FR-004 |
| US-002 | As a CRM reviewer, I want to inspect potential duplicates. | Given a source ID or email match, when checked, then review happens without silent overwrite. | High | FR-003 |
| US-003 | As a assigned owner, I want to receive an internal summary. | Given a saved lead, when notification runs, then test Teams and Outlook summaries are delivered internally. | High | FR-005 |
| US-004 | As a integration maker, I want to trace downstream processing. | Given a sandbox call, when the run ends, then parsed result or error and placeholder are linked to the lead. | High | FR-006, FR-007, FR-008 |


### 9. Traceability Matrix


| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| Lead intake | BRD-001, BRD-002 | PRD-001 | FR-001, FR-002, FR-004 | US-001 |
| Duplicate review | BRD-002 | PRD-002 | FR-003 | US-002 |
| Internal notifications | BRD-003 | PRD-003 | FR-005 | US-003 |
| HTTP and reporting | BRD-004 | PRD-004 | FR-006, FR-007, FR-008 | US-004 |

IDs are local to this project. Technical requirements implement these functions; the test matrix includes NFR checks. All priorities are proposed for the core learner exercise.


### 10. References


Content basis: Power Automate + AI Builder training plan supplied by Deepesh Jain on October 2, 2026. Format basis: supplied Tayana Academy Level 2 requirement document. No client names, savings metrics or production guarantees are assumed.

Power Automate's deep integration across multiple data sourceshttps://learn.microsoft.com/training/modules/multiple-data-sources/

HTTP connectorshttps://learn.microsoft.com/training/modules/http-connectors/

Introduction to expressionshttps://learn.microsoft.com/en-us/training/modules/introduction-expressions/

Microsoft Learn references checked October 2, 2026. Environment capabilities, licensing and capacity must be confirmed before implementation. The status remains Draft pending trainer review.

Requirement Document: Microsoft Power Automate Hands-On Course