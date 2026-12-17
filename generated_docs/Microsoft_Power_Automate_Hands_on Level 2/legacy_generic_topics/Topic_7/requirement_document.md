# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 7: Build a Database Synchronization Engine

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 7 - Build a Database Synchronization Engine |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and building a bidirectional **Database Synchronization Engine** in Power Automate. Trainees will develop a solution-aware package containing two synchronized flows (Flow A: Dataverse-to-SharePoint; Flow B: SharePoint-to-Dataverse). Trainees will configure infinite loop prevention gates using source tracking flags, implement timestamp-based conflict resolutions (last-write-wins), execute multi-system updates, and route exception logs.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive folder `/PowerAutomateWork/SyncLogs/` to capture pipeline warnings.
    *   Deploying a Microsoft Dataverse custom table `crxxx_ProductCatalog` and a SharePoint Online table `ProductCatalog_MasterList` to hold item SKUs.
    *   Developing two synchronized cloud flows within a solution container:
        *   **Flow A (Dataverse to SharePoint):** Triggers on Dataverse row added or modified.
        *   **Flow B (SharePoint to Dataverse):** Triggers on scheduled recurrence intervals (5 minutes).
    *   Configuring loop prevention logic:
        *   Row fields `crxxx_syncsource` (Dataverse) and `SyncSource` (SharePoint) track the system that wrote the change.
        *   Flow A terminates immediately if `crxxx_syncsource eq 'SharePoint'`.
        *   Flow B filters out SharePoint records where `SyncSource eq 'Dataverse'`.
    *   Establishing conflict resolution criteria: if both records show modification flags, the workflow compares edit timestamps (`LastModified` vs. `crxxx_lastsynctime`). The most recent timestamp wins, overwriting the older record.
    *   Logging exceptions to `/PowerAutomateWork/SyncLogs/bidirectional_errors.txt` using configure run-after rules.
*   **Out of Scope:**
    *   Setting up bi-directional multi-master database replication at the physical network layer (e.g. database mirroring configs).
    *   Synchronizing relational schema changes (e.g. automatically adding columns to SharePoint when added to Dataverse).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 6**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled), Microsoft Dataverse, and OneDrive.
*   Access to an active SharePoint Online repository.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Bidirectional Data Sync | Product catalogs modified in either CRM (Dataverse) or the operational inventory (SharePoint Online) must sync across systems to keep catalogs updated. | High |
| **BRD-002** | Circular Loop Prevention | The sync engine must intercept echo writes to prevent infinite loops from draining API connector allowances. | High |
| **BRD-003** | Conflict Resolution | If records change in both environments concurrently, the system must apply timestamp comparisons to determine the winning state. | High |
| **BRD-004** | Outage Logging Visibility | Connection drops or database query blocks must write log summaries to diagnostics files. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Dual-Flow Solution | Coordinates Dataverse event triggers and scheduled SharePoint sweeps within a solution container. | High |
| **PRD-002** | Loop Prevention Gates | Uses source-origin flags to check and bypass echo trigger loops. | High |
| **PRD-003** | Timestamp Evaluator | Compares record edit dates to overwrite stale parameters. | High |
| **PRD-004** | Transactional rollbacks | Updates sync flags and logs errors upon connector failures. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Dataverse Trigger | Flow A shall trigger when a row in `crxxx_ProductCatalog` is added or modified. | High |
| **FR-002** | Flow A Loop Gate | Flow A shall terminate if `crxxx_syncsource` equals `'SharePoint'`. | High |
| **FR-003** | Flow A SharePoint check | Flow A shall search SharePoint list `ProductCatalog_MasterList` for matching Customer IDs. | High |
| **FR-004** | Flow A Ingestion | If new, call SharePoint Insert. If existing, call SharePoint Update. Set `SyncSource` to `'Dataverse'`. | High |
| **FR-005** | SharePoint scheduled sweep| Flow B shall run on a Recurrence timer every 5 minutes. | High |
| **FR-006** | Flow B Loop Gate | Flow B shall query SharePoint Online table excluding rows where `SyncSource` equals `'Dataverse'`. | High |
| **FR-007** | Flow B Ingestion | Flow B shall search Dataverse, call Insert/Update, and set `crxxx_syncsource` to `'SharePoint'`. | High |
| **FR-008** | Conflict check | If conflict exists, compare LastModified timestamps; write winning values to targets. | High |
| **FR-009** | Error rollbacks | If runs fail, append dynamic exception logs to `bidirectional_errors.txt` on OneDrive. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Consistency | Updates must propagate completely to target systems or write rollback errors, preventing half-syncs. | Audit checks |
| **NFR-002** | Efficiency | Loop prevention check logic must execute within 2 seconds of flow trigger to preserve capacity. | Flow duration check |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Table Columns):**
    *   Entity: `crxxx_ProductCatalog`
    *   Columns: `crxxx_productid` (PK, text), `crxxx_name` (text), `crxxx_price` (number), `crxxx_syncsource` (text), `crxxx_lastsynctime` (datetime).
*   **TR-002 (SharePoint list Schema):**
    *   `ProductCatalog_MasterList`: `ProductID` (PK, VARCHAR), `ProductName` (VARCHAR), `Price` (FLOAT), `SyncSource` (VARCHAR), `LastModified` (DATETIME).
*   **TR-003 (Loop Bypass Conditions):**
    *   *Flow A Condition:* `@not(equals(triggerBody()?['crxxx_syncsource'], 'SharePoint'))`
    *   *Flow B OData Filter:* `SyncSource ne 'Dataverse'`
*   **TR-004 (Conflict Evaluation Formula):**
    `formatDateTime(item()?['LastModified'], 'yyyy-MM-ddTHH:mm:ssZ') gt formatDateTime(outputs('QueryDataverse')?['crxxx_lastsynctime'], 'yyyy-MM-ddTHH:mm:ssZ')`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Catalog Admin, I want edits in either Dataverse or SharePoint Online synchronized automatically, so that both systems stay in sync. | **Given** an edit in Dataverse or SharePoint, **When** flows execute, **Then** parameters match. | High | `FR-001`, `FR-004`, `FR-005`, `FR-007` |
| **US-002** | As a System Admin, I want echo loops prevented, so that our connector allowances are not exhausted by infinite loops. | **Given** a row synced from SharePoint to Dataverse, **When** Dataverse trigger runs, **Then** Flow A terminates. | High | `FR-002`, `FR-006` |
| **US-003** | As an Operations Coordinator, I want conflicting edits resolved by timestamps, so that the latest data wins. | **Given** simultaneous edits in both databases, **When** flow runs, **Then** the record with the latest timestamp is written. | High | `FR-008` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Bidirectional Sync triggers** | `BRD-001` | `PRD-001` | `FR-001`, `FR-005` | `US-001` |
| **Loop Prevention gates** | `BRD-002` | `PRD-002` | `FR-002`, `FR-003`, `FR-006` | `US-002` |
| **Conflict Resolution checks** | `BRD-003` | `PRD-003` | `FR-008` | `US-003` |
| **Relational Ingest writes** | `BRD-001` | `PRD-003` | `FR-004`, `FR-007` | `US-001` |
| **Transaction rollbacks** | `BRD-004` | `PRD-004` | `FR-009` | `US-003` |

---

### 10. References
*   [Microsoft Dataverse Connector Triggers](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/)
*   [SharePoint Online connector OData Filter Options Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/)
*   [Recurrence Timer Triggers in Power Automate](https://learn.microsoft.com/en-us/power-automate/recurrence-trigger)
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
