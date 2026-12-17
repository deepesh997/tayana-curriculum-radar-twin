# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 7: Loops & Iteration

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Loops & Iteration |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through mastering **Loops & Iteration** in Power Automate. Trainees will design and build workflows that iterate over arrays using `Apply to each` loops and implement polling states using `Do Until` loops. Trainees will configure advanced performance settings, specifically **Concurrency Control** (parallel loop processing) and loop execution limits (iterations and timeouts) to ensure high-performance execution.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Iterating over arrays of file items using `Apply to each` loops.
    *   Configuring **Concurrency Control** in loop settings to process loop runs in parallel.
    *   Implementing **Do Until** loops to check external status variables repeatedly.
    *   Setting strict loop exits, iteration limits, and timeout boundaries to prevent infinite execution.
    *   Writing loop logs inside OneDrive directories for processing analysis.
*   **Out of Scope:**
    *   Bypassing loop limits via custom JSON modifications (all adjustments must be made using designer settings).
    *   Integrating database cursors (loops must target file collections and standard array variables).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 6.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | High-Throughput Processing | Workflows must process batches of documents concurrently to reduce total run latency and improve SLA times. | High |
| **BRD-002** | Asynchronous Task Polling | Systems must support polling external statuses (e.g. waiting for document completion) without causing infinite runs. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Parallel Loop Executions | Users can configure the concurrency settings on loops to process multiple items in parallel. | High |
| **PRD-002** | Fail-Safe Polling Bounds | Users can configure maximum iteration limits and time limits on Do Until actions to prevent infinite runs. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Fetch Array Action | The flow shall retrieve a collection of files located in OneDrive directory `/PowerAutomateWork/LoopsIncoming/`. | High |
| **FR-002** | Apply to each Loop | The system shall iterate through the file collection using an **Apply to each** loop container. | High |
| **FR-003** | Concurrency Tuning | The Apply to each loop shall support **Concurrency Control** turned **On**, set to a parallelism degree of `10`. | High |
| **FR-004** | Parallel Log Generation | Inside the concurrent loop, the flow shall write a copy of the processed file name to `/PowerAutomateWork/LoopsLogs/`. | High |
| **FR-005** | Do Until Poller | The flow shall execute a **Do Until** loop that checks a variable (`StatusCheck`). | High |
| **FR-006** | Poller Exit Condition | The Do Until loop shall run until `StatusCheck` equals `Completed`. | High |
| **FR-007** | Loop Limits | The Do Until card shall be configured with a maximum iteration count of `5` and a timeout of `PT5M` (5 minutes). | High |
| **FR-008** | Variable Ingestion Update | Inside the Do Until loop, the flow shall read a text file `/PowerAutomateWork/LoopsStatus.txt` and update the `StatusCheck` variable. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Enabling loop concurrency (degree 10) must decrease total loop run duration by at least 60% compared to sequential execution. | Run history time comparisons |
| **NFR-002** | Security | Concurrent file operations must not cause race conditions or overwrite identical log filenames. | Run audit verification |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Concurrency Parameters | The loop settings JSON must define: `"operationOptions": "ConcurrentIteration"`, with a concurrency limit. |
| **TR-002** | Poller Limit Parameters | The Do Until limit parameters must specify: `count: 5` and `timeout: PT5M`. |
| **TR-003** | Unique Naming Expression | Logs generated in parallel must include random milliseconds or GUIDs to prevent naming collisions: `log_<timestamp>_@{guid()}.txt`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Engineer, I want batch files processed in parallel, so that daily processing times are reduced under high volumes. | **Given** 10 files, **When** concurrency is set to 10, **Then** all 10 files are processed simultaneously in the log. | High | `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As an Integration Developer, I want limits on our status checker loop, so that the flow terminates and alerts us if the external system stalls. | **Given** a status checking Do Until loop, **When** iterations exceed 5 without success, **Then** the loop exits. | High | `FR-005`, `FR-006`, `FR-007` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Parallel Loop Processing** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Bounded Status Polling** | `BRD-002` | `PRD-002` | `FR-005`, `FR-006`, `FR-007`, `FR-008` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Use Apply to Each to Loop over Arrays](https://learn.microsoft.com/en-us/power-automate/apply-to-each)
*   [Configure Loop Limits and Concurrency Control](https://learn.microsoft.com/en-us/power-automate/concurrency-loops)
