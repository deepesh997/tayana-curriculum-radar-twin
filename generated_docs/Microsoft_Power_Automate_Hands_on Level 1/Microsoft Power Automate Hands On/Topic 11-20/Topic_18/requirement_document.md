# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 18: Timeouts

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 18 - Timeouts |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the configuration of **Timeouts** inside Power Automate. Trainees will study how to prevent flows from hanging indefinitely during long-running API requests or approvals. The course covers how to define action-level timeout durations using ISO 8601 syntax, how to implement timeout exception routing, and how to write SLA alert fallbacks.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Accessing Settings panels to configure custom action Timeout durations.
    *   Formulating duration strings using ISO 8601 syntax (e.g. `PT30S`, `PT5M`).
    *   Connecting fallback cards configured with Run After properties set to `has timed out`.
    *   Auditing timeout execution events in run trace logs.
*   **Out of Scope:**
    *   Overriding administrative tenant-wide timeout caps (limits are strictly constrained to flow-level settings).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 17.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | strict SLA Enforcement | Integrated operations must not stall for more than a few seconds waiting for slow external legacy databases. | High |
| **BRD-002** | Automatic Timeout alerts | Operations teams must be notified instantly via email if any transaction times out. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | ISO Timeout Schema | Trainees can set custom timeout boundaries using ISO duration formats directly on action cards. | High |
| **PRD-002** | Timeout Divergence | The engine supports branching execution paths when actions trigger a timeout state. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Trigger Setup | The flow shall trigger manually via a button input. | High |
| **FR-002** | Delay Simulation | The flow shall execute a `Delay` action to simulate waiting for a response. | High |
| **FR-003** | Custom Timeout Limit | The Delay card settings shall be configured with a Timeout limit of `PT10S` (10 seconds). | High |
| **FR-004** | Delay Duration | The Delay card shall be configured to sleep for `30` seconds (to trigger an intentional timeout). | High |
| **FR-005** | Timeout Alert Card | The flow shall execute a OneDrive file write action acting as a timeout alert log. | High |
| **FR-006** | Run After Check | The alert log card shall run ONLY if the Delay card `has timed out`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | SLA Response | The workflow engine must terminate the timed-out action within 1 second of reaching the limit. | Duration tracking check |
| **NFR-002** | Traceability | The run trace must record a status of `TimedOut` on the failed action block. | History check |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Settings Configuration | The Delay action JSON configuration must contain: <br>`"timeout": "PT10S"`. |
| **TR-002** | Run After Config | The alert action configuration must specify: <br>`"runAfter": { "SimulateDelay": [ "TimedOut" ] }`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Architect, I want to define short timeouts on integrations, so that hanging calls do not lock up flow runs. | **Given** an action setting, **When** timeout equals PT10S, **Then** the card fails exactly at 10 seconds. | High | `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As an Operations Auditor, I want a timeout alert written to OneDrive, so that our support team is flagged. | **Given** a timed-out action, **When** executed, **Then** a log file is written to the errors directory. | High | `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **SLA Timeout Limit**  | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Timeout Alert Log**  | `BRD-002` | `PRD-002` | `FR-005`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Set Timeouts on Actions in Cloud Flows](https://learn.microsoft.com/en-us/power-automate/limits-and-config#timeout)
*   [ISO 8601 Duration Format Standard](https://en.wikipedia.org/wiki/ISO_8601#Durations)
 Richmond, USA
