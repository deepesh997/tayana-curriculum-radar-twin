# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 12: Debugging & Monitoring

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 12 - Debugging & Monitoring |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through **Debugging & Monitoring** cloud workflows in Power Automate. Trainees will learn to navigate the Run History dashboard, audit execution logs, inspect raw input/output JSON schemas, troubleshoot failed actions, resubmit runs manually after correcting errors, and analyze performance profiles to detect execution bottlenecks.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Navigating the **Run History** dashboard in the Power Automate portal.
    *   Inspecting raw input and output JSON headers and bodies for individual cards.
    *   Locating failed cards inside run traces and extracting error messages.
    *   Re-triggering failed executions using the **Resubmit** tool.
    *   Reviewing runtime performance profiles to trace latency bottlenecks.
*   **Out of Scope:**
    *   Configuring monitoring dashboards inside third-party APM tools (like Azure Application Insights).
    *   Setting up administrative system-wide audit pipelines (focused entirely on flow-level debugging).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 11.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Rapid Incident Resolution | Support engineers must be able to identify, fix, and rerun failed customer-facing workflows in under 5 minutes. | High |
| **BRD-002** | Payload Audit Trail | Transaction payload parameters (e.g. metadata transferred) must be auditable to verify regulatory data compliance. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Visual Run Trace Viewer | Developers can open any past execution and visually trace successful, failed, and skipped steps. | High |
| **PRD-002** | Action Resubmission Tool | Operators can re-trigger a failed transaction using the original trigger payload without requesting users to resubmit. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Run Log Navigation | The portal shall display a list of all runs in the last 28 days with status (Succeeded/Failed) and execution times. | High |
| **FR-002** | Execution Trace | Clicking a run shall render the visual flow tree, highlighting failed actions in red and displaying the error payload. | High |
| **FR-003** | Raw JSON Inspection | The designer shall allow developers to click `Show raw inputs` and `Show raw outputs` to inspect headers and bodies. | High |
| **FR-004** | Flow Resubmission | The system shall support a **Resubmit** action, enabling rerun of a past execution using its original trigger payload. | High |
| **FR-005** | Duration Tracking | The system shall display the exact execution duration (seconds/milliseconds) of individual actions in the run trace. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Log Retention | Flow run execution histories must be retained in the platform for 28 days from execution. | Power Platform default limits |
| **NFR-002** | Usability | The execution trace interface must render all action cards in under 3 seconds in modern web browsers. | Rendering speed check |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Resubmit Payload Sync | The resubmit action must post a copy of the original trigger payload (JSON object) back to the workflow execution engine. |
| **TR-002** | Error Log Properties | The error outputs JSON must contain properties: `code`, `message`, and `status`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Support Analyst, I want to inspect the raw inputs of a failed folder write, so that I can identify if the user entered invalid characters. | **Given** a failed copy action, **When** I click show raw inputs, **Then** the JSON payload containing the filename is shown. | High | `FR-003` |
| **US-002** | As an Operator, I want to resubmit a failed transaction after correcting a database lock, so that I do not request the customer to re-enter data. | **Given** a corrected database, **When** I click Resubmit, **Then** the flow reruns using the original trigger payload. | High | `FR-004` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Payload Auditing** | `BRD-002` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-005` | `US-001` |
| **Rerun Resubmission**| `BRD-001` | `PRD-002` | `FR-004` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Monitor and View Flow Runs](https://learn.microsoft.com/en-us/power-automate/monitor-workflows)
*   [Troubleshoot Flow Execution Failures](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures)
