# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 26: Trigger Conditions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 26 - Trigger Conditions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the implementation of **Trigger Conditions** in Power Automate triggers. Trainees will study how to write WDL (Workflow Definition Language) pre-filtering expressions that evaluate incoming event payloads at the gateway level. The course teaches trainees how to configure trigger condition logic to prevent flows from triggering on irrelevant data, saving company API run quotas.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Locating the Settings page on trigger cards to configure Trigger Conditions.
    *   Formulating filter expressions using leading `@` characters (e.g. `@startsWith(...)`, `@contains(...)`, `@equals(...)`).
    *   Constructing multi-criteria trigger conditions (AND/OR logic gates).
    *   Verifying that non-matching events do not register runs inside the flow run history.
*   **Out of Scope:**
    *   Writing trigger filters inside custom APIs or HTTP webhooks manually.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 25.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | API Quota Optimization | Organizations must reduce flow execution counts by pre-filtering events, preventing runs on irrelevant data. | High |
| **BRD-002** | Noise Reduction | Flow run logs must only contain entries for actionable events, ignoring daily system noise. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Gateway-Level Event Filtering | The workflow engine evaluates trigger payload parameters before allocating memory or triggering runs. | High |
| **PRD-002** | WDL Filter Rules | Users can specify custom validation rules using standard string/boolean expressions. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Trigger Setup | The flow shall trigger automatically when a file is created inside OneDrive `/PowerAutomateWork/TriggerIncoming/`. | High |
| **FR-002** | Trigger Filter Rule | The trigger settings shall contain a **Trigger Condition** pre-filtering the filename. | High |
| **FR-003** | Filename Filter Expression| The trigger condition shall evaluate if the created file's name ends with `.csv` or starts with the word `urgent_`. | High |
| **FR-004** | Execution Bypass | The flow shall not trigger or create a run log if a file named `report.xlsx` is uploaded. | High |
| **FR-005** | Output Log Action | If the flow triggers, it shall write a confirmation receipt file to `/PowerAutomateWork/TriggerLogs/`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Pre-filtering triggers must consume zero flow run execution quota for skipped events. | Run history audit |
| **NFR-002** | Stability | Typos in trigger condition expressions must cause flow save operations to fail in the portal. | Save verification check |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Trigger Conditions Key | The trigger settings JSON must contain: <br>`"conditions": [ "@endsWith(triggerOutputs()?['body/Name'], '.csv')" ]`. |
| **TR-002** | Space-to-Underscore Rule | Reference outputs must replace spaces in action names with underscores inside expressions. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Architect, I want to filter file triggers to only process CSV files, so that we do not consume API run quotas on other docs. | **Given** trigger condition for `.csv`, **When** `data.xlsx` is uploaded, **Then** the flow does not trigger a run. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As an Operations Analyst, I want urgent alerts processed, so that files starting with `urgent_` run the flow. | **Given** a file named `urgent_report.txt`, **When** created, **Then** the flow triggers and writes a log. | High | `FR-003`, `FR-005` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Gateway Filtering**   | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-004` | `US-001` |
| **WDL Filter Validation**| `BRD-002` | `PRD-002` | `FR-003`, `FR-005`           | `US-002` |

---

### 10. References
*   [Microsoft Learn: Use Trigger Conditions in Power Automate](https://learn.microsoft.com/en-us/power-automate/guidance/planning/flow-design-best-practices#use-trigger-conditions)
*   [WDL String and Logical Expression Reference](https://learn.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference)
 Richmond, USA
