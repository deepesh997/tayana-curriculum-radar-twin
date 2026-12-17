# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 12: Build a Multi-Source Business Data Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 12 - Build a Multi-Source Business Data Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and building a **Multi-Source Business Data Integration Workflow** in Microsoft Power Automate. Trainees will develop a cloud flow that collects employee data from five distinct enterprise sources — **SharePoint Online**, **Microsoft Excel** (OneDrive), **Microsoft Dataverse**, **SharePoint Online**, and a **public REST API** — validates and transforms each record, consolidates all records into a unified dataset stored in a master SharePoint list, and distributes a summary report via email. The workflow demonstrates enterprise integration principles: data normalization, cross-system consolidation, validation, and reliable error handling.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating all required data sources with sample records:
        *   **SharePoint Online**: Table `Employees` with columns `EmployeeID`, `FullName`, `Department`, `JoiningDate`.
        *   **Excel** (OneDrive `/PowerAutomateWork/DataSources/employees.xlsx`): Table `EmployeeTable` with columns `EmployeeID`, `Name`, `Role`, `Location`.
        *   **Dataverse**: Table `pa_Employees` with columns `pa_EmployeeID`, `pa_Name`, `pa_Team`, `pa_StartDate`.
        *   **SharePoint Online** list `HRRecords`: Columns `Title` (Employee ID), `EmployeeName`, `Office`, `HireDate`.
        *   **REST API**: `https://jsonplaceholder.typicode.com/users` (public endpoint returning name, email, phone, and company data).
    *   Using a **Recurrence** trigger (Daily at 08:00 UTC) to schedule the integration run.
    *   Fetching records from all five sources using their respective connector actions.
    *   Validating each record set: checking that key fields (`EmployeeID` / equivalent) are non-empty.
    *   Normalizing records to a common schema: `UnifiedID`, `FullName`, `Department`, `Source`, `SyncTime`.
    *   Iterating over each source's records using **Apply to each** loops.
    *   Inserting normalized records into the master SharePoint list `UnifiedEmployeeRegistry`.
    *   Composing and sending a summary email reporting: record counts per source, total records consolidated, and any validation failures.
    *   Logging integration run metadata (source, record count, status) to the SharePoint list `IntegrationRunLog`.
    *   Implementing **Configure run-after** error handling: failed source fetches must log a warning entry and allow the flow to continue with remaining sources.
*   **Out of Scope:**
    *   Real-time streaming integration or event-driven triggers from individual source systems.
    *   Deduplication across sources (same employee ID appearing in multiple sources is treated as separate records from different origins for training clarity).
    *   On-premises SharePoint Online without a configured on-premises data gateway.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 10**.
*   A web browser and active internet connection.
*   An active M365 developer account with:
    *   Power Automate (Premium) for SharePoint Online, Dataverse, and HTTP connectors.
    *   SharePoint Online and OneDrive access.
    *   Azure SharePoint Online instance or SharePoint Online with an on-premises data gateway configured.
    *   Microsoft Dataverse environment with solution access.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Unified Employee Registry | HR and Operations require a single consolidated view of all employee data across fragmented enterprise systems. | High |
| **BRD-002** | Scheduled Automated Integration | Data consolidation must occur automatically on a daily schedule without manual exports or human intervention. | High |
| **BRD-003** | Cross-System Data Normalization | Records from different systems use different field names and formats; they must be normalized to a common schema before storage. | High |
| **BRD-004** | Source-Level Validation | Invalid or incomplete records from any individual source must be identified and logged without stopping the entire integration run. | High |
| **BRD-005** | Consolidated Audit Log | Each integration run must produce a traceable log entry per source, recording record counts and success/failure status for compliance auditing. | High |
| **BRD-006** | Summary Distribution | Business stakeholders must receive a daily summary report of the integration results via email. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Multi-Source Data Collector | Retrieves employee records from all five enterprise data sources in a single scheduled run. | High |
| **PRD-002** | Record Validator | Inspects key fields per source before processing, skipping invalid records with a logged reason. | High |
| **PRD-003** | Schema Normalizer | Transforms heterogeneous source records into a uniform structure before writing to the master registry. | High |
| **PRD-004** | Unified Registry Writer | Inserts all normalized records from all sources into a single SharePoint master list. | High |
| **PRD-005** | Integration Run Logger | Creates a per-source audit entry in the `IntegrationRunLog` list after each source is processed. | High |
| **PRD-006** | Summary Email Reporter | Sends a formatted daily email summarizing integration results to the designated stakeholder. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Scheduled Trigger | The flow shall trigger via a **Recurrence** trigger set to daily at 08:00 UTC. | High |
| **FR-002** | SharePoint Online Fetch | The flow shall execute a **Get rows (V2)** action to retrieve all rows from the SharePoint Online `Employees` table. | High |
| **FR-003** | Excel Fetch | The flow shall execute a **List rows present in a table** action to retrieve all rows from the Excel file `employees.xlsx`, table `EmployeeTable`. | High |
| **FR-004** | Dataverse Fetch | The flow shall execute a **List rows** action to retrieve all active records from the Dataverse table `pa_Employees`. | High |
| **FR-005** | SharePoint Fetch | The flow shall execute a **Get items** action to retrieve all items from the SharePoint list `HRRecords`. | High |
| **FR-006** | REST API Fetch | The flow shall execute an **HTTP GET** request to `https://jsonplaceholder.typicode.com/users` to retrieve user records. | High |
| **FR-007** | Field Validation | For each source, the flow shall validate that the primary ID field is non-empty before processing the record. | High |
| **FR-008** | Schema Normalization | The flow shall map each source's fields to the common schema: `UnifiedID`, `FullName`, `Department`, `Source`, `SyncTime`. | High |
| **FR-009** | Registry Insertion | The flow shall create one item in the `UnifiedEmployeeRegistry` SharePoint list per validated, normalized record. | High |
| **FR-010** | Run Log Entry | The flow shall create one entry in the `IntegrationRunLog` SharePoint list per source, recording: source name, record count, and status. | High |
| **FR-011** | Summary Email | The flow shall send a formatted summary email to a designated recipient listing record counts per source and total records consolidated. | High |
| **FR-012** | Error Continuity | If a source fetch action fails, the flow shall log the error and continue processing remaining sources using **Configure run-after**. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Scalability | The flow must process up to 500 records per source without timeout. | Run duration < 10 minutes |
| **NFR-002** | Reliability | A single-source failure must not prevent other sources from being processed. | Run history verification |
| **NFR-003** | Auditability | Every integration run must produce a traceable log entry per source in `IntegrationRunLog`. | List item count verification |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint List – `UnifiedEmployeeRegistry`):**
    *   `Title` (Unified ID), `FullName` (Text), `Department` (Text), `Source` (Choice: SharePoint / Excel / Dataverse / SharePoint / API), `SyncTime` (Date and Time).
*   **TR-002 (SharePoint List – `IntegrationRunLog`):**
    *   `Title` (Source Name), `RecordCount` (Number), `RunStatus` (Choice: Success / Failed / Partial), `RunTime` (Date and Time), `Notes` (Multiple lines of text).
*   **TR-003 (SharePoint Online connector):** Requires Azure SharePoint or on-premises SharePoint with gateway. Use **SharePoint Online – Get rows (V2)** action.
*   **TR-004 (Excel Connector):** File stored at `/PowerAutomateWork/DataSources/employees.xlsx` on OneDrive. Use **Excel Online (Business) – List rows present in a table**.
*   **TR-005 (Dataverse Connector):** Use **Microsoft Dataverse – List rows**, filtered to active records.
*   **TR-006 (Normalization Mapping):**

| Source | ID Field | Name Field | Department Field |
| :--- | :--- | :--- | :--- |
| SharePoint Online | `EmployeeID` | `FullName` | `Department` |
| Excel | `EmployeeID` | `Name` | `Role` |
| Dataverse | `pa_EmployeeID` | `pa_Name` | `pa_Team` |
| SharePoint | `Title` (Employee ID) | `EmployeeName` | `Office` |
| REST API | `id` | `name` | `company/name` |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an HR Director, I want all employee records from five systems consolidated into one SharePoint list daily, so that I have a single source of truth for reporting. | **Given** the daily recurrence fires, **When** all sources are reachable, **Then** records from all five sources appear in `UnifiedEmployeeRegistry` with correct Source tags. | High | `FR-001`–`FR-009` |
| **US-002** | As a Compliance Officer, I want a per-source log entry after each integration run, so that I can audit which systems contributed records and identify failures. | **Given** the integration run completes, **When** each source is processed, **Then** one `IntegrationRunLog` entry per source is created with record count and status. | High | `FR-010`, `FR-012` |
| **US-003** | As an Operations Manager, I want a daily email report summarizing the integration results, so that I can immediately identify if a source failed without logging into SharePoint. | **Given** the integration run completes, **When** the summary email is sent, **Then** the email lists record counts per source and a total consolidation count. | High | `FR-011` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Scheduled Trigger** | `BRD-002` | `PRD-001` | `FR-001` | `US-001` |
| **Multi-Source Fetch** | `BRD-001` | `PRD-001` | `FR-002`–`FR-006` | `US-001` |
| **Validation** | `BRD-004` | `PRD-002` | `FR-007` | `US-002` |
| **Normalization** | `BRD-003` | `PRD-003` | `FR-008` | `US-001` |
| **Registry Insert** | `BRD-001` | `PRD-004` | `FR-009` | `US-001` |
| **Run Log** | `BRD-005` | `PRD-005` | `FR-010` | `US-002` |
| **Summary Email** | `BRD-006` | `PRD-006` | `FR-011` | `US-003` |
| **Error Continuity** | `BRD-004` | `PRD-002` | `FR-012` | `US-002` |

---

### 10. References
*   [SharePoint Online connector – Get rows (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Excel Online (Business) – List rows present in a table](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/#list-rows-present-in-a-table)
*   [Microsoft Dataverse – List rows](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#list-rows)
*   [SharePoint – Get items Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-items)
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
