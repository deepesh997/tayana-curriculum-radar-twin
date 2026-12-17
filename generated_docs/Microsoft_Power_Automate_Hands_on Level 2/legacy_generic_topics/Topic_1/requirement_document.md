# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 1: Build a Multi-System Customer Data Synchronization Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 1 - Build a Multi-System Customer Data Synchronization Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through building an enterprise-grade **Multi-System Customer Data Synchronization Workflow** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by Microsoft Dataverse data operations (adds, updates, deletes) that synchronizes customer records across Dataverse, a legacy SharePoint Online repository, and an external REST Billing API, configuring field mappings, matching keys, resolving sync conflicts, and handling exception status rollbacks.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive folder `/PowerAutomateWork/SyncLogs/` to log pipeline transaction errors.
    *   Triggering the flow dynamically on Dataverse trigger **When a row is added, modified or deleted** (Scope: Organization, Table: `crxxx_CustomerInfo`).
    *   Parsing and routing workflow execution paths based on the dynamic operation type (`Create`, `Update`, `Delete`) using a Switch card.
    *   Creating a SharePoint Online table named `CustomerMasterList` containing: `CustomerID` (PK), `FullName`, `EmailAddress`, and `SyncTime`.
    *   Integrating HTTP GET, POST, PUT, and DELETE requests targeting a mock billing API endpoint.
    *   Executing existence lookups to determine inserts/updates (upserts) or deletes across target engines.
    *   Setting conflict resolution rules: treating Dataverse as the master source of truth and overwriting out-of-sync target entries.
    *   Updating Dataverse row state choices `crxxx_syncstate` to `Synced` on transaction success.
    *   Catching connection failures, reverting Dataverse statuses to `OutOfSync`, and logging stack traces to `/PowerAutomateWork/SyncLogs/multi_sync_errors.txt` using configure run-after settings.
*   **Out of Scope:**
    *   Configuring complex master-master bi-directional conflict resolutions (e.g., merging conflicting fields from both engines simultaneously).
    *   Setting up active CDC (Change-Data-Capture) tracking on legacy database servers directly.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium license enabled to utilize Dataverse, SharePoint Online, and HTTP connectors), Microsoft Dataverse database provisioned, and OneDrive for Business.
*   Credentials and access to an active SharePoint Online repository.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Cross-Platform Data Sync | Customer accounts updated inside the main Dataverse portal must propagate to legacy SharePoint ledgers and billing APIs automatically. | High |
| **BRD-002** | Synchronization Consistency | Record updates must overwrite out-of-sync fields without creating duplicate customer accounts across databases. | High |
| **BRD-003** | Deletion Propagation | Purging customers from the CRM database must delete records from target databases to ensure GDPR compliance. | High |
| **BRD-004** | Error Logging Visibility | Integration dropouts or database blockages must toggle client flags to 'OutOfSync' and write log alerts. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Multi-System Integrator | Automates three distinct engines (Dataverse, SharePoint Online, HTTP API) within a single event loop. | High |
| **PRD-002** | Message-Type Routing | Switch logic branches paths depending on the triggering action (Create vs. Update vs. Delete). | High |
| **PRD-003** | Master Override Engine | Overwrites downstream data differences in favor of the trigger's parameters. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Dataverse Trigger | The flow shall trigger when a row in `crxxx_CustomerInfo` is added, modified, or deleted. | High |
| **FR-002** | Operation Switch | The flow shall branch based on trigger message outputs: `Create`, `Update`, or `Delete`. | High |
| **FR-003** | SharePoint Lookup check | For Create/Update, the system shall search SharePoint `CustomerMasterList` for matching Customer IDs. | High |
| **FR-004** | REST Lookup check | For Create/Update, the flow shall query the billing API GET endpoint for matching records. | High |
| **FR-005** | SharePoint Ingestion | If new, call SharePoint `Insert row (V2)`. If existing, call `Update row (V2)`. | High |
| **FR-006** | REST Ingestion | If new, call HTTP POST. If existing, call HTTP PUT. | High |
| **FR-007** | Target Deletions | For Delete, the system shall call SharePoint `Delete row (V2)` and HTTP DELETE. | High |
| **FR-008** | Success Feedback | Upon successful sync completion, the flow shall set Dataverse `crxxx_syncstate` choice to `Synced`. | High |
| **FR-009** | Outage Rollbacks | If the pipeline fails, the flow shall set Dataverse status to `OutOfSync` and write logs to OneDrive. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Integrity | Data updates must execute completely across SharePoint and APIs, avoiding half-synchronized states. | Row count audits |
| **NFR-002** | Recovery | SharePoint actions must configure exponential retry settings to prevent transaction crashes during locks. | Retry configuration check |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Table & Choices):**
    *   Entity name: `crxxx_CustomerInfo`
    *   Columns: `crxxx_customerid` (PK, text), `crxxx_fullname` (text), `crxxx_email` (text), and `crxxx_syncstate` (Choice: `Synced`, `Pending`, `OutOfSync`).
*   **TR-002 (SharePoint list Schema):**
    *   Table `CustomerMasterList`: `CustomerID` (PK, VARCHAR), `FullName` (VARCHAR), `EmailAddress` (VARCHAR), `SyncTime` (DATETIME).
*   **TR-003 (REST API Operations):**
    *   GET/PUT/DELETE base URL: `https://jsonplaceholder.typicode.com/users/@{triggerBody()?['crxxx_customerid']}`
    *   POST endpoint URL: `https://jsonplaceholder.typicode.com/users`
*   **TR-004 (OData SharePoint Filter):** `CustomerID eq '@{triggerBody()?['crxxx_customerid']}'`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a CRM Administrator, I want new and updated Dataverse accounts automatically saved in the SharePoint billing system, so that invoices issue correctly. | **Given** a new or modified customer row, **When** the flow triggers, **Then** SharePoint Online inserts or updates the record. | High | `FR-001`, `FR-002`, `FR-003`, `FR-005` |
| **US-002** | As an Account Manager, I want deleted clients purged across systems, so that billing calls stop. | **Given** a customer deleted in CRM, **When** flow runs, **Then** target rows are deleted in SharePoint and APIs. | High | `FR-001`, `FR-002`, `FR-007` |
| **US-003** | As an Operations Engineer, I want failed sync runs flagged, so that we can review connection dropouts. | **Given** an integration API timeout, **When** actions fail, **Then** CRM status sets to `OutOfSync` and logs write to OneDrive. | High | `FR-008`, `FR-009` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Dataverse Integration** | `BRD-001` | `PRD-001` | `FR-001`, `FR-008` | `US-001` |
| **Replication branching**  | `BRD-001` | `PRD-002` | `FR-002` | `US-001`, `US-002` |
| **SharePoint & API Sync Upsert**  | `BRD-002` | `PRD-003` | `FR-003`, `FR-004`, `FR-005`, `FR-006` | `US-001` |
| **Replicate Deletes**      | `BRD-003` | `PRD-003` | `FR-007` | `US-002` |
| **Sync Failures Tracking** | `BRD-004` | `PRD-003` | `FR-009` | `US-003` |

---

### 10. References
*   [Microsoft Dataverse Connector Trigger: When a row is added, modified or deleted](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#when-a-row-is-added,-modified-or-deleted)
*   [SharePoint Online Get rows (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [SharePoint Online Delete row (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#delete-row-(v2))
*   [HTTP Connector reference details](https://learn.microsoft.com/en-us/connectors/http/)
