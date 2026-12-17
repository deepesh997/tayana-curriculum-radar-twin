# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 3: Build a Bulk Data Migration Engine

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 3 - Build a Bulk Data Migration Engine |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a scalable **Bulk Data Migration Engine** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by spreadsheet drops that reads thousands of worksheets rows using Excel Online pagination settings, optimizes processing speeds using in-memory array filters (Select + Filter Array) to isolate new entries from duplicate accounts without row-by-row database lookups, inserts or updates rows into SharePoint Online concurrently, and exports migration JSON metrics.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directories `/PowerAutomateWork/MigrationQueue/`, `/PowerAutomateWork/Archive/Migrations/`, and `/PowerAutomateWork/SyncLogs/`.
    *   Triggering the flow when a new Excel workbook containing table `MigrationData` is uploaded to OneDrive `/MigrationQueue`.
    *   Configuring the Excel Online action **List rows present in a table** to enable **Pagination** with a threshold limit of `5000` rows.
    *   Retrieving database primary keys in bulk using SharePoint Online `Get rows (V2)` targeting `Tbl_Employees`.
    *   Extracting database email arrays using the **Select** data operation card.
    *   Filtering Excel rows in-memory to separate inserts and updates (bypassing row-by-row SharePoint lookup calls):
        *   `InsertsArray`: Filter Excel rows where the email is NOT in the SharePoint emails array.
        *   `UpdatesArray`: Filter Excel rows where the email IS in the SharePoint emails array.
    *   Processing rows concurrently in loops using a Parallelism Concurrency Control setting of `50`.
    *   Upserting rows to `Tbl_Employees` (columns: `EmployeeID` PK, `FirstName`, `LastName`, `EmailAddress`, `Department`, `Salary`, `MigrationDate`).
    *   Moving processed files to `/PowerAutomateWork/Archive/Migrations/` and deleting them from the queue.
    *   Writing migration summaries `/PowerAutomateWork/SyncLogs/migration_report_date.json` and exception reports `/PowerAutomateWork/SyncLogs/migration_errors.txt`.
*   **Out of Scope:**
    *   Creating database staging tables or configuring SharePoint Online Integration Services (SSIS) packages directly.
    *   Performing bi-directional modifications sync (e.g. updating Excel worksheets when SharePoint Online rows change).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 2**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled to utilize SharePoint and Excel Online connectors) and OneDrive.
*   Access to an active SharePoint Online repository.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Scalable Data Ingestion | Employee spreadsheets submitted by HR vendors must be migrated to core databases in bulk without hitting API timeout limits. | High |
| **BRD-002** | In-Memory Optimization | Workflows must evaluate data duplicate statuses locally in memory to minimize SharePoint Online connection round-trips. | High |
| **BRD-003** | Structural Database Load | Ingestion writing tasks must run in parallel to complete the migration of thousands of rows within standard limits. | High |
| **BRD-004** | Operational Run Reports | Executed migrations must export JSON reports detailing success counts to keep auditors aligned. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Pagination Thresholds | Configures Excel connectors to request up to 5,000 table rows, bypassing default page caps. | High |
| **PRD-002** | In-Memory Array Splits | Extracts key columns into arrays and runs array filters to divide inserts from updates. | High |
| **PRD-003** | Parallel Loops Scaling | Accelerates write performance by executing up to 50 concurrent SharePoint writes. | High |
| **PRD-004** | Archival Routing | Coordinates copy, move, and purge lifecycles for migrated workbook sheets. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Queue Trigger | The flow shall trigger when a new Excel file is created in `/MigrationQueue/`. | High |
| **FR-002** | Bulk Row Read | The flow shall read rows from Excel table `MigrationData` with pagination threshold set to `5000`. | High |
| **FR-003** | Bulk SharePoint Pull | The flow shall query legacy table `Tbl_Employees` to retrieve all existing employee records. | High |
| **FR-004** | Keys Array Compose | The flow shall use **Select** to create an array containing only the EmailAddress strings from SharePoint. | High |
| **FR-005** | In-Memory Filtering | The flow shall filter Excel rows where email is not in SharePoint array (New) or is in SharePoint array (Duplicates). | High |
| **FR-006** | Concurrency loops | The flow shall iterate through arrays using parallel loops with concurrency controls set to `50`. | High |
| **FR-007** | Database Upserts | The loop shall call SharePoint `Insert row (V2)` for new items, or `Update row (V2)` for duplicate items. | High |
| **FR-008** | File Archiving | The system shall copy the workbook to `/Archive/Migrations/` and delete it from `/MigrationQueue/`. | High |
| **FR-009** | Migration JSON Log | The flow shall export a JSON summary report to `/SyncLogs/migration_report_date.json`. | High |
| **FR-010** | Error Capturing | If the migration crashes, the flow shall log failure details to `/SyncLogs/migration_errors.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | The flow must process and load 1,000 records in SharePoint Online within less than 5 minutes. | Flow run duration check |
| **NFR-002** | Security | SharePoint Online connection references must utilize service credentials, keeping keys private. | Connection check |

---

### 7. Technical Requirements

*   **TR-001 (Excel Source Table):** Table `MigrationData` columns: `EmployeeID` (text), `FirstName` (text), `LastName` (text), `Email` (text), `Department` (text), `Salary` (number).
*   **TR-002 (SharePoint Target Table Schema):**
    *   `Tbl_Employees`: `EmployeeID` (PK, VARCHAR), `FirstName` (VARCHAR), `LastName` (VARCHAR), `EmailAddress` (VARCHAR), `Department` (VARCHAR), `Salary` (FLOAT), `MigrationDate` (DATETIME).
*   **TR-003 (Select Mapping Formula):** Map dynamic key: `item()?['EmailAddress']`
*   **TR-004 (In-Memory Filter Conditions):**
    *   *Inserts Filter:* `@not(contains(body('Select_Emails_Array'), item()?['Email']))`
    *   *Updates Filter:* `@contains(body('Select_Emails_Array'), item()?['Email'])`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an HR Analyst, I want employee spreadsheets imported to SharePoint in bulk, so that manual record typing is eliminated. | **Given** a new Excel sheet in queue, **When** flow runs, **Then** all employee records are written to `Tbl_Employees`. | High | `FR-001`, `FR-002`, `FR-007` |
| **US-002** | As a Systems Architect, I want duplicates filtered in memory, so that our SharePoint Online repository does not experience connections overload. | **Given** a list of 1,000 Excel records, **When** Select/Filter run, **Then** only new records are isolated for inserts. | High | `FR-003`, `FR-004`, `FR-005` |
| **US-003** | As an Operations Coordinator, I want migrated workbooks archived automatically, so that the migration queue remains empty. | **Given** a successful database import run, **When** flow completes, **Then** the file is moved to `/Archive/Migrations/`. | High | `FR-008` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Bulk Pagination** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **In-Memory Filters** | `BRD-002` | `PRD-002` | `FR-003`, `FR-004`, `FR-005` | `US-002` |
| **Parallel database writes**| `BRD-003` | `PRD-003` | `FR-006`, `FR-007` | `US-001` |
| **File Archival** | `BRD-001` | `PRD-004` | `FR-008` | `US-003` |
| **Migration reports** | `BRD-004` | `PRD-004` | `FR-009`, `FR-010` | `US-003` |

---

### 10. References
*   [Excel Online (Business) Connector action guides](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)
*   [Data Operations: Select and Filter Array action details](https://learn.microsoft.com/en-us/power-automate/data-operations)
*   [SharePoint Online Insert row (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#insert-row-(v2))
*   [Configure loop settings and pagination limits](https://learn.microsoft.com/en-us/power-automate/apply-to-each#concurrency-control)
