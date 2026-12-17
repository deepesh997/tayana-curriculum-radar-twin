# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 5: Build a Document Processing Pipeline

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 5 - Build a Document Processing Pipeline |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through building an intelligent, multi-tier **Document Processing Pipeline** in Power Automate. Trainees will develop a solution-aware cloud flow that monitors document uploads, extracts raw text using AI Builder OCR, classifies document categories (Invoice vs. Receipt vs. Purchase Order), routes files via conditional Switch logic to specialized models or manual approval flows, validates parameters, and registers metadata in SharePoint.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating OneDrive directories `/PowerAutomateWork/IncomingDocuments/`, `/PowerAutomateWork/Archive/FailedDocs/`, and `/PowerAutomateWork/SyncLogs/`.
    *   Triggering the flow when a new file is uploaded to the OneDrive `/IncomingDocuments` directory.
    *   Extracting raw text strings using the AI Builder **Extract text from images or PDF documents (OCR)** action.
    *   Classifying text contents using the **Classify text into categories** AI Builder model action.
    *   Routing processing paths using a **Switch** control card evaluating classified categories: `Invoice`, `Receipt`, or `PurchaseOrder`.
        *   **Invoice Branch:** Call AI prebuilt **Extract information from invoices** -> validate invoice totals > 0 -> write metadata to SharePoint list `EnterpriseInvoices`.
        *   **Receipt Branch:** Call AI prebuilt **Extract information from receipts** -> validate receipt totals > 0 -> write metadata to SharePoint list `EnterpriseReceipts`.
        *   **PurchaseOrder Branch (Human-in-the-Loop):** Trigger **Start and wait for an approval (V2)** for manual review -> if approved, write details to SharePoint list `EnterprisePurchaseOrders`.
    *   Writing failed document sync traces to `/PowerAutomateWork/SyncLogs/classification_errors.txt` and moving files to `/Archive/FailedDocs/`.
*   **Out of Scope:**
    *   Training custom deep-learning invoice extraction neural networks on local GPU environments.
    *   Developing custom mobile scanner client applications.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 4**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled to utilize AI Builder and custom connector actions), SharePoint, and OneDrive.
*   AI Builder credits provisioned in the Power Platform environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Cognitive Document Load | Accounts payable teams receive sheets of invoices, receipts, and order files that must be classified and indexed automatically. | High |
| **BRD-002** | Validation Checks | Extracted invoice or receipt totals must exceed zero to prevent corrupt downstream transaction records. | High |
| **BRD-003** | Human-in-the-Loop Reviews | Purchase Orders require manual approval authorizations from managers before updating financial lists. | High |
| **BRD-004** | Error Logging Visibility | AI extraction failures or classification outliers must write log warnings and move documents to failed directories. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | OCR & Classify Engine | Converts file pixels to text and applies text classification tags dynamically. | High |
| **PRD-002** | Specialized AI Routing | Invokes prebuilt models (Invoices vs. Receipts) matching document category metadata. | High |
| **PRD-003** | Approval Gateway | Intercepts Purchase Orders and routes approval requests to managers. | High |
| **PRD-004** | Target Document catalogs | Archives metadata parameters in separate, structured SharePoint Lists. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | File Trigger | The flow shall trigger when a new document is uploaded to `/IncomingDocuments/`. | High |
| **FR-002** | OCR extraction | The flow shall extract document text using the AI Builder OCR card. | High |
| **FR-003** | Text Classifier | The flow shall classify OCR text results into category tags: `Invoice`, `Receipt`, `PurchaseOrder`. | High |
| **FR-004** | Switch Branching | The flow shall route paths using a Switch card evaluating classified Category results. | High |
| **FR-005** | Invoice model | For `Invoice`, run prebuilt invoice extractions, validate totals > 0, and save to `EnterpriseInvoices`. | High |
| **FR-006** | Receipt model | For `Receipt`, run prebuilt receipt extractions, validate totals > 0, and save to `EnterpriseReceipts`. | High |
| **FR-007** | PO Approvals | For `PurchaseOrder`, trigger manager approvals and check if outcome is equal to `Approve`. | High |
| **FR-008** | PO Catalogue | If PO is approved, save details to `EnterprisePurchaseOrders`. | High |
| **FR-009** | Failed Archive | If classification is unknown or fails, move the file to `/Archive/FailedDocs/`. | High |
| **FR-010** | Error log lines | If actions fail, write error trace logs to `classification_errors.txt` on OneDrive. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Accuracy | Classified categories must match the uploaded sheet layout with high confidence. | Confidence score check |
| **NFR-002** | Security | Storefront lists must configure item-level permissions, keeping financial details private. | SharePoint check |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint Lists Schemas):**
    *   `EnterpriseInvoices`: `Title` (Invoice ID), `CustomerName` (Text), `InvoiceTotal` (Number), `InvoiceDate` (Date).
    *   `EnterpriseReceipts`: `Title` (Merchant Name), `ReceiptTotal` (Number), `ReceiptDate` (Date).
    *   `EnterprisePurchaseOrders`: `Title` (PO Number), `RequestedBy` (Text), `TotalAmount` (Number), `ApprovalDate` (Date).
*   **TR-002 (AI OCR Input):** Map dynamic OneDrive file content stream.
*   **TR-003 (AI Category Switch):** Value matches `outputs('Classify_text_into_categories')?['body/classification/results']`
*   **TR-004 (Approval Parameters):** Title: `New Purchase Order Review - [PO Number]`, Assigned To: `UserEmail`.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an Accounts Payable Clerk, I want receipts and invoices sorted automatically, so that I do not spend time indexing files manually. | **Given** a receipt file in queue, **When** flow runs, **Then** it extracts fields and logs to `EnterpriseReceipts`. | High | `FR-001`, `FR-004`, `FR-006` |
| **US-002** | As a Procurement Manager, I want to approve Purchase Orders from my email, so that procurement pipelines stay fast. | **Given** an uploaded PO document, **When** classified, **Then** an Approval card is sent and logs to SharePoint upon approval. | High | `FR-004`, `FR-007`, `FR-008` |
| **US-003** | As an Auditor, I want failed extractions moved to a failed folder, so that corrupt files are flagged. | **Given** a corrupted PDF or invalid document, **When** flow fails, **Then** the file is moved to `/Archive/FailedDocs/`. | High | `FR-009`, `FR-010` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Cognitive OCR & Classify** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **AI models & catalogues**   | `BRD-002` | `PRD-002`, `PRD-004` | `FR-005`, `FR-006` | `US-001` |
| **Human-in-the-Loop Sync**   | `BRD-003` | `PRD-003`, `PRD-004` | `FR-007`, `FR-008` | `US-002` |
| **Failed run archives**       | `BRD-004` | `PRD-004` | `FR-009`, `FR-010` | `US-003` |

---

### 10. References
*   [AI Builder OCR connector details](https://learn.microsoft.com/en-us/ai-builder/prebuilt-text-recognition)
*   [Prebuilt Invoice Processing Model in AI Builder](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [Prebuilt Receipt Processing Model in AI Builder](https://learn.microsoft.com/en-us/ai-builder/prebuilt-receipt-processing)
*   [SharePoint Online Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
*   [Start and wait for an approval connector reference](https://learn.microsoft.com/en-us/connectors/approvals/#start-and-wait-for-an-approval)
