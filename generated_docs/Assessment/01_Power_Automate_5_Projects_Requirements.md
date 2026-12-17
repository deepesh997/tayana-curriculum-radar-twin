# Microsoft Power Automate —  5 Core Hands-On Assessment Projects
## Level 2 Enterprise Automation Specification

### Executive Overview

This specification sets out the five mandatory, production-grade hands-on projects for the **Microsoft Power Automate Hands-On Course (Level 2)**. Each project is engineered to evaluate the candidate's mastery of real-world enterprise cloud and desktop workflow engineering, including data intake validation, multi-tier approvals, relational data persistence, error handling (Scope Try/Catch/Finally), idempotent retry mechanics, and second-maker handover packaging.

Assessments for these five Power Automate projects commence **Wednesday, October 7, 2026** under the direct review and evaluation of **Deepesh Jain**.

---

### Summary of Projects

| Project ID | Project Title | Architecture Highlights | Core Integration Connectors |
| :--- | :--- | :--- | :--- |
| **PA-PROJ-01** | Leave and Purchase Approval Hub | Form validation, manager routing table, Teams/Outlook notifications, scheduled escalation flow, Try/Catch/Finally | Microsoft Forms, SharePoint Online, Office 365 Users, Approvals, Microsoft Teams |
| **PA-PROJ-02** | Invoice Intake and Approval Automation | Multi-page invoice PDF ingestion, confidence threshold verification, duplicate check, human-in-the-loop correction gate, Teams card approvals | SharePoint Online, AI Builder Prebuilt Invoice Model, Approvals, Microsoft Teams, Outlook |
| **PA-PROJ-03** | Smart Email Triage & Support Incident Automation | Incoming email parsing, HTML sanitization, multiclass classification, confidence routing, false-positive auditing, incident escalation | Office 365 Outlook, AI Builder Category Classifier, Microsoft Teams, SharePoint Online |
| **PA-PROJ-04** | Enterprise Lead Intake & CRM Tracker | Form/webhook intake, schema validation, email normalization, duplicate lookup, external HTTP CRM integration, error alerting | Microsoft Forms, HTTP connector, SharePoint Online / Dataverse, Outlook, Microsoft Teams |
| **PA-PROJ-05** | Capstone: Back-Office Hybrid Automation Suite | Attended Power Automate Desktop file reconciliation & Excel reporting + Cloud Flow orchestration with shared RunID ledger, second-maker packaging | Power Automate Desktop (PAD), Excel Online, SharePoint Online, Approvals, Microsoft Teams |

---


Requirement Document: Microsoft Power Automate Hands-On Course


---

## Project 1 - Leave and Purchase Approval Hub



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Leave and Purchase Approval Hub |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Draft - learner project specification |
| Last Updated | October 2, 2026 |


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


---

## Project 2 - Invoice Intake and Approval Automation



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Invoice Intake and Approval Automation |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Draft - learner project specification |
| Last Updated | October 2, 2026 |


### 2. Objectives & Scope



#### 2.1 Course Objective


Build a sandbox invoice workflow triggered by a PDF uploaded to SharePoint. AI Builder extracts supported fields and confidence values. The flow validates vendor and amount, preserves the source, routes uncertain values for reviewer correction and requests approval only after validation. It never pays an invoice.


#### 2.2 Learning Scope


In Scope:

Test PDF library and approved-vendor list.

AI Builder invoice/document model with field and confidence mapping.

Validation, duplicate checks and a reviewer correction path.

Approval, audit trail and exception handling.

Out of Scope:

Payments, bank details, ERP posting and production tax compliance.

Assuming every model returns identical fields or confidence properties.


### 3. Target Audience Requirements (Pre-requisites)


Sandbox accounts for Outlook, Teams and OneDrive/SharePoint; synthetic test data only.

Check maker permissions, connections, DLP policies and required licenses before building.

Complete AI Builder fundamentals and document processing. Confirm usable AI Builder capacity/credits, model access and required licenses. For a custom model, train and publish it before flow integration.

Assumption: schemas, routing rules and tests below are proposed exercises, not an existing client specification.

Training-plan coverage: AI Builder fundamentals; document processing; data handling; approvals; reliability and governance.


### 4. Business Requirements Document (BRD)


| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| BRD-001 | Structured invoice register | Keep PDF sources and extracted values traceable. | High |
| BRD-002 | Reliable validation | Stop incomplete or duplicate invoices from approval. | High |
| BRD-003 | Human correction and approval | People correct extraction and decide before any next step. | High |
| BRD-004 | Exception visibility | Model failures and changes remain inspectable. | High |


### 5. Product Requirements Document (PRD)


| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| PRD-001 | PDF intake | Finance trainees upload synthetic documents. | High |
| PRD-002 | Extraction and validation | Reviewers see fields, confidence and reasons together. | High |
| PRD-003 | Correction and approval queue | People fix exceptions and record decisions. | High |
| PRD-004 | Audit register | Owners inspect originals, corrections and failures. | High |


### 6. Software Requirements Specification (SRS)



#### 6.1 Functional Requirements


| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| FR-001 | Intake | Start on a new test PDF and retrieve its content; check source item ID for replay. | High |
| FR-002 | Extraction | Call the selected AI Builder model and map supported fields and available confidence values. | High |
| FR-003 | Registration | Save extracted values with a source file link, source item ID and original output. | High |
| FR-004 | Validation | Check required invoice fields, positive total, currency and one match to the test vendor list. | High |
| FR-005 | Duplicate control | Check a normalized vendor-plus-invoice-number key; flag potential duplicates for review. | High |
| FR-006 | Correction | Missing or below-threshold fields enter NeedsReview; preserve original and corrected values, reviewer and correction time. Revalidate before approval. | High |
| FR-007 | Approval | Request approval only for valid records; save decision, comments and timestamp without payment. | High |
| FR-008 | Recovery | Log validation reasons and final status; AI/connector failure sets Error and alerts the test owner, never Approved. | High |


#### 6.2 Non-Functional Requirements


| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| NFR-001 | Reliability | Replays and failures shall not silently create duplicate business records or inconsistent state. | Replay/failure test evidence |
| NFR-002 | Security | Use restricted sandbox access and safe notification payloads; keep credentials out of logs. | Permissions and payload review |
| NFR-003 | Performance | Measure system processing time separately from human waiting; no fixed SLA is assumed. | Flow run history |
| NFR-004 | Maintainability | Use named actions, configurable values and a runbook that another maker can follow. | Peer review and setup test |


### 7. Technical Requirements


TR-001 (Data Schema)

Invoices: SourceItemID (text), SourceFileLink (link), VendorName, InvoiceNumber (text), InvoiceDate (date), Total (number), Currency, InvoiceKey (text), ExtractionJSON/ConfidenceJSON (multiline), ValidationReason, Status (New/NeedsReview/PendingApproval/Approved/Rejected/Duplicate/Error), CorrectedBy, CorrectedAt (date-time). Vendors: VendorCode, VendorName, Active.

TR-002 (Flow Sequence)

File trigger > Retrieve content > Extract > Map fields > Validate/duplicate check > Save record > NeedsReview or PendingApproval. A correction flow revalidates when a reviewer submits corrected data; ensure the status transition issues only one approval.

Figure 2: Project 2 workflow: Invoice Intake and Approval Automation. Blue = trigger, orange = decision, green = outcome, red = error or review path, dashed = failure handling. FR IDs refer to Section 6.1.

TR-003 (Configuration and Integration)

Choose an available prebuilt invoice or trained custom document model. Inspect a real test run before binding field paths. Confidence threshold is configurable and chosen after evaluation; absent confidence is not high confidence.

TR-004 (Test Evidence and Deliverables)

Valid PDF; missing total; unknown vendor; low confidence; correction; rejection; duplicate invoice; AI/connector failure. Compare expected and extracted fields on labeled samples.

Deliverables: flow export or solution where supported; schema and configuration notes; sample data; runbook; test matrix with expected/actual results, screenshots and run-history references. Capstone additionally includes desktop artifacts, sample workbook, manifest and support checklist.


### 8. User Stories


| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| US-001 | As a finance trainee, I want to capture a source invoice. | Given a PDF, when extraction finishes, then its file link and supported fields are stored. | High | FR-001, FR-002, FR-003 |
| US-002 | As a reviewer, I want to correct uncertain extraction. | Given invalid or uncertain values, when corrected, then revalidation occurs before approval. | High | FR-004, FR-006 |
| US-003 | As a approver, I want to decide on validated invoices. | Given a validated record, when approval completes, then the decision is stored without payment. | High | FR-007 |
| US-004 | As a support maker, I want to spot duplicates and failures. | Given a duplicate or failed model call, when processed, then a review/error state and audit evidence exist. | High | FR-005, FR-008 |


### 9. Traceability Matrix


| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| PDF register | BRD-001 | PRD-001 | FR-001, FR-002, FR-003 | US-001 |
| Validation and duplicates | BRD-002 | PRD-002 | FR-004, FR-005 | US-002, US-004 |
| Correction and approval | BRD-003 | PRD-003 | FR-006, FR-007 | US-002, US-003 |
| Audit and recovery | BRD-004 | PRD-004 | FR-008 | US-004 |

IDs are local to this project. Technical requirements implement these functions; the test matrix includes NFR checks. All priorities are proposed for the core learner exercise.


### 10. References


Content basis: Power Automate + AI Builder training plan supplied by Deepesh Jain on October 2, 2026. Format basis: supplied Tayana Academy Level 2 requirement document. No client names, savings metrics or production guarantees are assumed.

Use AI Builder to process invoice formshttps://learn.microsoft.com/en-us/training/modules/use-ai-builder-process-invoice/

Use AI Builder in Power Automatehttps://learn.microsoft.com/en-us/training/modules/ai-builder-power-automate/

Build approval flows with Power Automatehttps://learn.microsoft.com/training/modules/build-approval-flows/

Microsoft Learn references checked October 2, 2026. Environment capabilities, licensing and capacity must be confirmed before implementation. The status remains Draft pending trainer review.

Requirement Document: Microsoft Power Automate Hands-On Course


---

## Project 3 - Smart Email Triage



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Smart Email Triage |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Draft - learner project specification |
| Last Updated | October 2, 2026 |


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


---

## Project 4 - Lead Intake and CRM Tracker



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Lead Intake and CRM Tracker |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Draft - learner project specification |
| Last Updated | October 2, 2026 |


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


---

## Project 5 - Capstone: Back-Office Automation Suite



### 1. Document Control


| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Capstone: Back-Office Automation Suite |
| Course | Microsoft Power Automate + AI Builder Hands-on |
| Target Audience | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| Version | 1.2 (workflow diagrams and assessment framework) |
| Status | Draft - learner project specification |
| Last Updated | October 2, 2026 |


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