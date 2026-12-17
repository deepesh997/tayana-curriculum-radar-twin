# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 14: Build an End-to-End Enterprise Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 14 - Build an End-to-End Enterprise Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
This is the **capstone project** for the Microsoft Power Automate Hands-on Level 2 course. The objective is to guide trainees through designing and building a **complete end-to-end enterprise Vendor Invoice Processing and Approval Workflow** that orchestrates every major capability covered in the Level 2 curriculum into a single, production-quality automation solution. Trainees will integrate: **SharePoint** (file storage and list management), **AI Builder** (invoice data extraction), a **REST API** (vendor validation), **SharePoint Online** (purchase order lookup), **Microsoft Dataverse** (approved invoice ledger), a **Power Automate Approval** (manager sign-off for high-value invoices), **OneDrive** (audit logging), **email notifications**, and a **daily summary reporting flow** — all governed by structured error handling, run logging, and operational monitoring principles.

#### 2.2 Business Scenario
A vendor uploads an invoice PDF to a SharePoint document library. The system automatically:
1.  Extracts invoice data using AI Builder.
2.  Validates the vendor against a public REST API registry.
3.  Matches the invoice to an existing purchase order in SharePoint Online.
4.  Routes invoices over $5,000 for manager approval via Power Automate Approvals.
5.  Posts approved invoices to the Dataverse approved invoice ledger and the SharePoint `InvoiceRegistry` list.
6.  Logs every pipeline step to an OneDrive audit log file.
7.  Sends status notifications to the vendor, the finance team, and the approving manager.
8.  Generates a daily summary report emailed to the Finance Director.

#### 2.3 Learning Scope
*   **In Scope:**
    *   Pre-creating all required data stores: SharePoint library `VendorInvoices`, SharePoint list `InvoiceRegistry`, SharePoint list `PipelineRunLog`, Dataverse table `pa_ApprovedInvoices`, SharePoint Online table `PurchaseOrders`, OneDrive folder `/PowerAutomateWork/AuditLogs/`.
    *   **Main Orchestration Flow** (`EI_VendorInvoiceOrchestrator`) — triggered by SharePoint file upload.
    *   **Daily Report Flow** (`EI_DailySummaryReport`) — triggered by Recurrence, reads `PipelineRunLog`, sends summary email.
    *   Within the main flow:
        *   AI Builder invoice extraction with confidence gating (≥ 0.80).
        *   HTTP GET vendor validation against `https://jsonplaceholder.typicode.com/users/{id}`.
        *   SharePoint Online purchase order lookup (match by vendor name).
        *   Conditional approval routing: invoices with `AmountDue > 5000` → Power Automate Approval action.
        *   On approval: write to Dataverse `pa_ApprovedInvoices` and SharePoint `InvoiceRegistry`.
        *   On rejection: update SharePoint `InvoiceRegistry` with status `Rejected`.
        *   Step-level audit logging to OneDrive `audit_log.txt` at each major pipeline stage.
        *   Email notifications: vendor acknowledgement, approval request to manager, final status email.
        *   Pipeline run log entry in SharePoint `PipelineRunLog` on flow completion.
    *   Configuring **Configure run-after** error handling at each source integration point.
    *   Final verification: end-to-end manual test with a sample invoice PDF.
*   **Out of Scope:**
    *   ERP or SAP system direct integration (beyond scope of this course module).
    *   Custom Power Automate connector development.
    *   Multi-stage approval chains (single manager approval is implemented).
    *   Real vendor API authentication (public test endpoint used for training).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topics 1 through 13**.
*   A web browser and active internet connection.
*   An active M365 developer account with:
    *   Power Automate Premium license.
    *   AI Builder credits (≥ 10 for testing).
    *   SharePoint Online, OneDrive for Business, Dataverse, and SharePoint Online access.
    *   Power Automate Approvals (included in most M365 plans).

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Automated Invoice Capture | Finance teams must process vendor invoices automatically without manual data entry from PDFs. | High |
| **BRD-002** | Vendor Identity Verification | All invoices must be matched to a registered vendor before processing to prevent fraudulent invoice acceptance. | High |
| **BRD-003** | Purchase Order Matching | Every invoice must be matched to an approved PO in SharePoint Online before payment authorization. | High |
| **BRD-004** | High-Value Invoice Approval | Invoices exceeding $5,000 require explicit manager approval before being accepted into the financial system. | High |
| **BRD-005** | Approved Invoice Ledger | All approved invoices must be persisted to both the Dataverse ledger and the SharePoint registry for dual-system redundancy. | High |
| **BRD-006** | Full Audit Trail | Every pipeline action (extraction, validation, PO match, approval, posting) must be logged with a timestamp to an immutable audit file. | High |
| **BRD-007** | Stakeholder Communication | Vendors, finance staff, and approving managers must receive real-time status notifications throughout the pipeline. | High |
| **BRD-008** | Daily Operations Report | The Finance Director must receive a daily summary of invoice processing activity for governance oversight. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | File-Triggered Orchestration | Pipeline starts automatically when any vendor invoice is uploaded to SharePoint. | High |
| **PRD-002** | AI Invoice Extractor | Extracts structured invoice fields using AI Builder with confidence gating. | High |
| **PRD-003** | Vendor Validator | Confirms vendor registration via REST API before processing. | High |
| **PRD-004** | PO Matcher | Queries SharePoint Online to verify the invoice maps to an approved purchase order. | High |
| **PRD-005** | Approval Router | Routes invoices > $5,000 to manager approval; auto-approves ≤ $5,000. | High |
| **PRD-006** | Dual-System Poster | Posts approved invoice data to both Dataverse ledger and SharePoint registry. | High |
| **PRD-007** | Audit Logger | Writes timestamped step records to the OneDrive audit log at each pipeline stage. | High |
| **PRD-008** | Notification Hub | Sends contextual emails to vendors, finance team, and managers at key pipeline milestones. | High |
| **PRD-009** | Daily Report Generator | A separate scheduled flow reads `PipelineRunLog` and distributes a formatted daily report. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | File Trigger | The main flow shall trigger when a new file is created in the SharePoint library `VendorInvoices`. | High |
| **FR-002** | File Retrieval | The flow shall retrieve the binary file content of the uploaded document. | High |
| **FR-003** | AI Extraction | The flow shall invoke AI Builder Invoice Processing to extract: `InvoiceId`, `VendorName`, `AmountDue`, `InvoiceDate`. | High |
| **FR-004** | Confidence Gate | The flow shall only continue processing if the AI model confidence score is ≥ 0.80; otherwise route to rejection log. | High |
| **FR-005** | Vendor Validation | The flow shall call the REST API `https://jsonplaceholder.typicode.com/users/1` to simulate a vendor registry lookup. | High |
| **FR-006** | PO Lookup | The flow shall query the SharePoint Online `PurchaseOrders` table to find a matching PO by vendor name. | High |
| **FR-007** | PO Match Check | If no matching PO is found, the flow shall log the rejection and send a notification; processing shall stop. | High |
| **FR-008** | Approval Routing | If `AmountDue > 5000`, the flow shall send a Power Automate Approval request to the configured manager. | High |
| **FR-009** | Auto-Approval | If `AmountDue ≤ 5000`, the flow shall automatically approve and proceed to posting. | High |
| **FR-010** | Invoice Posting | On approval (manual or auto), the flow shall create records in both Dataverse `pa_ApprovedInvoices` and SharePoint `InvoiceRegistry`. | High |
| **FR-011** | Rejection Handling | On manager rejection, the flow shall update the SharePoint `InvoiceRegistry` entry with status `Rejected` and notify the vendor. | High |
| **FR-012** | Audit Logging | The flow shall append a structured log entry to `audit_log.txt` on OneDrive after each major pipeline stage. | High |
| **FR-013** | Notifications | The flow shall send emails at: (a) vendor acknowledgement, (b) manager approval request, (c) final approved/rejected status. | High |
| **FR-014** | Pipeline Run Log | The flow shall create one entry in the SharePoint `PipelineRunLog` list on flow completion, recording invoice ID, status, and duration. | High |
| **FR-015** | Daily Report | The `EI_DailySummaryReport` flow shall trigger daily, query `PipelineRunLog`, and email a summary to the Finance Director. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Reliability | All integration failures must be caught and logged; no invoice is silently dropped. | Run history + log verification |
| **NFR-002** | Performance | The main pipeline (excluding approval wait time) must complete within 5 minutes. | Run duration check |
| **NFR-003** | Auditability | Every flow run must produce a `PipelineRunLog` entry and an `audit_log.txt` record. | List/file item count |
| **NFR-004** | Governance | The daily report must be generated and delivered by 09:00 UTC every business day. | Email timestamp verification |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint Library – `VendorInvoices`):** Standard document library for incoming invoice PDF uploads.
*   **TR-002 (SharePoint List – `InvoiceRegistry`):**
    *   `Title` (Invoice ID), `VendorName` (Text), `AmountDue` (Number), `PONumber` (Text), `Status` (Choice: Pending / Approved / Rejected / Error), `ProcessedTime` (Date and Time), `ApprovedBy` (Text).
*   **TR-003 (SharePoint List – `PipelineRunLog`):**
    *   `Title` (Invoice ID), `RunStatus` (Choice: Success / Failed / Rejected / Error), `AmountDue` (Number), `VendorName` (Text), `RunDuration` (Text), `RunTime` (Date and Time).
*   **TR-004 (Dataverse Table – `pa_ApprovedInvoices`):**
    *   `pa_InvoiceID` (Text), `pa_VendorName` (Text), `pa_AmountDue` (Currency), `pa_PONumber` (Text), `pa_ApprovedBy` (Text), `pa_ApprovedDate` (Date).
*   **TR-005 (SharePoint Online Table – `PurchaseOrders`):**
    *   `POID` (INT PK), `PONumber` (NVARCHAR), `VendorName` (NVARCHAR), `AuthorizedAmount` (DECIMAL), `Status` (NVARCHAR).
*   **TR-006 (Audit Log Format):**
    `[Timestamp] | Stage: [StageName] | InvoiceID: [ID] | Status: [OK/FAIL] | Notes: [Details]`
*   **TR-007 (Approval Threshold):** `AmountDue > 5000` triggers manager approval; `AmountDue ≤ 5000` auto-proceeds.
*   **TR-008 (AI Confidence Threshold):** `confidence ≥ 0.80`.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Vendor, I want to receive an acknowledgement email immediately after uploading my invoice, so that I know it has been received and is being processed. | **Given** an invoice is uploaded, **When** the flow triggers, **Then** a vendor acknowledgement email is sent within 2 minutes. | High | `FR-001`, `FR-013` |
| **US-002** | As a Finance Manager, I want high-value invoices requiring my approval delivered to my inbox, so that I can review and decide without logging into any system. | **Given** `AmountDue > 5000`, **When** the approval stage runs, **Then** an approval email with invoice details is sent to the manager's inbox. | High | `FR-008` |
| **US-003** | As a Finance Director, I want a daily email report of all invoice processing activity, so that I can monitor pipeline health and identify bottlenecks. | **Given** the daily report flow runs at 09:00 UTC, **When** `PipelineRunLog` contains entries from the past 24 hours, **Then** a formatted summary email is received. | High | `FR-015` |
| **US-004** | As an IT Auditor, I want a complete, timestamped audit trail of every pipeline stage, so that I can reconstruct any invoice's journey through the system for compliance reviews. | **Given** a flow run completes, **When** I open `audit_log.txt`, **Then** entries exist for each pipeline stage with timestamps and outcome status. | High | `FR-012`, `NFR-003` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **File Trigger & AI Extraction** | `BRD-001` | `PRD-001`, `PRD-002` | `FR-001`–`FR-004` | `US-001` |
| **Vendor Validation** | `BRD-002` | `PRD-003` | `FR-005` | `US-004` |
| **PO Matching** | `BRD-003` | `PRD-004` | `FR-006`, `FR-007` | `US-004` |
| **Approval Routing** | `BRD-004` | `PRD-005` | `FR-008`, `FR-009` | `US-002` |
| **Dual Posting** | `BRD-005` | `PRD-006` | `FR-010`, `FR-011` | — |
| **Audit Logging** | `BRD-006` | `PRD-007` | `FR-012` | `US-004` |
| **Notifications** | `BRD-007` | `PRD-008` | `FR-013` | `US-001`, `US-002` |
| **Run Log & Daily Report** | `BRD-008` | `PRD-009` | `FR-014`, `FR-015` | `US-003` |

---

### 10. References
*   [AI Builder – Invoice Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [Power Automate Approvals – Start and wait for an approval](https://learn.microsoft.com/en-us/power-automate/approvals-markdown-support)
*   [SharePoint Online connector – Get rows (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Microsoft Dataverse – Create a new row](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#create-a-new-row)
*   [SharePoint – Get items Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-items)
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Power Platform ALM and Deployment](https://learn.microsoft.com/en-us/power-platform/alm/overview-alm)
