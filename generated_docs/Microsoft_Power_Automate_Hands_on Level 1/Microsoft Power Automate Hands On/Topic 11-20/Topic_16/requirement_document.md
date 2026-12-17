# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 16: Concurrency Control

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 16 - Concurrency Control |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through configuring **Concurrency Control** inside Power Automate workflows. Trainees will study the structural differences between sequential loop execution and parallel processing. The course teaches trainees how to enable loop concurrency, set degrees of parallelism, and trace and prevent **race conditions** (such as updating variables concurrently inside loop blocks) to design thread-safe automation pipelines.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Toggling Concurrency Control to **On** inside settings panels.
    *   Configuring a custom **Degree of Parallelism** limit.
    *   Analyzing the risk of race conditions on global objects (variables, database rows).
    *   Constructing thread-safe loop patterns using in-memory `Compose` operations.
    *   Measuring duration logs to verify parallel performance improvements.
*   **Out of Scope:**
    *   Tuning concurrency parameters on administrative triggers (handled under advanced queue throttling).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 15.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Sub-Second Processing | High-frequency invoice processes must process data batches in parallel to prevent backend system queues from backing up. | High |
| **BRD-002** | Audit Log Integrity | Processing files concurrently must never cause data corruption, race conditions, or duplicate log file creations. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Thread Tuning | Users can configure loop parallelism parameters to run up to 50 concurrent operations. | High |
| **PRD-002** | Thread-Safe Variables | The designer notifies developers when unsafe global variables are modified inside concurrent loops. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Loop Concurrency | The flow shall execute an `Apply to each` loop configured with Concurrency Control turned **On** and parallelism set to `10`. | High |
| **FR-002** | Trigger Array | The loop shall iterate over a static JSON array containing 10 product items. | High |
| **FR-003** | Thread-Safe Log | Inside the loop, the system shall execute a `Compose` card containing item data, mapping values dynamically. | High |
| **FR-004** | File Generation | The loop shall execute a OneDrive `Create file` card inside the concurrent block, writing output logs. | High |
| **FR-005** | Unique File Keys | Filenames inside the concurrent loop must append `guid()` values to prevent file name collisions. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Integrity | Parallel loops must not use "Set variable" or "Append to array" cards to prevent runtime race conditions. | Code logic audit |
| **NFR-002** | Performance | Running the loop with 10 concurrent threads must decrease execution duration by at least 70% compared to sequential processing. | Run trace comparison |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Concurrency Settings | The loop schema settings block must specify: <br>`"operationOptions": "ConcurrentIteration"`. |
| **TR-002** | Unique Logging | The create filename expression must target: <br>`concat('item_', item()?['ID'], '_', guid(), '.txt')` |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Architect, I want files processed in parallel, so that daily execution delays are minimized. | **Given** 10 input items, **When** processed with concurrency set to 10, **Then** all 10 logs are written simultaneously. | High | `FR-001`, `FR-002`, `FR-004` |
| **US-002** | As an Auditor, I want unique logs generated for each concurrent run, so that no two threads overwrite each other. | **Given** parallel threads executing, **When** files are created, **Then** filenames include unique GUID keys. | High | `FR-003`, `FR-005` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Parallel Loop Processing** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-004` | `US-001` |
| **Thread-Safe Unique Logging**| `BRD-002` | `PRD-002` | `FR-003`, `FR-005` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Configure Concurrency Control in Loops](https://learn.microsoft.com/en-us/power-automate/concurrency-loops)
*   [Prevent Race Conditions in Cloud Workflows](https://learn.microsoft.com/en-us/azure/logic-apps/logic-apps-exception-handling#concurrency-limits)
