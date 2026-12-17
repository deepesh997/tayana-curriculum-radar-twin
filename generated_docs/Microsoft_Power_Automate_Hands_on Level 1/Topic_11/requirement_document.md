# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 11: Error Handling

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 11 - Error Handling |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the implementation of advanced **Error Handling** models in Power Automate. Trainees will learn to construct resilient Try/Catch/Finally scope patterns using **Configure Run After** settings, manage **Retry Policies** for transient connection drops (using fixed and exponential intervals), adjust **Action Timeouts**, and design custom fallback logic to alert administrators when integrations fail.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Grouping core operations inside a `Try_Scope` container.
    *   Grouping error logging and alert operations inside a `Catch_Scope` container.
    *   Configuring Catch execution blocks to run only on preceding Try errors (`has failed`, `has timed out`).
    *   Grouping cleanup operations inside a `Finally_Scope` container configured to run under all conditions.
    *   Adjusting retry parameters on connector cards (Exponential Interval).
    *   Setting custom timeout durations on long-running actions.
*   **Out of Scope:**
    *   Configuring administrative alert mailboxes without standard M365 email connectors.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 10.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | High Availability | Critical pipelines must execute fallback steps and alert administrators immediately when actions crash to maintain SLA. | High |
| **BRD-002** | Transaction Cleanliness | Temporary folders and variables must be purged at the end of every workflow execution, regardless of run success or failure. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Scope-Based Logic Isolation | Users can group multiple cards into logic blocks (scopes) to handle errors collectively rather than on individual cards. | High |
| **PRD-002** | Exponential Retry Customization | Connector actions automatically attempt to repeat failed calls using increasing intervals to bypass transient dropouts. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Try Scope Container | The flow shall bundle primary data processing actions (OneDrive read) inside a `Try_Scope` container card. | High |
| **FR-002** | Catch Scope Container | The flow shall bundle error logging actions inside a `Catch_Scope` container card. | High |
| **FR-003** | Error Log Routing | The Catch Scope shall execute ONLY if the preceding `Try_Scope` has failed or timed out. | High |
| **FR-004** | Error Log Action | The Catch Scope shall write a text log file containing execution details to `/PowerAutomateWork/ErrorLogs/`. | High |
| **FR-005** | Finally Scope Container | The flow shall bundle cleanup actions inside a `Finally_Scope` container card. | High |
| **FR-006** | Cleanup Routing | The Finally Scope shall execute under all circumstances (when Catch is successful OR skipped). | High |
| **FR-007** | Cleanup Action | The Finally Scope shall delete files inside `/PowerAutomateWork/ErrorIncoming/` to prepare the environment for future runs. | High |
| **FR-008** | Exponential Retry | The OneDrive action shall implement a retry policy set to **Exponential Interval** with a count of `3`. | High |
| **FR-009** | Action Timeout Limit | The OneDrive read action shall have a custom timeout limit configured to `PT2M` (2 minutes). | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Robustness | The flow run status must report a success flag if Catch and Finally scopes handle the exception successfully. | Run history status audit |
| **NFR-002** | Security | Error log files must not write plain-text user passwords captured from previous steps. | Log auditing |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Scope Execution Flag | The Catch runAfter configuration must read: `["Failed", "TimedOut"]`. |
| **TR-002** | Timeout Parameter | Action settings must define: `"timeout": "PT2M"`. |
| **TR-003** | Retry Policy Parameters | Action settings must define: `"retryPolicy": { "type": "exponential", "count": 3 }`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an Operations Manager, I want a unified error logger, so that if any step inside the main logic fails, details are written to OneDrive. | **Given** a failure inside `Try_Scope`, **When** executed, **Then** `Catch_Scope` runs and generates a text log. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As an Integration Engineer, I want temp directories cleaned, so that our directories remain empty regardless of flow success or failure. | **Given** any flow completion, **When** finished, **Then** `Finally_Scope` runs and purges the incoming directory. | High | `FR-005`, `FR-006`, `FR-007` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Try-Catch Error Logger** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Finally Directory Cleanup**| `BRD-002` | `PRD-002` | `FR-005`, `FR-006`, `FR-007` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Handle Errors and Exceptions in Power Automate Scopes](https://learn.microsoft.com/en-us/power-automate/error-handling)
*   [Configure Action Retry Policies and Timeouts](https://learn.microsoft.com/en-us/power-automate/limits-and-config#retry-policy)
