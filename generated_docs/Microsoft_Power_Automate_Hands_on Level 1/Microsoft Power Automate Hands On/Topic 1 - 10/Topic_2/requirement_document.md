# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 2: Triggers

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Triggers |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through mastering **Triggers** in Microsoft Power Automate. Trainees will learn to define and configure automated triggers, manual triggers with custom parameters, and scheduled triggers. Key concepts include building **Trigger Conditions** using expressions to filter runs before they consume licensing quotas, understanding the architectural differences between **polling** and **webhook** triggers, passing trigger inputs to actions, and investigating trigger histories and failure states.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Implementing an **Automated Trigger** monitoring file creation events.
    *   Configuring **Trigger Conditions** in flow settings to filter trigger runs based on file properties (e.g. extension and name).
    *   Implementing an **Instant Trigger** (manually trigger a flow) that accepts multiple dynamic user inputs.
    *   Contrasting polling mechanics (checking periodically) against webhook push events.
    *   Analyzing the trigger execution logs, viewing JSON inputs/outputs in run history, and troubleshooting trigger timeouts or authorization blocks.
*   **Out of Scope:**
    *   Connecting third-party webhooks requiring paid developer API gateway endpoints.
    *   Creating database triggers (e.g. SQL Server CDC) without standard M365 connectors.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   A modern web browser (Google Chrome or Microsoft Edge).
*   Completion of Topic 1 (Flow Fundamentals).
*   A valid Microsoft 365 Account with licenses for Power Automate and OneDrive.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Runtime Resource Efficiency | To prevent quota limits, workflows must only initiate runs for documents that require processing. | High |
| **BRD-002** | Data Intake Validation | Data submitted manually by operators must have clear structure and ratings for categorization. | High |
| **BRD-003** | Fail-Safe Monitoring | System administrators must have clear diagnostics to identify why a trigger failed to execute. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Rule-Based Filtering | Users can configure logical filtering rules directly inside trigger properties to restrict unnecessary runs. | High |
| **PRD-002** | Structured Manual Prompts | Manual button runs prompt users to enter structured parameter fields (e.g., text, drop-downs, booleans). | High |
| **PRD-003** | Event Audit Log | Trigger run histories must separate runs that fired, runs that failed, and runs that were skipped due to filtering. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | File Monitor Trigger | The system shall support invoking an automated trigger when a new file is uploaded to OneDrive directory `/PowerAutomateWork/TriggerIncoming/`. | High |
| **FR-002** | Name Expression Filtering | The automated trigger shall implement a **Trigger Condition** requiring the file name to start with `data_`. | High |
| **FR-003** | Extension Filtering | The automated trigger shall implement a **Trigger Condition** requiring the file extension to be `.csv`. | High |
| **FR-004** | Logical AND Condition | The trigger conditions must be combined logically, ensuring the flow runs ONLY if both name and extension criteria are met. | High |
| **FR-005** | Parameterized Input Trigger | The manual trigger shall prompt the user to input three fields: `MockFileName` (text), `TargetRecipient` (text), and `UrgencyRating` (text). | High |
| **FR-006** | Parameter Ingestion | The flow shall use these inputs to construct a CSV data string dynamically. | High |
| **FR-007** | Write to OneDrive | The system shall write the generated CSV string to OneDrive at `/PowerAutomateWork/TriggerIncoming/`. | High |
| **FR-008** | Polling Interval Trace | The developer interface shall support reviewing trigger check histories, showing timestamp intervals. | High |
| **FR-009** | Diagnostic Logs | When a trigger fails (e.g. connection lost or unauthorized), the flow dashboard shall show a critical alert indicating trigger failure. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Quota Conservation | Skipped trigger conditions must count as 0 workflow runs against the environment's monthly quota limits. | Power Platform Admin Center |
| **NFR-002** | Integrity | Trigger inputs must validate basic formats (e.g., email address parameters must conform to basic syntax). | Trigger runtime validation |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Trigger Condition Syntax | The condition expressions must use standard WDL: <br>`@startsWith(triggerOutputs()?['body/Name'], 'data_')` <br>`@endsWith(triggerOutputs()?['body/Name'], '.csv')` |
| **TR-002** | Truncation Prevention | Manual triggers must support string lengths up to 4096 characters per input. |
| **TR-003** | Connection Lifecycle | Standard OneDrive connections must be authenticated using OAuth 2.0 with automatic token renewal. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a System Administrator, I want to filter runs at the trigger level, so that our flow execution limits are not exhausted by spam files. | **Given** trigger conditions are active, **When** a file named `report.xlsx` is uploaded, **Then** the flow does not run. | High | `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As an Operator, I want a manual prompt to input name and email, so that I can generate custom data rows on demand. | **Given** a button run, **When** I fill out the inputs and click run, **Then** a file is written to the monitored directory. | High | `FR-005`, `FR-006`, `FR-007` |
| **US-003** | As an Automation Developer, I want to inspect why a trigger failed, so that I can quickly fix credential or folder path errors. | **Given** an invalid connection, **When** the trigger fails, **Then** the portal alerts me and provides JSON input/output traces. | High | `FR-008`, `FR-009` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Trigger Conditions** | `BRD-001` | `PRD-001` | `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Structured Inputs** | `BRD-002` | `PRD-002` | `FR-005`, `FR-006`, `FR-007` | `US-002` |
| **Diagnostics & Auditing**| `BRD-003` | `PRD-003` | `FR-001`, `FR-008`, `FR-009` | `US-003` |

---

### 10. References
*   [Microsoft Learn: Limits and Configurations in Power Automate](https://learn.microsoft.com/en-us/power-automate/limits-and-config)
*   [Trigger Conditions in Power Automate Cloud Flows](https://learn.microsoft.com/en-us/power-automate/column-trigger-conditions)
*   [Triggering Cloud Flows Manually](https://learn.microsoft.com/en-us/power-automate/button-flow-with-user-input-fields)
