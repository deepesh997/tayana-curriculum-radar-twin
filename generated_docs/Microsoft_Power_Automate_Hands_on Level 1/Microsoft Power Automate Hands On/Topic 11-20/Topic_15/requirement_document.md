# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 15: Pagination

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 15 - Pagination |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the configuration and troubleshooting of **Pagination** in Power Automate. When querying large databases or file directories, connector APIs enforce standard limits (typically returning a maximum of 100 or 500 rows in a single call). Trainees will learn to bypass these thresholds by enabling Pagination in the action settings and defining custom threshold limits up to 100,000 items, enabling the ingestion of enterprise-scale datasets.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Identifying standard connector default row limits (SharePoint `Get items`, OneDrive `List files`, SQL `Get rows`).
    *   Enabling **Pagination** in action settings for OneDrive/SharePoint listing cards.
    *   Defining a custom **Threshold** value to query pages of records.
    *   Counting total retrieved files before and after pagination is enabled.
*   **Out of Scope:**
    *   Configuring database pagination inside premium SQL connectors (covered under SQL Integration).
    *   Writing custom loops for manual API page requests (focus is entirely on the built-in pagination feature).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 14.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Uncapped Ingestion | Systems must process entire datasets (exceeding standard 100/500 item limits) without skipping records. | High |
| **BRD-002** | Accurate Audit Counts | Daily inventory logs must reflect the exact file count in cloud storage directories. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Adjustable Threshold Limits | Users can toggle pagination and specify threshold boundaries to query records in bulk. | High |
| **PRD-002** | Automatic Page Iteration | The connector engine automatically handles the retrieval of next-link URL pages in the background. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Monitored Directory | The flow shall scan OneDrive folder `/PowerAutomateWork/PaginationIncoming/` which contains a large batch of files. | High |
| **FR-002** | Fetch Files Action | The system shall invoke `List files in folder - OneDrive for Business` to fetch the file array. | High |
| **FR-003** | Pagination Toggle | The list files card shall support **Pagination** turned **On** inside settings. | High |
| **FR-004** | Custom Limit Threshold | The Pagination **Threshold** value shall be set to `1000`. | High |
| **FR-005** | Count Verification | The flow shall execute a `Compose` card containing `length()` of the returned array. | High |
| **FR-006** | Audit File Output | The flow shall write the total count returned to OneDrive `/PowerAutomateWork/PaginationLogs/receipt.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Retrieving 1,000 files via paginated API calls must not trigger gateway timeout errors. | Run history trace |
| **NFR-002** | Stability | Setting a threshold greater than the platform maximum (e.g. 100,000) must trigger compiler warnings. | Settings validation |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Pagination Settings Key | The JSON configuration for the listing card must contain: `"paginationPolicy": { "threshold": 1000 }`. |
| **TR-002** | Length Selector | The count expression must target: `length(outputs('List_files_in_folder')?['body/value'])`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Administrator, I want to fetch over 500 files from a OneDrive folder, so that no transactions are skipped. | **Given** 600 files in a folder, **When** I run the flow, **Then** all 600 files are successfully counted. | High | `FR-003`, `FR-004` |
| **US-002** | As an Auditor, I want the system to handle pagination automatically, so that I do not write loop logic to parse next-page tokens. | **Given** a paginated card, **When** executed, **Then** the connector queries all pages in the background. | High | `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Uncapped Pagination** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Automatic Page Syncing**| `BRD-002` | `PRD-002` | `FR-005`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Paginate Large Datasets in Power Automate Connectors](https://learn.microsoft.com/en-us/power-automate/limit-size-value-list-queries)
*   [Limits and Thresholds for List Actions](https://learn.microsoft.com/en-us/power-automate/limits-and-config#list-limits)
