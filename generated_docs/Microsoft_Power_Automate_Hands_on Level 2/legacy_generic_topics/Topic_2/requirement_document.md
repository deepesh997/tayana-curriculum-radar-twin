# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 2: Build an Intelligent Data Validation Pipeline

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 2 - Build an Intelligent Data Validation Pipeline |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through building an automated **Intelligent Data Validation Pipeline** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by inbound CSV file uploads that parses records, runs logical validation checks (mandatory inputs, email syntax, duplicates matching, arithmetic ranges), standardizes text fields (Title case formatting, E.164 phone numbering), inserts valid records into a target SharePoint list, and outputs both batch transaction summaries and invalid logs.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating OneDrive directories `/PowerAutomateWork/IncomingLeads/`, `/PowerAutomateWork/Archive/InvalidLeads/`, and `/PowerAutomateWork/SyncLogs/`.
    *   Triggering the flow when a new CSV file is uploaded to the OneDrive `/IncomingLeads` directory.
    *   Extracting rows from the CSV text file content stream using line break split expressions.
    *   Running the loops with Concurrency Control enabled (set to `20` parallel processes).
    *   Implementing data cleaning and formatting logic:
        *   Standardizing names to Title Case (e.g. `John`).
        *   Standardizing phone numbers to E.164 template (`+1-XXX-XXX-XXXX`).
        *   Casting strings to floating-point digits (e.g. `Revenue >= 1000`).
    *   Validating email addresses (must contain `@`).
    *   Executing SharePoint Online lookups to detect duplicate rows in `Tbl_VerifiedLeads` matching the email key.
    *   Branching valid records (SharePoint Online repository insertions/updates) and invalid records (appending reasons to `/Archive/InvalidLeads/invalid_leads_log.txt`).
    *   Outputting a batch summary JSON report to `/PowerAutomateWork/SyncLogs/leads_validation_summary.json` containing run statistics.
    *   Logging pipeline crashes or SharePoint timeouts to `/PowerAutomateWork/SyncLogs/validation_pipeline_errors.txt`.
*   **Out of Scope:**
    *   Configuring complex validation rules using premium third-party lookup APIs (e.g., verifying phone carrier status).
    *   Developing machine-learning models to parse arbitrary unstructured email text inputs.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled to utilize SharePoint connectors) and OneDrive for Business.
*   Access to an active SharePoint Online repository.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Automated Lead Ingestion | Raw sales lead CSVs dropped by external vendors must be processed instantly to maximize follow-up speeds. | High |
| **BRD-002** | Structured Ingest Audits | Marketing databases must reject records missing mandatory fields or containing invalid email addresses. | High |
| **BRD-003** | Standardized Client Profile | Client names and telephone numbers must follow a uniform format to keep the sales pipeline professional. | High |
| **BRD-004** | Execution Auditing | Pipeline processing exceptions or database blockages must log to diagnostic logs for prompt review. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | CSV Text Parsing | Splits raw file text strings into mapped arrays using low-code expressions. | High |
| **PRD-002** | Multi-Factor Validation | Evaluates mandatory fields, domains, duplicates, and minimum revenue ranges. | High |
| **PRD-003** | Formatting Standardization | Applies capitalization and numeric E.164 phone numbering formats dynamically. | High |
| **PRD-004** | Batch Summary Output | Exports structured JSON report files containing run metrics. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Inbound file | The flow shall trigger when a new CSV file is uploaded to `/IncomingLeads/`. | High |
| **FR-002** | CSV parsing | The flow shall split CSV content into rows using line-break expressions, then split rows into fields. | High |
| **FR-003** | Parallel processing | The loop shall iterate through rows concurrently with a parallelism degree of `20`. | High |
| **FR-004** | Syntax Validation | The flow shall check if `LeadID`, `FirstName`, `Email`, and `Revenue` exist, and email contains `@`. | High |
| **FR-005** | Standardize Names | The flow shall format `FirstName` and `LastName` to Title Case (first letter capitalized). | High |
| **FR-006** | Standardize Phone | The flow shall format telephone numbers into standard E.164 templates: `+1-XXX-XXX-XXXX`. | High |
| **FR-007** | Duplicate Lookup | The flow shall query SharePoint list `Tbl_VerifiedLeads` to check if a duplicate record matches the email. | High |
| **FR-008** | Ingest Branch | If valid and new, insert row. If valid and duplicate, update row. | High |
| **FR-009** | Reject Branch | If validation fails, append row ID and error descriptions to `invalid_leads_log.txt`. | High |
| **FR-010** | Run Summary | The flow shall write a JSON validation report to `leads_validation_summary.json` on OneDrive. | High |
| **FR-011** | Error logs | If actions fail, write diagnostic exceptions to `validation_pipeline_errors.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Scalability | The pipeline must support processing sheets containing up to 1,000 records without timing out. | Volume test runs |
| **NFR-002** | Accuracy | Duplicate matching must check exact string matches on email columns, preventing double logs. | Duplication test runs |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint list Schema):**
    *   `Tbl_VerifiedLeads`: `LeadID` (PK, VARCHAR), `FirstName` (VARCHAR), `LastName` (VARCHAR), `EmailAddress` (VARCHAR), `PhoneNumber` (VARCHAR), `Revenue` (FLOAT), `IngestTime` (DATETIME).
*   **TR-002 (OData Duplicate Check Query):** `EmailAddress eq '<Email_From_CSV>'`
*   **TR-003 (Standardization Expressions):**
    *   *Title Case:* `concat(toUpper(substring(variables('VarName'), 0, 1)), toLower(substring(variables('VarName'), 1)))`
    *   *Revenue Cast:* `float(variables('VarRevenueString'))`
*   **TR-004 (Batch Log JSON Structure):** Keys: `BatchRunTime`, `TotalProcessedRows`, `SuccessRows`, `FailureRows`.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Marketing Executive, I want client names cleaned automatically, so that our campaign emails look professional. | **Given** a raw input name `mICHAEL`, **When** pipeline processes, **Then** it standardizes to `Michael`. | High | `FR-005` |
| **US-002** | As a Sales Director, I want duplicate records merged, so that reps do not contact the same client twice. | **Given** a client email matching an existing SharePoint record, **When** flow runs, **Then** details update instead of creating a new row. | High | `FR-007`, `FR-008` |
| **US-003** | As an Integration Engineer, I want a daily batch summary file generated, so that I can audit processing metrics. | **Given** a completed batch validation run, **When** flow ends, **Then** a JSON report is written to OneDrive. | High | `FR-010` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **CSV Parsing & Loops** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003` | `US-001` |
| **Data Standardization** | `BRD-003` | `PRD-003` | `FR-005`, `FR-006` | `US-001` |
| **Syntax & Duplicate checks** | `BRD-002` | `PRD-002` | `FR-004`, `FR-007`, `FR-008`, `FR-009` | `US-002` |
| **Batch Reports** | `BRD-002` | `PRD-004` | `FR-010` | `US-003` |
| **Error Auditing** | `BRD-004` | `PRD-004` | `FR-011` | `US-003` |

---

### 10. References
*   [OneDrive When a file is created Connector Details](https://learn.microsoft.com/en-us/connectors/onedriveforbus/#when-a-file-is-created)
*   [Data Operations: Filter Array Action Reference](https://learn.microsoft.com/en-us/power-automate/data-operations#use-the-filter-array-action)
*   [SharePoint Online connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/)
*   [Configure Run-After settings in Power Automate](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
