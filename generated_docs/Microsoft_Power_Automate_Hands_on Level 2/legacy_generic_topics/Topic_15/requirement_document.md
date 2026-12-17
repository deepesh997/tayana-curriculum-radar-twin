# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 15: Production-Ready Business Automation Capstone

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 15 - Production-Ready Business Automation Capstone |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
This is the **final capstone project** for the Microsoft Power Automate Hands-on Level 2 course. It simulates a complete, real-world enterprise automation implementation lifecycle — from **requirements gathering** through **production deployment** and **operational monitoring**. Trainees will design, build, test, secure, monitor, and deploy a **Production-Ready Employee Expense Report Processing System** that integrates all Level 2 capabilities into a single governed, observable, and maintainable enterprise automation solution.

The solution demonstrates professional-grade automation engineering: reusable modular architecture (child flows), multi-system integration, AI-powered data extraction, rule-based validation, centralized logging, a SharePoint-based monitoring dashboard, data loss prevention (DLP) awareness, Environment Variable-based configuration management, automated error recovery with retry logic, and solution-based deployment to a production-simulated environment.

#### 2.2 Business Scenario
An organization requires an automated **Expense Report Processing System**. Employees upload receipt PDFs or photos to a SharePoint library. The system:
1.  **Extracts** expense data using AI Builder (amount, merchant, date, category).
2.  **Validates** the expense against company policy rules (amount limits, allowed categories).
3.  **Looks up** the employee's department budget via a REST API.
4.  **Stores** validated expense records in SharePoint Online and synchronizes them to Dataverse.
5.  **Routes** high-value expenses (> $500) for manager approval.
6.  **Logs** every pipeline action to a centralized SharePoint `SystemAuditLog` list.
7.  **Monitors** pipeline health via a SharePoint-based **Operations Dashboard** list that Power Automate maintains.
8.  **Recovers** automatically from transient failures using retry logic and compensating actions.
9.  **Reports** a daily operational summary to department heads.
10. **Deploys** as a managed Power Platform Solution with all configuration externalized.

#### 2.3 Learning Scope
*   **In Scope:**
    *   **Architecture Phase**: Designing the full solution architecture before implementation (documented in the implementation plan).
    *   **Modular Design**: Three reusable **Child Flows** — `CF_ValidateExpense`, `CF_LogAuditEntry`, `CF_SendExpenseNotification`.
    *   **Main Orchestrator**: `CAP_ExpenseOrchestrator` — main processing pipeline flow.
    *   **Daily Report Flow**: `CAP_DailySummaryReport` — scheduled reporting.
    *   **Recovery Flow**: `CAP_ErrorRecoveryHandler` — monitors error queue and retries failed items.
    *   Pre-creating: SharePoint library `ExpenseReceipts`, SharePoint list `ExpenseRegister`, SharePoint list `SystemAuditLog`, SharePoint list `OperationsDashboard`, SharePoint list `ErrorQueue`, Dataverse table `pa_ExpenseRecords`, SharePoint Online table `Expenses`.
    *   Environment Variables for: approval threshold (`ExpenseApprovalThreshold`), manager email (`ManagerEmailAddress`), API endpoint (`BudgetAPIEndpoint`).
    *   **Security**: Demonstrating DLP policy awareness; using Environment Variables instead of hardcoded secrets; flow ownership and sharing settings.
    *   **Monitoring Dashboard**: Power Automate updates the `OperationsDashboard` SharePoint list after each run; learners view dashboard as a SharePoint list view.
    *   **Error Recovery**: Failed expense records written to `ErrorQueue`; `CAP_ErrorRecoveryHandler` retries them on a schedule.
    *   **Deployment**: Exporting the Solution as a managed package; importing to a production-simulated environment.
*   **Out of Scope:**
    *   Power BI report development (SharePoint list view used as dashboard substitute).
    *   Azure DevOps CI/CD pipeline automation.
    *   Custom connector development.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topics 1 through 14**.
*   An active M365 developer account with Power Automate Premium, AI Builder credits, SharePoint Online, OneDrive, Dataverse, and SharePoint Online access.
*   Access to two Power Platform environments: **Development** (for building) and a second environment simulating **Production** (for deployment testing).

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Automated Expense Capture | Finance must eliminate manual data entry from receipt processing to reduce errors and processing time. | High |
| **BRD-002** | Policy Enforcement | All expenses must be validated against approved categories and per-transaction amount limits before processing. | High |
| **BRD-003** | Budget Verification | Expenses must be checked against the submitting department's available budget via the HR API before approval. | High |
| **BRD-004** | High-Value Approval | Expenses exceeding the configured threshold must receive explicit manager sign-off before posting to the ledger. | High |
| **BRD-005** | Dual-System Ledger | Approved expenses must be recorded in both SharePoint Online (operational database) and Dataverse (finance application) for redundancy. | High |
| **BRD-006** | Full Audit Trail | Every pipeline action must be logged with actor, timestamp, and outcome to a centralized audit list for compliance. | High |
| **BRD-007** | Operational Visibility | IT Operations must have a real-time dashboard showing pipeline health, error rates, and processing volumes without accessing Power Automate directly. | High |
| **BRD-008** | Automated Error Recovery | Transient failures must be automatically retried without requiring manual intervention. | High |
| **BRD-009** | Governance & Security | API credentials and configuration values must never be hardcoded; solution must be deployable across environments without code changes. | High |
| **BRD-010** | Daily Operational Report | Department heads must receive a daily summary of expense processing activity for budget oversight. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | AI Receipt Extractor | Extracts expense fields from uploaded receipts with confidence gating. | High |
| **PRD-002** | Policy Validator (Child Flow) | Reusable expense validation component enforcing category and amount rules. | High |
| **PRD-003** | Budget API Checker | Verifies department budget availability via REST API before processing. | High |
| **PRD-004** | Approval Router | Routes expenses above the threshold for manager approval; auto-approves below. | High |
| **PRD-005** | Dual-System Poster | Writes approved expenses to SharePoint Online and Dataverse in one atomic sequence. | High |
| **PRD-006** | Audit Logger (Child Flow) | Reusable centralized logging component writing to `SystemAuditLog`. | High |
| **PRD-007** | Notification Hub (Child Flow) | Reusable email notification component for submitters, managers, and finance. | High |
| **PRD-008** | Operations Dashboard Updater | Updates `OperationsDashboard` after every run for real-time IT visibility. | High |
| **PRD-009** | Error Queue & Recovery | Failed items written to `ErrorQueue`; retry flow re-processes them automatically. | High |
| **PRD-010** | Daily Summary Reporter | Scheduled flow querying audit log and emailing daily summary to department heads. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | File Trigger | `CAP_ExpenseOrchestrator` shall trigger when a file is created in SharePoint library `ExpenseReceipts`. | High |
| **FR-002** | AI Extraction | The flow shall invoke AI Builder Receipt Processing model to extract: `MerchantName`, `TransactionDate`, `Total`, `Category`. | High |
| **FR-003** | Confidence Gate | Processing shall continue only if AI confidence ≥ 0.80; lower confidence routes to `ErrorQueue`. | High |
| **FR-004** | CF_ValidateExpense | Child Flow shall validate: `Total > 0`, `Total ≤ $2,000` (per-transaction limit), and `Category` is in the approved list. | High |
| **FR-005** | Budget API Check | The flow shall call the REST API using the `BudgetAPIEndpoint` Environment Variable to simulate budget verification. | High |
| **FR-006** | Approval Routing | If `Total > ExpenseApprovalThreshold` (default: $500), trigger manager approval. If ≤ threshold, auto-approve. | High |
| **FR-007** | SharePoint Online Insert | On approval, insert the expense record into the SharePoint Online `Expenses` table. | High |
| **FR-008** | Dataverse Sync | On approval, create a corresponding row in Dataverse `pa_ExpenseRecords`. | High |
| **FR-009** | CF_LogAuditEntry | Child Flow shall create a `SystemAuditLog` item at every pipeline stage with: stage name, status, timestamp, and notes. | High |
| **FR-010** | Dashboard Update | After each run, the flow shall update the `OperationsDashboard` list with: run time, status, total processed count, error count. | High |
| **FR-011** | Error Queue | Any unrecoverable failure shall write the failed record details to the `ErrorQueue` SharePoint list. | High |
| **FR-012** | CF_SendExpenseNotification | Child Flow shall send contextual emails at: receipt acknowledgement, approval request, and final status. | High |
| **FR-013** | CAP_ErrorRecoveryHandler | A scheduled flow (hourly) shall query `ErrorQueue`, retry each failed item by re-invoking the relevant child flows, and update the queue item status. | High |
| **FR-014** | CAP_DailySummaryReport | A scheduled daily flow (09:00 UTC) shall query `SystemAuditLog`, compute totals, and email a summary to department heads. | High |
| **FR-015** | Environment Variables | All configurable values (`ExpenseApprovalThreshold`, `ManagerEmailAddress`, `BudgetAPIEndpoint`) shall be stored as Environment Variables. | High |
| **FR-016** | Solution Packaging | All flows, environment variables, and connection references shall be packaged in the `ExpenseAutomationSolution` managed solution. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | No credentials or endpoint URLs shall be hardcoded in flow action fields. | Code review / Environment Variable audit |
| **NFR-002** | Reliability | Every receipt upload must produce exactly one outcome: a registry entry, an approval, or an error queue entry. | Run history + list count verification |
| **NFR-003** | Recoverability | Failed items in `ErrorQueue` must be automatically retried within 1 hour. | Recovery flow run history |
| **NFR-004** | Observability | The `OperationsDashboard` list must reflect the current pipeline health within 2 minutes of each run completion. | Dashboard item timestamp check |
| **NFR-005** | Portability | The solution must deploy to a second environment without modifying any flow action. | Export + import test |
| **NFR-006** | Performance | The main pipeline (excluding approval wait) must complete within 5 minutes per receipt. | Run duration check |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint Library – `ExpenseReceipts`):** Accepts PDF, JPEG, PNG receipt uploads.
*   **TR-002 (SharePoint List – `ExpenseRegister`):**
    *   `Title` (Receipt File Name), `MerchantName` (Text), `TransactionDate` (Date), `Total` (Number, 2dp), `Category` (Choice: Travel / Meals / Office / Software / Other), `Status` (Choice: Pending / Approved / Rejected / Error), `SubmittedBy` (Text), `ProcessedTime` (Date & Time).
*   **TR-003 (SharePoint List – `SystemAuditLog`):**
    *   `Title` (Stage Name), `FlowRunID` (Text), `Status` (Choice: OK / FAIL / WARN), `Notes` (Multiple lines), `Timestamp` (Date & Time).
*   **TR-004 (SharePoint List – `OperationsDashboard`):**
    *   `Title` (Report Date), `TotalRuns` (Number), `Successful` (Number), `Failed` (Number), `Pending` (Number), `LastUpdated` (Date & Time).
*   **TR-005 (SharePoint List – `ErrorQueue`):**
    *   `Title` (Receipt File Name), `FailureStage` (Text), `ErrorMessage` (Multiple lines), `RetryCount` (Number), `RetryStatus` (Choice: Pending / Retried / Resolved / Abandoned), `QueuedTime` (Date & Time).
*   **TR-006 (SharePoint Online Table – `Expenses`):**
    *   `ExpenseID` (INT PK), `ReceiptFileName` (NVARCHAR), `MerchantName` (NVARCHAR), `TransactionDate` (DATE), `Total` (DECIMAL), `Category` (NVARCHAR), `SubmittedBy` (NVARCHAR), `ApprovedBy` (NVARCHAR), `ProcessedDate` (DATETIME).
*   **TR-007 (Dataverse Table – `pa_ExpenseRecords`):**
    *   `pa_ReceiptFileName` (Text), `pa_MerchantName` (Text), `pa_Total` (Currency), `pa_Category` (Text), `pa_ApprovedBy` (Text), `pa_ProcessedDate` (Date only).
*   **TR-008 (Environment Variables):**
    *   `ExpenseApprovalThreshold` (Decimal, default: `500`).
    *   `ManagerEmailAddress` (Text, default: your M365 email).
    *   `BudgetAPIEndpoint` (Text, default: `https://jsonplaceholder.typicode.com/todos/1`).
*   **TR-009 (Policy Rules):** Approved categories: `Travel`, `Meals`, `Office`, `Software`. Per-transaction limit: $2,000.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an Employee, I want to upload a receipt photo and receive an automated acknowledgement, so that I know my expense is in the processing queue. | **Given** a receipt is uploaded, **When** the pipeline starts, **Then** an acknowledgement email is sent within 2 minutes. | High | `FR-001`, `FR-012` |
| **US-002** | As a Finance Manager, I want only policy-compliant expenses submitted for my approval, so that I am not reviewing invalid submissions. | **Given** an expense fails validation, **When** CF_ValidateExpense returns false, **Then** the expense is rejected and the employee notified — no approval request is sent. | High | `FR-004`, `FR-012` |
| **US-003** | As an IT Operations Engineer, I want a real-time dashboard showing processing volumes and error rates, so that I can detect pipeline issues without accessing Power Automate. | **Given** any flow run completes, **When** the dashboard update runs, **Then** `OperationsDashboard` reflects the new totals within 2 minutes. | High | `FR-010`, `NFR-004` |
| **US-004** | As a Power Platform Administrator, I want all configuration values stored in Environment Variables, so that deploying to production never requires editing flow definitions. | **Given** the solution is exported and imported to a new environment, **When** environment variables are set, **Then** all flows function correctly without any flow edits. | High | `FR-015`, `FR-016`, `NFR-005` |
| **US-005** | As an IT Operations Engineer, I want failed receipts automatically retried without manual intervention, so that transient system outages do not require manual reprocessing. | **Given** a receipt fails due to a transient error, **When** `CAP_ErrorRecoveryHandler` runs, **Then** the item is retried and the `ErrorQueue` entry updated within 1 hour. | High | `FR-013`, `NFR-003` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **AI Extraction & Confidence Gate** | `BRD-001` | `PRD-001` | `FR-002`, `FR-003` | `US-001` |
| **Policy Validation (Child Flow)** | `BRD-002` | `PRD-002` | `FR-004` | `US-002` |
| **Budget API Check** | `BRD-003` | `PRD-003` | `FR-005` | — |
| **Approval Routing** | `BRD-004` | `PRD-004` | `FR-006` | `US-002` |
| **Dual Write (SharePoint + Dataverse)** | `BRD-005` | `PRD-005` | `FR-007`, `FR-008` | — |
| **Audit Logging (Child Flow)** | `BRD-006` | `PRD-006` | `FR-009` | — |
| **Operations Dashboard** | `BRD-007` | `PRD-008` | `FR-010` | `US-003` |
| **Error Queue & Recovery** | `BRD-008` | `PRD-009` | `FR-011`, `FR-013` | `US-005` |
| **Environment Variables & Deployment** | `BRD-009` | — | `FR-015`, `FR-016` | `US-004` |
| **Daily Report** | `BRD-010` | `PRD-010` | `FR-014` | — |

---

### 10. References
*   [AI Builder – Receipt Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-receipt-processing)
*   [Power Automate Approvals Documentation](https://learn.microsoft.com/en-us/power-automate/modern-approvals)
*   [Environment Variables in Power Platform](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Power Platform ALM – Managed Solutions](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm#managed-and-unmanaged-solutions)
*   [DLP Policies in Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention)
*   [Run a Child Flow](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [SharePoint Online connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/)
*   [Microsoft Dataverse – Create a new row](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#create-a-new-row)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
