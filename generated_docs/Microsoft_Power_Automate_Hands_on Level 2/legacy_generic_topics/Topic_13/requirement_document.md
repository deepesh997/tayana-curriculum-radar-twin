# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 13: Build an AI-Powered Document Information Extraction Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 13 - Build an AI-Powered Document Information Extraction Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and building an **AI-Powered Document Information Extraction Workflow** in Microsoft Power Automate using **AI Builder**. Trainees will develop a cloud flow that monitors a SharePoint document library for newly uploaded invoice files, invokes an **AI Builder Document Processing** model to extract structured fields (invoice number, date, vendor name, total amount, line items), validates the extracted values against business rules, applies confidence-score thresholds to flag low-confidence extractions for human review, and automatically populates a SharePoint Online list with the extracted data. A summary notification email is sent to the finance team on each successful extraction, and failed or low-confidence documents are routed to a review queue list.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating a SharePoint document library `InvoiceUploads` for incoming invoice PDFs.
    *   Pre-creating the SharePoint Online list `InvoiceRegistry` for storing extracted invoice data.
    *   Pre-creating the SharePoint Online list `DocumentReviewQueue` for flagging low-confidence or failed extractions.
    *   Using a **SharePoint – When a file is created (properties only)** trigger on the `InvoiceUploads` library.
    *   Retrieving the uploaded file content using **SharePoint – Get file content**.
    *   Invoking the **AI Builder – Extract information from documents** action using a pre-trained **Invoice Processing** model.
    *   Reading the extracted fields: `InvoiceId`, `InvoiceDate`, `VendorName`, `SubTotal`, `TotalTax`, `AmountDue`.
    *   Applying a **confidence score threshold** (≥ 0.80) using a Condition card to route high-confidence vs. low-confidence results.
    *   For high-confidence extractions: creating an item in `InvoiceRegistry` with all extracted fields.
    *   For low-confidence or failed extractions: creating a review entry in `DocumentReviewQueue`.
    *   Applying a **business rule**: `AmountDue` must be greater than `0` and `InvoiceId` must be non-empty.
    *   Sending a summary notification email to the finance team on successful extraction.
    *   Using **Configure run-after** to handle AI Builder action failures and log them to `DocumentReviewQueue`.
*   **Out of Scope:**
    *   Training a custom AI Builder document processing model (this module uses the pre-built Invoice Processing model).
    *   Optical Character Recognition (OCR) on handwritten or scanned non-digital documents.
    *   Integration with ERP systems or SAP in this module (covered by extension projects).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 12**.
*   A web browser and active internet connection.
*   An active M365 developer account with:
    *   Power Automate (Premium) license.
    *   **AI Builder** credits assigned to the environment (available in Microsoft 365 E3/E5 or as add-on).
    *   SharePoint Online access.
    *   Access to the **AI Builder** section in Power Automate.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Automated Invoice Data Capture | Finance teams spend significant time manually keying invoice data from PDFs into ERP systems. Automation eliminates this manual step. | High |
| **BRD-002** | Accuracy Confidence Gating | Extracted data with low AI confidence must not be auto-posted; it must be flagged for human review to prevent incorrect financial entries. | High |
| **BRD-003** | Business Rule Enforcement | Invoices with zero or negative amounts and missing invoice IDs must be rejected regardless of AI confidence score. | High |
| **BRD-004** | Centralized Invoice Registry | Finance requires a queryable SharePoint list of all successfully processed invoices for monthly reconciliation. | High |
| **BRD-005** | Review Queue Management | Rejected or low-confidence documents must be routed to a managed review queue visible to finance managers. | High |
| **BRD-006** | Immediate Stakeholder Notification | Finance team members must be notified by email when an invoice is successfully extracted and registered. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Document Library Trigger | Automatically starts the extraction pipeline when any invoice is uploaded — no manual initiation required. | High |
| **PRD-002** | AI Extraction Engine | Applies the pre-built Invoice Processing model to extract all key invoice fields with confidence scores. | High |
| **PRD-003** | Confidence Score Router | Routes documents to either the invoice registry (≥ 0.80) or the review queue (< 0.80) based on model confidence. | High |
| **PRD-004** | Business Rule Validator | Rejects invoices with empty invoice IDs or zero/negative amounts regardless of AI confidence. | High |
| **PRD-005** | Invoice Registry Writer | Writes validated, high-confidence invoice data to the `InvoiceRegistry` SharePoint list. | High |
| **PRD-006** | Review Queue Writer | Writes low-confidence or rule-failed invoice metadata to `DocumentReviewQueue` for human follow-up. | High |
| **PRD-007** | Finance Notification | Sends an email to the finance team upon successful invoice registration. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Document Trigger | The flow shall trigger when a new file is created in the SharePoint library `InvoiceUploads`. | High |
| **FR-002** | File Content Retrieval | The flow shall retrieve the binary file content of the uploaded document using **SharePoint – Get file content**. | High |
| **FR-003** | AI Model Invocation | The flow shall invoke the **AI Builder – Extract information from documents** action using the **Invoice Processing** model. | High |
| **FR-004** | Field Extraction | The flow shall read the following extracted fields from the AI Builder output: `InvoiceId`, `InvoiceDate`, `VendorName`, `SubTotal`, `TotalTax`, `AmountDue`. | High |
| **FR-005** | Confidence Score Check | The flow shall evaluate the overall model confidence score against a threshold of `0.80`. | High |
| **FR-006** | Business Rule Validation | The flow shall validate that `InvoiceId` is non-empty AND `AmountDue` is greater than `0`. | High |
| **FR-007** | High-Confidence Insert | If confidence ≥ 0.80 AND business rules pass, the flow shall create an item in `InvoiceRegistry`. | High |
| **FR-008** | Low-Confidence Queue | If confidence < 0.80 OR business rules fail, the flow shall create a review entry in `DocumentReviewQueue`. | High |
| **FR-009** | AI Failure Handling | If the AI Builder action fails, the flow shall create a failure entry in `DocumentReviewQueue` using **Configure run-after**. | High |
| **FR-010** | Finance Notification | On successful invoice insertion, the flow shall send an email to the finance team including invoice number, vendor, amount, and file name. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Accuracy | Only extractions with confidence ≥ 0.80 shall be auto-registered; lower scores route to human review. | Confidence threshold check |
| **NFR-002** | Performance | The full extraction and registration pipeline must complete within 2 minutes of file upload. | Run duration check |
| **NFR-003** | Auditability | Every uploaded invoice must produce either a registry entry or a review queue entry — no document is silently dropped. | Item count verification |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint Library – `InvoiceUploads`):** Standard document library; accepts PDF and image files (JPEG, PNG, TIFF).
*   **TR-002 (SharePoint List – `InvoiceRegistry`):**
    *   `Title` (Invoice Number), `InvoiceDate` (Date and Time), `VendorName` (Text), `SubTotal` (Number, currency), `TotalTax` (Number, currency), `AmountDue` (Number, currency), `ConfidenceScore` (Number, decimal), `FileName` (Text), `ProcessedTime` (Date and Time).
*   **TR-003 (SharePoint List – `DocumentReviewQueue`):**
    *   `Title` (File Name), `Reason` (Multiple lines of text), `ConfidenceScore` (Number, decimal), `UploadedTime` (Date and Time), `ReviewStatus` (Choice: Pending / Reviewed / Rejected).
*   **TR-004 (AI Builder Model):** Pre-built **Invoice Processing** model. Available from: Power Automate → AI Builder → Prebuilt models → Invoice Processing.
*   **TR-005 (Confidence Threshold Expression):**
    `greaterOrEquals(outputs('Extract_information_from_documents')?['body/responsev2/predictionOutput/invoices/0/confidence'], 0.8)`
*   **TR-006 (Business Rule Expressions):**
    *   Invoice ID not empty: `not(empty(outputs('Extract_information_from_documents')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString']))`
    *   Amount Due > 0: `greater(float(outputs('Extract_information_from_documents')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value']), 0)`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Finance Clerk, I want invoices uploaded to SharePoint automatically extracted and registered, so that I never need to manually enter invoice data into the system. | **Given** a valid PDF invoice is uploaded, **When** the flow runs, **Then** the invoice is registered in `InvoiceRegistry` within 2 minutes. | High | `FR-001`–`FR-007`, `FR-010` |
| **US-002** | As a Finance Manager, I want low-confidence or rule-failed invoices flagged in a review queue, so that I can manually verify and correct them before they are entered into our financial system. | **Given** an invoice where AI confidence < 0.80 or business rules fail, **When** the flow runs, **Then** the document appears in `DocumentReviewQueue` with the failure reason. | High | `FR-005`, `FR-006`, `FR-008` |
| **US-003** | As an IT Auditor, I want every uploaded document to produce either a registry entry or a review entry, so that no invoice is ever silently lost in the pipeline. | **Given** any uploaded file (valid, invalid, or AI error), **When** the flow runs, **Then** the document appears in exactly one of the two target lists. | High | `FR-007`, `FR-008`, `FR-009`, `NFR-003` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Document Trigger & File Retrieval** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **AI Extraction** | `BRD-001` | `PRD-002` | `FR-003`, `FR-004` | `US-001` |
| **Confidence Routing** | `BRD-002` | `PRD-003` | `FR-005` | `US-002` |
| **Business Rule Validation** | `BRD-003` | `PRD-004` | `FR-006` | `US-002` |
| **Registry Insert** | `BRD-004` | `PRD-005` | `FR-007` | `US-001`, `US-003` |
| **Review Queue** | `BRD-005` | `PRD-006` | `FR-008`, `FR-009` | `US-002`, `US-003` |
| **Finance Notification** | `BRD-006` | `PRD-007` | `FR-010` | `US-001` |

---

### 10. References
*   [AI Builder – Invoice Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [AI Builder – Extract information from documents Action](https://learn.microsoft.com/en-us/ai-builder/form-processing-model-in-flow)
*   [SharePoint – When a file is created Trigger](https://learn.microsoft.com/en-us/connectors/sharepointonline/#when-a-file-is-created-(properties-only))
*   [SharePoint – Get file content Action](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-file-content)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [AI Builder Licensing and Credits](https://learn.microsoft.com/en-us/ai-builder/administer-licensing)
