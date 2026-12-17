# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 6: Build a Multi-API Data Aggregation Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 6 - Build a Multi-API Data Aggregation Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through building a **Multi-API Data Aggregation Workflow** in Power Automate. Trainees will develop a solution-aware instant cloud flow triggered by a Customer ID parameter that fetches records from three separate REST API endpoints (Profile, Activity, and Tasks), parses schemas, filters arrays in memory to evaluate completion rates, compiles a unified JSON dataset, logs records to SharePoint Online, and saves results in OneDrive.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directories `/PowerAutomateWork/ConsolidatedData/` and `/PowerAutomateWork/SyncLogs/`.
    *   Triggering the flow manually using an **Instant Cloud Flow** trigger with input parameter `CustomerID` (Integer).
    *   Querying three separate mock REST API endpoints using the **HTTP** connector card:
        *   Profile: `GET https://jsonplaceholder.typicode.com/users/{CustomerID}`
        *   Activity: `GET https://jsonplaceholder.typicode.com/posts?userId={CustomerID}`
        *   Tasks: `GET https://jsonplaceholder.typicode.com/todos?userId={CustomerID}`
    *   Executing **Parse JSON** operations to extract properties from all three REST responses.
    *   Filtering Tasks array in-memory using **Filter Array** to calculate Completed and Outstanding counts.
    *   Mapping Activity arrays using **Select** to create a flat list of ticket titles.
    *   Calculating metrics using expressions:
        *   Completed task counts: `length(body('Filter_Completed_Tasks'))`
        *   Completion percentage rate: `mul(div(CompletedCount, TotalCount), 100)`.
    *   Composing a unified JSON catalog object combining profile parameters, activity lists, and task calculations.
    *   Writing the consolidated JSON file to `/PowerAutomateWork/ConsolidatedData/customer_health_summary_{id}.json`.
    *   Inserting summary rows into SharePoint Online table `Tbl_CustomerMetrics` containing aggregate data.
    *   Logging failed API runs and timeouts to `/PowerAutomateWork/SyncLogs/aggregation_errors.txt` using configure run-after rules.
*   **Out of Scope:**
    *   Configuring complex bidirectional write-back updates to all source REST APIs (e.g. updating task status fields inside jsonplaceholder).
    *   Developing custom front-end reporting dashboards (e.g. Power BI charts configuration).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 5**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled to utilize HTTP and SharePoint connectors) and OneDrive.
*   Access to an active SharePoint Online repository.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Unified Customer Health | Account managers require a single consolidated dashboard containing customer profiles, support tickets, and task statuses to evaluate client health. | High |
| **BRD-002** | Real-Time Data Ingestion | Aggregation workflows must query multiple live APIs on-demand to fetch the latest metrics, preventing out-of-sync profiles. | High |
| **BRD-003** | Calculated Analytics | Workflows must evaluate task progress rates dynamically to flag accounts with dropping activity rates. | High |
| **BRD-004** | Outage Auditing | Pipeline timeouts or API connection outages must write log trace warnings for quick troubleshooting. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Multi-Endpoint Client | Integrates three separate HTTP REST query cards within a single event run. | High |
| **PRD-002** | In-Memory Transformers | Filters arrays and extracts keys locally to speed up execution. | High |
| **PRD-003** | Unified Dataset Composer | Compiles a single JSON file combining parameters from three platforms. | High |
| **PRD-004** | Relational Logger | Saves key metrics to database tables to support downstream BI tools. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Trigger ID | The flow shall trigger manually, accepting `CustomerID` as input. | High |
| **FR-002** | API Queries | The flow shall execute HTTP GET requests targeting three endpoints (Profile, Activity, Tasks). | High |
| **FR-003** | JSON Parsing | The flow shall execute Parse JSON actions on all HTTP response bodies using schemas. | High |
| **FR-004** | Task Filter | The flow shall filter Tasks array where `completed eq true` to calculate count. | High |
| **FR-005** | Select Titles | The flow shall extract `title` properties from Posts array into a flat string array. | High |
| **FR-006** | Math metrics | The flow shall compute completion rates using math functions (`div`, `mul`, `length`). | High |
| **FR-007** | JSON Compose | The flow shall compile a unified JSON object combining customer details, posts, and task rate metrics. | High |
| **FR-008** | OneDrive Save | The flow shall write the unified JSON file to `/ConsolidatedData/` named with CustomerID. | High |
| **FR-009** | SharePoint Ingest | The flow shall insert summary rows to database table `Tbl_CustomerMetrics`. | High |
| **FR-010** | Error logger | If runs fail, append dynamic exception logs to `aggregation_errors.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Scalability | The pipeline must parse JSON arrays containing up to 200 objects without hitting memory caps. | Volume test runs |
| **NFR-002** | Integrity | SharePoint inserts must execute completely or write failure logs, avoiding half-logged runs. | Database check |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint list Schema):**
    *   `Tbl_CustomerMetrics`: `CustomerID` (PK, INT), `FullName` (VARCHAR), `EmailAddress` (VARCHAR), `TotalTickets` (INT), `CompletionRate` (VARCHAR), `LogTime` (DATETIME).
*   **TR-002 (OData Filter & HTTP URIs):**
    *   Profile: `https://jsonplaceholder.typicode.com/users/@{triggerBody()?['number']}`
    *   Activity: `https://jsonplaceholder.typicode.com/posts?userId=@{triggerBody()?['number']}`
    *   Tasks: `https://jsonplaceholder.typicode.com/todos?userId=@{triggerBody()?['number']}`
*   **TR-003 (Task Filter Condition):** `@equals(item()?['completed'], true)`
*   **TR-004 (Completion Rate Formula):**
    `mul(div(float(length(body('Filter_Completed_Tasks'))), float(length(body('Parse_Tasks')))), 100)`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an Account Manager, I want a single client profile file compiling support tickets and completed tasks, so that I can prepare for review calls. | **Given** a manual trigger ID, **When** flow runs, **Then** a consolidated JSON is saved on OneDrive. | High | `FR-001`, `FR-002`, `FR-007`, `FR-008` |
| **US-002** | As an Executive, I want customer completion rates logged in SharePoint, so that we can track dropouts on dashboard charts. | **Given** completed flow runs, **When** metrics are computed, **Then** details insert to `Tbl_CustomerMetrics`. | High | `FR-006`, `FR-009` |
| **US-003** | As an Administrator, I want failed endpoint queries logged, so that we can isolate API connection timeouts. | **Given** a failed HTTP endpoint query, **When** flow catches failure, **Then** error summaries write to OneDrive logs. | High | `FR-010` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **API Endpoints Queries** | `BRD-001`, `BRD-002` | `PRD-001` | `FR-001`, `FR-002`, `FR-003` | `US-001` |
| **Data Transform & Calculations** | `BRD-003` | `PRD-002` | `FR-004`, `FR-005`, `FR-006` | `US-002` |
| **Unified compilation & Load** | `BRD-001` | `PRD-003`, `PRD-004` | `FR-007`, `FR-008`, `FR-009` | `US-001`, `US-002` |
| **Exceptions handling** | `BRD-004` | `PRD-004` | `FR-010` | `US-003` |

---

### 10. References
*   [HTTP Connector Reference Details](https://learn.microsoft.com/en-us/connectors/http/)
*   [SharePoint Online Insert row (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#insert-row-(v2))
*   [Data Operations: Parse JSON, Select, Filter actions](https://learn.microsoft.com/en-us/power-automate/data-operations)
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
