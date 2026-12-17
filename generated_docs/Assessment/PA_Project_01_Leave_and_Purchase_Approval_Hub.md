# Microsoft Power Automate —  Assessment Project 1
## Leave and Purchase Approval Hub

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
In corporate operations, employees submit leave requests and equipment purchase requests through fragmented channels like email, chat, or paper forms. These submissions frequently get lost, lack manager accountability, fail to validate basic criteria (such as negative purchase amounts or inverted leave dates), and languish without approval. 

The goal of this project is to build an automated, auditable, and resilient **Leave and Purchase Approval Hub** using Microsoft 365 services that acts as a single intake gateway, validates inputs immediately, maps to the correct manager, manages approval lifecycles, escalates overdue requests, and guarantees zero data loss through error recovery.

### 2. System Components & Architecture
* **Intake Layer (Microsoft Forms):** A single standardized intake form where users select their request type (`Leave` or `Purchase`), submit requester details, dates, or purchase dollar amounts.
* **Data Storage & Directory (SharePoint Online):**
  * `RequestRegister`: Central list acting as the operational database for all requests, storing submission timestamp, request details, manager assignment, decision status (`Pending`, `Approved`, `Rejected`, `NeedsReview`), and approval comments.
  * `ManagerRouting`: Lookup list mapping departments or employees to their designated manager's corporate email.
  * `AuditLog`: Audit list recording every lifecycle state transition and error trace.
* **Core Cloud Flow (Automated Trigger):**
  * Triggers automatically when a new response is submitted in Microsoft Forms.
  * Retrieves response details and validates business rules: leave start date must precede end date; purchase amount must be strictly greater than 0.
  * Queries `ManagerRouting` to resolve the test manager. If missing or ambiguous, marks status as `NeedsReview` and notifies the admin.
  * Checks for duplicate submissions using the unique Form Response ID before inserting a `Pending` record into `RequestRegister`.
  * Dispatches a standard **Power Automate Approval** to the resolved manager.
  * Upon manager decision, updates `RequestRegister`, sends a confirmation email to the requester via Office 365 Outlook, and posts a rich status card to the team's Microsoft Teams channel.
* **Scheduled Escalation Flow (Recurrence Trigger):**
  * A second independent cloud flow runs once every 24 hours.
  * Queries `RequestRegister` for requests that have remained `Pending` for longer than 48 hours.
  * Flags them as overdue and dispatches an escalation notification to the escalation manager in Teams — without auto-approving or mutating the decision gate.
* **Error Handling & Resilience (Scope Try / Catch / Finally):**
  * The entire flow logic is wrapped in a `Try` scope.
  * If any step fails (e.g. SharePoint throttling, unresolvable email), the `Catch` scope executes (run-after: has failed / timed out), logs the error stack to `AuditLog`, and sends an urgent failure alert to the flow owner.
  * The `Finally` scope executes unconditionally to guarantee execution telemetry is recorded.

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
* **Core Evaluation Focus:** Intake and validation; manager routing table lookup; duplicate submission prevention; approval decisions, Teams/Outlook notifications, scheduled overdue escalation flow; Scope Try/Catch/Finally audit recovery (FR-001 to FR-008).
* **Mandatory Evidence to Submit:**
  * Exported cloud flow package (`.zip`).
  * SharePoint request register and routing list schemas.
  * Execution evidence for valid leave, valid purchase, invalid negative amount, missing manager, approved request, rejected request, and overdue escalation run.
  * Flow run history links and screenshots showing Scope Try/Catch error alerting.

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

# Microsoft Power Automate Project 1: Leave and Purchase Approval Hub



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Leave and Purchase Approval Hub |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Approved for Learner Assessment|
| Assessment Start Date | October 7, 2026 (Today) |
| **Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |


### 2. Objectives & Scope



#### 2.1 Course Objective


Build a Forms-to-SharePoint request hub that validates leave or purchase submissions, resolves a test manager, requests approval, updates status and sends internal Outlook/Teams notifications. A scheduled flow flags overdue requests without approving them.


#### 2.2 Learning Scope


In Scope:

Forms inputs and request-type validation using conditions, Switch and expressions.

SharePoint request register, manager routing list and audit trail.

Manager approval, Teams status notification and scheduled escalation.

Try/Catch/Finally, duplicate checks and failure evidence.

Out of Scope:

Payroll, leave-balance deduction, actual purchasing or spending.

Production HR policy enforcement and automatic approval of overdue requests.


### 3. Target Audience Requirements (Pre-requisites)


Sandbox accounts for Outlook, Teams and OneDrive/SharePoint; synthetic test data only.

Check maker permissions, connections, DLP policies and required licenses before building.

Complete cloud flow basics, data handling and approvals. Configure test manager and escalation accounts.

Assumption: schemas, routing rules and tests below are proposed exercises, not an existing client specification.

Training-plan coverage: Foundation and setup; cloud flow basics; data handling; approvals and collaboration; reliability and governance.


### 4. Business Requirements Document (BRD)


| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| BRD-001 | Central request register | Keep submissions and decisions traceable. | High |
| BRD-002 | Correct reviewer routing | Send requests to their mapped manager. | High |
| BRD-003 | Human decision control | A person must decide; overdue requests stay pending. | High |
| BRD-004 | Operational visibility | Show outcomes, escalation and failures. | High |


### 5. Product Requirements Document (PRD)


| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| PRD-001 | Forms intake | Staff submit structured details. | High |
| PRD-002 | Manager approval | Reviewers see context and decide. | High |
| PRD-003 | Status and escalation view | Owners see pending and completed work. | High |
| PRD-004 | Audit register | Makers can inspect and recover failures. | High |


### 6. Software Requirements Specification (SRS)



#### 6.1 Functional Requirements


| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| FR-001 | Intake | Start on a Forms response and retrieve its details. | High |
| FR-002 | Validation | Validate required fields, leave date order and positive purchase amount; log invalid input for correction. | High |
| FR-003 | Routing | Resolve one manager from the routing list; missing or multiple matches enter NeedsReview. | High |
| FR-004 | Registration | Check the source response ID before creating one Pending request record. | High |
| FR-005 | Approval | Issue approval to the resolved test manager and store approval reference, decision, reviewer, comments and decision time. | High |
| FR-006 | Notification | Update status and notify the requester through test Outlook and an internal Teams message. | High |
| FR-007 | Escalation | A scheduled flow shall flag overdue Pending requests and notify the escalation contact without approving them. | High |
| FR-008 | Recovery | Append audit events; Catch shall log failed actions and alert the owner, and Finally shall store run outcome. | High |


#### 6.2 Non-Functional Requirements


| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| NFR-001 | Reliability | Replays and failures shall not silently create duplicate business records or inconsistent state. | Replay/failure test evidence |
| NFR-002 | Security | Use restricted sandbox access and safe notification payloads; keep credentials out of logs. | Permissions and payload review |
| NFR-003 | Performance | Measure system processing time separately from human waiting; no fixed SLA is assumed. | Flow run history |
| NFR-004 | Maintainability | Use named actions, configurable values and a runbook that another maker can follow. | Peer review and setup test |


### 7. Technical Requirements


TR-001 (Data Schema)

Requests: SourceResponseID (unique text), RequestType (Leave/Purchase), RequesterEmail (text), StartDate/EndDate (date), Amount (number), Details (multiline), ManagerEmail, ApprovalReference, Status (Pending/Approved/Rejected/NeedsReview), SubmittedAt/DecisionAt (date-time). ManagerRouting: RequesterEmail, ManagerEmail, EscalationEmail. Audit: RequestID, RunID, Event, Outcome, Timestamp.

TR-002 (Flow Sequence)

Forms trigger > Get response > Validate > Switch type > Resolve manager > Check source ID > Create request > Start and wait for approval > Store decision > Notify. The scheduled companion checks Pending records against a configurable escalation window.

Figure 1: Project 1 workflow: Leave and Purchase Approval Hub. Blue = trigger, orange = decision, green = outcome, red = error or review path, dashed = failure handling. FR IDs refer to Section 6.1.

TR-003 (Configuration and Integration)

Configure list names, test Teams destination and escalation window. Example Compose expression after initializing RequestID: concat('Request ', variables('RequestID')). Do not hard-code real employee addresses.

TR-004 (Test Evidence and Deliverables)

Valid leave and purchase; invalid dates; unknown manager; rejection; duplicate response; overdue approval; connector failure.

Deliverables: flow export or solution where supported; schema and configuration notes; sample data; runbook; test matrix with expected/actual results, screenshots and run-history references. Capstone additionally includes desktop artifacts, sample workbook, manifest and support checklist.


### 8. User Stories


| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| US-001 | As a requester, I want to submit a structured request. | Given valid input, when submitted, then one Pending record and its approval exist. | High | FR-001, FR-002, FR-004, FR-005 |
| US-002 | As a reviewer, I want to receive the right request and decide. | Given a single manager match, when approval completes, then the decision and status notification are stored. | High | FR-003, FR-005, FR-006 |
| US-003 | As a owner, I want to see overdue requests and failures. | Given an overdue or failed run, when checked, then escalation or error evidence is recorded without auto-approval. | High | FR-007, FR-008 |


### 9. Traceability Matrix


| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| Intake and register | BRD-001 | PRD-001 | FR-001, FR-002, FR-004 | US-001 |
| Manager decision | BRD-002, BRD-003 | PRD-002 | FR-003, FR-005 | US-001, US-002 |
| Status and escalation | BRD-003, BRD-004 | PRD-003 | FR-006, FR-007 | US-002, US-003 |
| Audit and recovery | BRD-004 | PRD-004 | FR-008 | US-003 |

IDs are local to this project. Technical requirements implement these functions; the test matrix includes NFR checks. All priorities are proposed for the core learner exercise.


### 10. References


Content basis: Power Automate + AI Builder training plan supplied by Deepesh Jain on October 2, 2026. Format basis: supplied Tayana Academy Level 2 requirement document. No client names, savings metrics or production guarantees are assumed.

Build approval flows with Power Automatehttps://learn.microsoft.com/training/modules/build-approval-flows/

Introduction to expressionshttps://learn.microsoft.com/en-us/training/modules/introduction-expressions/

Best practices for error handlinghttps://learn.microsoft.com/training/modules/error-handling/

Microsoft Learn references checked October 2, 2026. Environment capabilities, licensing and capacity must be confirmed before implementation. The status remains Draft pending trainer review.

Requirement Document: Microsoft Power Automate Hands-On Course