# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 1: Flow Fundamentals

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Flow Fundamentals |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 3.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the architectural foundations of Microsoft Power Automate cloud workflows. Trainees will design, implement, and package three different types of cloud workflows—**Automated**, **Instant**, and **Scheduled**—within a unified Power Platform **Solution** container. By the end of this project, trainees will understand the core execution triggers of cloud workflows, the benefits of solution-awareness, and how to govern, deploy, and export cloud workflows as a transportable unit.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Navigating the Power Platform maker portal at `https://make.powerautomate.com/`.
    *   Understanding the difference between Cloud workflows and Desktop RPA runtimes.
    *   Creating a sandbox Solution to make all component flows **Solution-aware**.
    *   Implementing an **Automated Cloud Flow** triggered by a file creation event in OneDrive for Business.
    *   Implementing an **Instant Cloud Flow** triggered manually via a mobile or web button to generate mock metadata.
    *   Implementing a **Scheduled Cloud Flow** triggered daily to perform directory cleanup/auditing.
    *   Utilizing standard dynamic tokens and basic string formatting expressions.
    *   Exporting the finalized Solution package.
*   **Out of Scope:**
    *   Configuring Premium Database actions (SQL Server or Dataverse Tables) without a Developer Plan sandbox.
    *   Installing local runner gateways or Desktop RPA flow scripts.
    *   Configuring custom connector HTTP API endpoints.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   A modern web browser (Google Chrome or Microsoft Edge).
*   A Microsoft 365 or Power Platform Sandbox/Developer Account containing:
    *   **Power Automate (Cloud Flows & Solutions authorization)**
    *   **OneDrive for Business (or standard OneDrive Personal for free tiers)**
    *   **Office 365 Outlook (or standard Outlook.com for free tiers)**

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Multi-Trigger Operations | Enterprises require automations initiated by events (emails/files), user requests (buttons), and time schedules (reports). | High |
| **BRD-002** | Solution-Aware Governance | Flows must be bundled in solutions to support standard Application Lifecycle Management (ALM) and avoid individual account lock-ins. | High |
| **BRD-003** | Auditing & Compliance | All file intake transactions must write structured processing logs in cloud storage for tracing. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Unified Solution Sandbox | Users can bundle multiple triggers, actions, and connection references together for bulk export/import. | High |
| **PRD-002** | Event-Driven Processing | System automatically reads, parses, and logs OneDrive files the instant they are created. | High |
| **PRD-003** | Ad-hoc Manual Testing | Users can run button-triggered workflows directly from the portal or mobile app to generate dummy records. | High |
| **PRD-004** | Time-Based Summaries | The system executes scheduled scripts to inspect folders and send automated run summaries. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Solution Creation | The system shall support provisioning a new Solution container named `FlowFundamentalsSandbox`. | High |
| **FR-002** | Solution Components | The solution container shall bundle three flows: Automated, Instant, and Scheduled. | High |
| **FR-003** | Automated Trigger | The automated flow shall run when a new file is uploaded to the OneDrive folder `/PowerAutomateWork/Incoming/`. | High |
| **FR-004** | File Logging | The automated flow shall read the incoming file content and create a text log in `/PowerAutomateWork/Logs/` with a timestamp name. | High |
| **FR-005** | Instant Trigger | The instant flow shall trigger manually upon a user button-click and request a text input parameter (`MockFileName`). | High |
| **FR-006** | Mock Data Write | The instant flow shall write a mock text file in OneDrive containing the user's input parameter. | High |
| **FR-007** | Scheduled Trigger | The scheduled flow shall trigger once per day at a configured time (e.g., 6:00 AM). | High |
| **FR-008** | Summary Reporting | The scheduled flow shall count the files in `/PowerAutomateWork/Logs/` and send a summary email report to the user. | High |
| **FR-009** | Connection References | All database/storage connector credentials inside the solution must use connection references rather than user accounts directly. | High |
| **FR-010** | Solution Export | The system shall support exporting the `FlowFundamentalsSandbox` as a zip package (Managed/Unmanaged). | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | The automated flow must trigger within 60 seconds of a file arriving in the OneDrive directory. | Run History logs |
| **NFR-002** | Portability | The Solution package must be transportable to separate sandbox or production environments without losing references. | Import validation check |
| **NFR-003** | Reliability | Transient connector errors must retry using standard exponential retry rules. | Run History logs |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Solution-Aware Context | Flows must be created from inside the **Solutions** menu (not the "My Flows" page) to ensure solution-awareness. |
| **TR-002** | File Naming Syntax | Log files must be uniquely named to prevent overwrites using: `log_<timestamp>.txt` through `concat('log_', utcNow('yyyyMMdd-HHmmss'), '.txt')`. |
| **TR-003** | Scope Restriction | The target folder structure must reside in **OneDrive for Business** or **OneDrive Personal** using standard storage connectors. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an IT Administrator, I want workflows packaged in a Solution, so that I can deploy them across environments in bulk. | **Given** developer flows inside a Solution, **When** I export the solution, **Then** a zip file package is generated containing all flows. | High | `FR-001`, `FR-002`, `FR-010` |
| **US-002** | As an Operations Clerk, I want files logged automatically on arrival, so that I do not copy data manually. | **Given** a file in `/Incoming/`, **When** the flow triggers, **Then** a corresponding log is written in `/Logs/` containing the file data. | High | `FR-003`, `FR-004` |
| **US-003** | As a QA Tester, I want to manually trigger file creations, so that I can verify the logging parser under custom test cases. | **Given** a manual run, **When** I input a mock filename, **Then** a text file is created immediately in OneDrive. | High | `FR-005`, `FR-006` |
| **US-004** | As a Operations Supervisor, I want a daily email summary of processed files, so that I can audit work volumes. | **Given** the daily recurrence time, **When** the scheduled flow runs, **Then** a summary email is delivered showing file counts. | High | `FR-007`, `FR-008` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Solution Packaging** | `BRD-002` | `PRD-001` | `FR-001`, `FR-002`, `FR-009`, `FR-010` | `US-001` |
| **Automated File Logger**| `BRD-001`, `BRD-003` | `PRD-002` | `FR-003`, `FR-004` | `US-002` |
| **Instant Testing** | `BRD-001` | `PRD-003` | `FR-005`, `FR-006` | `US-003` |
| **Scheduled Summaries** | `BRD-001`, `BRD-003` | `PRD-004` | `FR-007`, `FR-008` | `US-004` |

---

### 10. References
*   [Microsoft Power Automate Solutions Documentation](https://learn.microsoft.com/en-us/power-automate/overview-solution-flows)
*   [Get Started with Cloud Flows](https://learn.microsoft.com/en-us/power-automate/get-started-flow)
*   [WDL Expression Reference Guide](https://learn.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference)
