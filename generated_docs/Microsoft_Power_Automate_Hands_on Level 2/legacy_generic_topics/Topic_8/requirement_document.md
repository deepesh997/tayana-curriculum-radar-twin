# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 8: Build a Scalable File Processing Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 8 - Build a Scalable File Processing Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and building a **Scalable File Processing Workflow** in Power Automate. Trainees will develop a solution-aware cloud flow that triggers on OneDrive uploads, extracts dynamic file metadata (identifying extensions and sizes), validates file bounds (size between 10KB and 5MB, format check), categorizes files into appropriate storage folders, logs metadata records to a SharePoint registry, alerts stakeholders, and records failure exceptions.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directories `/PowerAutomateWork/IncomingUploads/`, `/PowerAutomateWork/Archive/DataSheets/`, `/PowerAutomateWork/Archive/Reports/`, `/PowerAutomateWork/Archive/Texts/`, `/PowerAutomateWork/Archive/Corrupt/`, and `/PowerAutomateWork/SyncLogs/`.
    *   Triggering the flow when a new file is created in `/PowerAutomateWork/IncomingUploads/`.
    *   Extracting file properties (Size, Name, Path).
    *   Implementing size validation: rejecting files smaller than `10000` bytes (10KB) or larger than `5000000` bytes (5MB).
    *   Extracting file extension using low-code expressions:
        `last(split(triggerBody()?['Name'], '.'))`
    *   Routing file archiving directories based on extensions using a **Switch** control card:
        *   `xlsx` -> Set Category = `'Data'`, move to `/Archive/DataSheets/`.
        *   `pdf` -> Set Category = `'Reports'`, move to `/Archive/Reports/`.
        *   `txt`/`docx` -> Set Category = `'Documents'`, move to `/Archive/Texts/`.
        *   Default (unsupported) -> Set Category = `'Invalid'`, move to `/Archive/Corrupt/`.
    *   Logging file catalog metadata to SharePoint Online list `DocumentRegistry`.
    *   Mailing execution status alerts (V2) containing file size and storage details to the uploader.
    *   Logging pipeline failures to `/PowerAutomateWork/SyncLogs/processing_errors.txt` using configure run-after rules.
*   **Out of Scope:**
    *   Developing custom virus-scanning integrations or scanning file payloads for malicious code.
    *   Setting up active synchronizations to third-party non-Microsoft cloud storage (e.g. Google Drive or Box).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 7**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled), SharePoint Online, and OneDrive.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Standardized File Sorting | Inbound documents uploaded by vendors must sort dynamically to prevent directory clutter. | High |
| **BRD-002** | File Safety Filters | Files must fit standard size parameters (10KB to 5MB) to prevent database resource overflows. | High |
| **BRD-003** | Centralized Registry | Core applications require a single queryable list log of all ingested document metadata records. | High |
| **BRD-004** | Stakeholder Updates | Uploaders must receive instant confirmations or rejection alerts to coordinate file adjustments. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Multi-Factor Validator | Audits file names and byte sizes before routing files to downstream storage targets. | High |
| **PRD-002** | Switch Extension Router | Sorts files dynamically into subfolders based on extension tags. | High |
| **PRD-003** | Registry Catalog Card | Logs file names, paths, and size values to SharePoint databases. | High |
| **PRD-004** | Conditional Mail Client | Sends successful ingestion emails or rejection warning alerts. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Folder Listener | The flow shall trigger when a new file is uploaded to `/IncomingUploads/`. | High |
| **FR-002** | Size check | The flow shall validate file size is between `10000` bytes and `5000000` bytes. | High |
| **FR-003** | Extension Extract | The flow shall isolate the file extension substring using name split expressions. | High |
| **FR-004** | Allowed check | The flow shall check if the extracted extension is in the allowed list: `pdf`, `txt`, `docx`, `xlsx`. | High |
| **FR-005** | Category Switch | The flow shall route processing paths using a Switch card evaluating extensions. | High |
| **FR-006** | File Movement | The flow shall move files to folder paths `/Archive/[Category]/`. | High |
| **FR-007** | List Catalogue | The flow shall record file parameters to SharePoint list `DocumentRegistry`. | High |
| **FR-008** | Success email | The flow shall send a confirmation email containing catalog parameters to the uploader. | High |
| **FR-009** | Rejection email | If size or format checks fail, the flow shall send a rejection email detailing the failure reason. | High |
| **FR-010** | Failure Log | If any flow step fails, write exceptions alerts to `processing_errors.txt` on OneDrive. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Scalability | The pipeline must support concurrent file uploads, handling up to 100 uploads simultaneously. | Concurrent run check |
| **NFR-002** | Performance | File validation and folder movements must complete within less than 30 seconds of upload. | Run duration check |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint List Schema):**
    *   `DocumentRegistry`: `Title` (File Name), `FileSize` (Number, bytes), `Category` (Text), `StoragePath` (Text), `UploadedBy` (Text), `UploadTime` (Date).
*   **TR-002 (Extension Extraction Formula):** `last(split(triggerBody()?['Name'], '.'))`
*   **TR-003 (Size Validation Formula):** `and(greaterOrEquals(triggerBody()?['Size'], 10000), lessOrEquals(triggerBody()?['Size'], 5000000))`
*   **TR-004 (Email Templates):**
    *   *Success Subject:* `File Processed Successfully - [File Name]`
    *   *Failure Subject:* `File Processing Rejected - [File Name]`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Financial Auditor, I want uploaded PDF reports cataloged in the reports registry automatically, so that they are indexed. | **Given** a new PDF report in queue, **When** flow runs, **Then** it moves to `/Archive/Reports/` and logs to SharePoint. | High | `FR-001`, `FR-005`, `FR-006`, `FR-007` |
| **US-002** | As an Employee, I want to receive an email if my document is rejected due to size, so that I can compress the file. | **Given** an uploaded file larger than 5MB, **When** size check fails, **Then** a rejection email is sent. | High | `FR-002`, `FR-009` |
| **US-003** | As an Admin, I want transactional flow outages logged, so that we can audit SharePoint lockouts. | **Given** an integration database timeout, **When** actions fail, **Then** error logs write to OneDrive. | High | `FR-010` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Trigger & Size checks** | `BRD-002` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-002` |
| **Extension switch routing**| `BRD-001` | `PRD-002` | `FR-005`, `FR-006` | `US-001` |
| **SharePoint List Logging** | `BRD-003` | `PRD-003` | `FR-007` | `US-001` |
| **Email Alerts** | `BRD-004` | `PRD-004` | `FR-008`, `FR-009` | `US-002` |
| **Failure tracking** | `BRD-004` | `PRD-004` | `FR-010` | `US-003` |

---

### 10. References
*   [OneDrive When a file is created Connector Reference](https://learn.microsoft.com/en-us/connectors/onedriveforbus/#when-a-file-is-created)
*   [SharePoint Online Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
*   [Send an email (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/office365/#send-an-email-(v2))
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
