# Microsoft Power Automate —  Assessment Project 5
## Capstone: Back-Office Automation Suite

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Many corporate accounting and back-office environments rely on a hybrid architecture: modern cloud workflows handle intake and approvals, but legacy on-premises applications, local file directories, and desktop Excel workbooks still hold operational data. Disconnects between cloud and desktop automation cause broken handovers, unmonitored local failures, and lack of central auditability.

The goal of this capstone project is to build an integrated **Back-Office Hybrid Automation Suite** that pairs an attended Power Automate Desktop (PAD) robotic process with an enterprise Power Automate Cloud Flow. The desktop flow safely archives local files and updates an Excel operational report, while the cloud flow manages AI extraction, human approvals, and centralized ledger logging using a shared correlation `RunID`.

### 2. System Components & Architecture
* **Desktop Automation Layer (Power Automate Desktop - PAD):**
  * Runs on a Windows environment to automate local file operations.
  * Scans a local sandbox staging folder `C:\BackOffice\Staging\`.
  * Verifies file eligibility and locks: checks if files are in use before processing.
  * Archives processed synthetic files into a structured directory `C:\BackOffice\Archive\YYYY-MM\`.
  * Launches local Excel, opens operational report `BackOffice_Daily_Report.xlsx`, appends a new execution row with timestamp, filename, file size, and desktop outcome, and cleanly saves and closes Excel.
  * Outputs execution summary parameters (`DesktopOutcome`, `ProcessedCount`, `ManifestSummary`) back to the calling process.
* **Cloud Orchestration Layer (Power Automate Cloud Flow):**
  * Reuses the Project 2 invoice AI extraction component to parse inbound billing documents.
  * Maintains the mandatory human review and approval gate in Microsoft Teams before any data is finalized.
  * Generates a universal correlation `RunID` (GUID) at initiation, passing it through all desktop and cloud actions.
  * Writes execution state to cloud SharePoint list `RunLedger` tracking `RunID`, `StartedAt`, `DesktopStatus`, `CloudStatus`, and `Approver`.
* **Reliability & Second-Maker Handover:**
  * Implements desktop exception blocks (handling locked Excel files, missing folders, or permission errors) with automatic rollback and manifest logging.
  * Cloud flow incorporates Scope Try/Catch/Finally to alert administrators on partial or total failures.
  * Packaged into an exportable Power Platform Solution (`.zip`) with environment variables and connection references, accompanied by a step-by-step Runbook enabling a second developer to deploy and smoke-test the suite in 15 minutes.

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
* **Core Evaluation Focus:** Attended Power Automate Desktop (PAD) file processing and Excel operational reporting; Cloud Flow orchestration reusing AI invoice extraction; retained human approval gate; unified RunID ledger; second-maker packaging (FR-001 to FR-008).
* **Mandatory Evidence to Submit:**
  * Exported Power Automate Desktop script (`.pad` / flow definition) and Cloud Solution (`.zip`).
  * Sample Excel operational workbook and RunLedger manifest table.
  * Execution evidence for end-to-end hybrid run, desktop locked-file handling, and cloud failure alerts.
  * Second-maker deployment runbook and verified smoke-test checklist.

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

# Microsoft Power Automate Project 5: Capstone: Back-Office Automation Suite



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Capstone: Back-Office Automation Suite |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Approved for Learner Assessment|
| Assessment Start Date | October 7, 2026 (Today) |
| **Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |


### 2. Objectives & Scope



#### 2.1 Course Objective


Combine an attended desktop exercise with a reliable cloud flow and handover pack. Power Automate Desktop archives eligible synthetic files and updates an Excel operational report. A cloud flow reuses the Project 2 invoice AI Builder component, keeps human review, logs run state and alerts the owner. A shared RunID links evidence; cloud-triggered desktop execution is optional after verifying machine access and licensing.


#### 2.2 Learning Scope


In Scope:

Desktop file/folder and Excel actions on approved sample paths.

Recoverable archival rather than permanent deletion.

Reuse Project 2 extraction/validation and human correction.

Try/Catch/Finally, run correlation and controlled recovery.

Cloud solution, connection references, environment variables, runbook and support checklist.

Out of Scope:

Production file deletion, unattended execution by default and live ERP data entry.

Assuming solution export transfers machine registration, local files or credentials.


### 3. Target Audience Requirements (Pre-requisites)


Sandbox accounts for Outlook, Teams and OneDrive/SharePoint; synthetic test data only.

Check maker permissions, connections, DLP policies and required licenses before building.

Complete desktop, reliability and packaging modules. Provide a Windows test machine with Power Automate Desktop, Excel, a sample workbook and writable sandbox folders. Reuse Project 2 with verified AI capacity. Optional cloud-triggered desktop execution requires suitable licensing and registered machine access.

Assumption: schemas, routing rules and tests below are proposed exercises, not an existing client specification.

Training-plan coverage: Desktop automation introduction; reliability and governance; solution packaging and support; capstone; AI Builder document processing.


### 4. Business Requirements Document (BRD)


| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| BRD-001 | Repeatable operational run | A maker can execute documented inputs. | High |
| BRD-002 | Safe file/report processing | Files remain recoverable and report updates stay consistent. | High |
| BRD-003 | Supervised AI processing | Extraction retains reviewer correction and approval. | High |
| BRD-004 | Visible failure state | Partial work and exceptions are recorded. | High |
| BRD-005 | Maintainable handover | Another maker can configure and smoke-test the package. | High |


### 5. Product Requirements Document (PRD)


| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| PRD-001 | Desktop processing routine | Archive files and update the test report. | High |
| PRD-002 | Cloud and AI workflow | Link invoice processing to the operational run. | High |
| PRD-003 | Audit and owner alerts | Inspect outcomes and recovery evidence. | High |
| PRD-004 | Solution and support pack | Maintainers receive setup, tests and ownership details. | High |


### 6. Software Requirements Specification (SRS)



#### 6.1 Functional Requirements


| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| FR-001 | Run setup | Create a RunID and capture configured sandbox paths, workbook and test owner. | High |
| FR-002 | Path validation | Desktop flow shall validate source/archive paths and process only within the approved sandbox. | High |
| FR-003 | Archive | Move eligible files to the archive, retain a manifest and handle collisions without silent overwrite. | High |
| FR-004 | Excel report | Update the defined workbook table, save and close it; handle locked workbook errors without duplicate report rows on replay. | High |
| FR-005 | AI component | Reuse Project 2 invoice extraction, validation, correction and approval without payment. | High |
| FR-006 | Correlation | Link desktop manifest and cloud ledger with RunID; core execution uses an attended desktop run and manual cloud handoff. | High |
| FR-007 | Error handling | Cloud Try/Catch/Finally shall record Succeeded, Partial or Failed using correct run-after settings and alert the owner on failure. | High |
| FR-008 | Packaging and handover | Use cloud solution connection references/environment variables; provide local setup, tests, recovery steps and a second-maker smoke test. | High |


#### 6.2 Non-Functional Requirements


| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| NFR-001 | Reliability | Replays and failures shall not silently create duplicate business records or inconsistent state. | Replay/failure test evidence |
| NFR-002 | Security | Use restricted sandbox access and safe notification payloads; keep credentials out of logs. | Permissions and payload review |
| NFR-003 | Performance | Measure system processing time separately from human waiting; no fixed SLA is assumed. | Flow run history |
| NFR-004 | Maintainability | Use named actions, configurable values and a runbook that another maker can follow. | Peer review and setup test |


### 7. Technical Requirements


TR-001 (Data Schema)

RunLedger: RunID (text), StartedAt/FinishedAt (date-time), DesktopOutcome, InvoiceRecordID, CloudOutcome (Running/Succeeded/Partial/Failed), ErrorReference. Manifest: RunID, OriginalPath, ArchivePath, Operation, Outcome, Error. Excel report: RunID, FileName, ProcessedAt, Outcome. Reuse the Project 2 invoice schema.

TR-002 (Flow Sequence)

Attended desktop run > Validate paths > Archive sample files > Write manifest/report > Pass RunID into manual cloud trigger > Run invoice component > Finalize ledger. Optional cloud-to-desktop action replaces manual handoff only after verified setup.

Figure 5: Project 5 workflow: Capstone Back-Office Automation Suite. Blue = trigger, orange = decision, green = outcome, red = error or review path, dashed = failure handling. FR IDs refer to Section 6.1.

TR-003 (Configuration and Integration)

Use sandbox Input, Archive and Logs folders with configurable eligibility/collision rules. Export cloud solution and separately document desktop artifact import, machine registration, workbook and folders. Keep credentials out of logs and exports.

TR-004 (Test Evidence and Deliverables)

Success; no files; invalid path; name collision; locked Excel; replay; AI failure; low confidence; partial completion; archive restore; second-maker setup.

Deliverables: flow export or solution where supported; schema and configuration notes; sample data; runbook; test matrix with expected/actual results, screenshots and run-history references. Capstone additionally includes desktop artifacts, sample workbook, manifest and support checklist.


### 8. User Stories


| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| US-001 | As a trainee, I want to run safe desktop processing. | Given configured sample paths, when run, then recoverable archives, manifest and Excel updates exist. | High | FR-001, FR-002, FR-003, FR-004 |
| US-002 | As a invoice reviewer, I want to keep AI supervised. | Given uncertain extracted fields, when processed, then the Project 2 correction gate is retained. | High | FR-005 |
| US-003 | As a support owner, I want to see cross-component outcomes. | Given a shared RunID and failure, when finalized, then partial/failure evidence and an owner alert exist. | High | FR-006, FR-007 |
| US-004 | As a maintainer, I want to take over the suite. | Given the package/runbook, when configured, then a smoke test and machine prerequisite checklist are completed. | High | FR-008 |


### 9. Traceability Matrix


| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| Desktop routine | BRD-001, BRD-002 | PRD-001 | FR-001, FR-002, FR-003, FR-004 | US-001 |
| AI invoice component | BRD-003 | PRD-002 | FR-005 | US-002 |
| Correlation and failure | BRD-004 | PRD-003 | FR-006, FR-007 | US-003 |
| Package and support | BRD-005 | PRD-004 | FR-008 | US-004 |

IDs are local to this project. Technical requirements implement these functions; the test matrix includes NFR checks. All priorities are proposed for the core learner exercise.


### 10. References


Content basis: Power Automate + AI Builder training plan supplied by Deepesh Jain on October 2, 2026. Format basis: supplied Tayana Academy Level 2 requirement document. No client names, savings metrics or production guarantees are assumed.

Introduction to desktop flowshttps://learn.microsoft.com/power-automate/desktop-flows/introduction

Trigger desktop flows from cloud flowshttps://learn.microsoft.com/en-us/power-automate/desktop-flows/trigger-desktop-flows

Power Platform application lifecycle managementhttps://learn.microsoft.com/power-platform/alm/

Best practices for error handlinghttps://learn.microsoft.com/training/modules/error-handling/

Use AI Builder in Power Automatehttps://learn.microsoft.com/en-us/training/modules/ai-builder-power-automate/

Microsoft Learn references checked October 2, 2026. Environment capabilities, licensing and capacity must be confirmed before implementation. The status remains Draft pending trainer review.