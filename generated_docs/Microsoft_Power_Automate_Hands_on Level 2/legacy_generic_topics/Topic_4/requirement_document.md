# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 4: Build a Product Catalog Synchronization Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 4 - Build a Product Catalog Synchronization Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through building a multi-system **Product Catalog Synchronization Workflow** in Power Automate. Trainees will develop a solution-aware scheduled cloud flow that tracks execution cycles via OneDrive timestamp files, queries changed records from an ERP database, validates data consistency against an operational SharePoint inventory table and an e-commerce REST API (POST/PUT methods), updates endpoints, and saves synchronization logs.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directories `/PowerAutomateWork/CatalogSync/` and `/PowerAutomateWork/SyncLogs/`.
    *   Triggering the workflow using a hourly **Recurrence** timer trigger.
    *   Reading/writing sync states to `/PowerAutomateWork/CatalogSync/last_catalog_sync.txt`.
    *   Querying ERP database table `Tbl_ERP_Products` for rows where `LastModified` is greater than the sync state timestamp.
    *   Iterating changed products concurrently using a loop parallelism control set to `20`.
    *   Checking product catalog consistency:
        *   Looking up operational database table `Tbl_CatalogInventory` by SKU.
        *   Executing HTTP GET requests targeting e-commerce REST API.
    *   Routing updates based on consistency checks:
        *   SharePoint: Call `Insert row (V2)` if missing in operational database; else call `Update row (V2)`.
        *   API: Call HTTP POST if missing in storefront; else call HTTP PUT.
    *   Overwriting OneDrive `/last_catalog_sync.txt` with current execution timestamp on success.
    *   Logging integration failures and connection timeouts to `/PowerAutomateWork/SyncLogs/catalog_sync_errors.txt` using configure run-after rules.
*   **Out of Scope:**
    *   Setting up active real-time transactional replication (e.g. database mirroring) on ERP servers directly.
    *   Developing custom front-end inventory dashboard components.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 3**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled for SharePoint and HTTP connectors) and OneDrive.
*   Access to an active SharePoint Online repository.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Multi-System Consistency | Product price and stock updates inside ERP systems must update storefront databases and listings, preventing client purchase drops. | High |
| **BRD-002** | Delta Reconciliation | Workflows must evaluate only modified items (using timestamp state logs) to conserve API resource limits. | High |
| **BRD-003** | Parallel Synchronization | Ingestion updates must run concurrently to support high product catalog volume modifications. | High |
| **BRD-004** | Error Rollback Visibility | Catalog updates failures or database locking outages must write log trace warnings for quick troubleshooting. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Timestamp State Engine | Reads and saves execution cycles to local OneDrive files to coordinate delta sweeps. | High |
| **PRD-002** | operational DB Upsert | Inserts missing inventory rows or updates pricing/stock records dynamically. | High |
| **PRD-003** | REST Catalog Client | Connects to external e-commerce REST endpoints to synchronize product listings. | High |
| **PRD-004** | Run-After Catch Routing | Catches database query locks and writes error trace lines. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Scheduled Timer | The flow shall run hourly using a Recurrence timer trigger. | High |
| **FR-002** | Read State File | The flow shall read the last synchronization time from `/last_catalog_sync.txt`. | High |
| **FR-003** | ERP Delta Query | The flow shall query table `Tbl_ERP_Products` for rows where `LastModified > LastSyncTime`. | High |
| **FR-004** | Concurrency loops | The flow shall iterate through changed items in a loop with concurrency set to `20`. | High |
| **FR-005** | SharePoint Inventory check | The flow shall check if the product exists in `Tbl_CatalogInventory` matching SKU. | High |
| **FR-006** | API Catalog check | The flow shall check if the product exists in e-commerce storefront database via GET request. | High |
| **FR-007** | SharePoint Catalog Upsert | If SKU is new, execute SharePoint Insert row. If SKU exists, execute SharePoint Update row. | High |
| **FR-008** | API Catalog Sync | If SKU is new, execute HTTP POST. If SKU exists, execute HTTP PUT. | High |
| **FR-009** | Save State File | The flow shall overwrite `/last_catalog_sync.txt` with the current run time on success. | High |
| **FR-010** | Error Log append | If sync actions fail, append diagnostic stack traces to `catalog_sync_errors.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Reliability | Data changes must load successfully to both database and API endpoints or write failure alerts. | Row audits check |
| **NFR-002** | Efficiency | Delta filters must check modified row dates, reducing API requests. | Execution logs check |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint ERP Table Schema):**
    *   `Tbl_ERP_Products`: `SKU` (PK, VARCHAR), `Title` (VARCHAR), `Price` (FLOAT), `StockLevel` (INT), `LastModified` (DATETIME).
*   **TR-002 (SharePoint Operational Table Schema):**
    *   `Tbl_CatalogInventory`: `SKU` (PK, VARCHAR), `Price` (FLOAT), `StockLevel` (INT), `IngestTime` (DATETIME).
*   **TR-003 (OData ERP Query Filter):** `LastModified gt '@{body('Read_Last_Sync_Time')}'`
*   **TR-004 (REST Storefront Endpoints):**
    *   *GET Product:* `https://jsonplaceholder.typicode.com/posts/@{item()?['SKU']}`
    *   *POST Create:* `https://jsonplaceholder.typicode.com/posts`
    *   *PUT Update:* `https://jsonplaceholder.typicode.com/posts/@{item()?['SKU']}`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Catalog Manager, I want new ERP items synced to our website automatically, so that clients can purchase them instantly. | **Given** a new product added to ERP table, **When** scheduled flow executes, **Then** it updates operational databases and HTTP REST APIs. | High | `FR-001`, `FR-003`, `FR-007`, `FR-008` |
| **US-002** | As an Inventory Control Specialist, I want stock levels updated without full catalog reloads, so that storefront counts remain accurate. | **Given** modified ERP stock levels, **When** delta checks run, **Then** only changed SKUs update targets. | High | `FR-002`, `FR-003`, `FR-005` |
| **US-003** | As an Integration Admin, I want run failures logged, so that we can isolate database connection lockouts. | **Given** a failed catalog sync run, **When** action fails, **Then** error summaries write to `catalog_sync_errors.txt`. | High | `FR-010` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Delta State sweeps** | `BRD-002` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-009` | `US-002` |
| **Consistency lookups** | `BRD-001` | `PRD-002`, `PRD-003` | `FR-004`, `FR-005`, `FR-006` | `US-001` |
| **Replication writes**  | `BRD-001`, `BRD-003` | `PRD-002`, `PRD-003` | `FR-007`, `FR-008` | `US-001` |
| **Outage logging** | `BRD-004` | `PRD-004` | `FR-010` | `US-003` |

---

### 10. References
*   [Recurrence Trigger in Power Automate](https://learn.microsoft.com/en-us/power-automate/recurrence-trigger)
*   [SharePoint Online Get rows (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [HTTP REST Web Connector Reference](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
