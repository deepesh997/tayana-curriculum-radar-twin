# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 6: Conditions & Branching

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Conditions & Branching |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through designing, implementing, and auditing **logical branching** in Power Automate. Trainees will learn the operational differences between the standard **Condition (If/Else)** action and the **Switch** card, how to nest conditions, and how to write complex logical rules. By the end of this module, trainees will be able to construct clean, non-nested decision matrices that dynamically route transactional data based on multiple input criteria.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Implementing a **Switch** card to evaluate multiple distinct department parameters (e.g. `Billing`, `Support`, `HR`).
    *   Implementing a **Condition** card to perform binary `If/Yes/No` logical routing.
    *   Nesting a condition card inside a switch statement to process multi-criteria checks.
    *   Configuring complex logical gates (AND/OR groups) inside condition properties.
    *   Creating structured log files in OneDrive to record routing outcomes.
*   **Out of Scope:**
    *   Using third-party rules engines or database lookup tables for branching.
    *   Configuring parallel branch workflows (which is covered under Concurrency).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 5.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Categorized Data Routing | Workflows must support routing inputs to different departments (e.g. Billing, Support, HR) depending on categories. | High |
| **BRD-002** | Risk-Based Approval Flags | Transactions within the billing department exceeding specific thresholds must be routed to high-value queues automatically. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Multi-Path Switch Routing | Users can define multiple case branches to route data without creating complex nested if-else structures. | High |
| **PRD-002** | Nested Logic Evaluation | The workflow engine executes conditions nested inside parent routing blocks to evaluate secondary filters. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Trigger Form | The flow shall trigger when a new response is submitted to a Microsoft Form containing fields: `Department` and `Amount`. | High |
| **FR-002** | Switch Department Route | The system shall evaluate the `Department` parameter using a **Switch** block with cases: `Billing` and `Support`. | High |
| **FR-003** | Default Fallback Route | If the `Department` value matches neither case, the flow shall run the default branch logging an `Unknown Department` error. | High |
| **FR-004** | Nested Amount Condition | Inside the `Billing` case, the system shall evaluate the `Amount` field using a nested **Condition** block. | High |
| **FR-005** | High-Value Limit Rule | The nested condition shall check if the amount is greater than `1000`. | High |
| **FR-006** | Folder Logging Outcomes | If billing is > 1000, write a log to `/PowerAutomateWork/Routing/Premium/`. If <= 1000, write a log to `/PowerAutomateWork/Routing/Standard/`. | High |
| **FR-007** | Support Route Action | Inside the `Support` case, write a log to `/PowerAutomateWork/Routing/Support/`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Readability | Nested logic loops must not exceed a depth of 2 levels to ensure long-term maintenance compatibility. | Code view structural audit |
| **NFR-002** | Accuracy | Text string matching inside Switch cases must be exact and case-sensitive (e.g. `Billing` vs `billing`). | Run verification checks |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Switch Evaluation Key | The switch expression must target: `triggerOutputs()?['body/Department']`. |
| **TR-002** | Nested Condition Value | The amount check expression must convert text to integer: `int(triggerOutputs()?['body/Amount'])`. |
| **TR-003** | Directory Path Structure | The OneDrive paths must match: `/PowerAutomateWork/Routing/Premium/`, `/Standard/`, and `/Support/`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Support Representative, I want feedback inquiries routed to the support folder automatically, so that I can process client reviews. | **Given** a department equals `Support`, **When** form is submitted, **Then** a text log is written to the Support directory. | High | `FR-002`, `FR-007` |
| **US-002** | As an Accounts Manager, I want invoice files > $1000 logged to the premium folder, so that my team prioritizes large collections. | **Given** a department equals `Billing` and amount > 1000, **When** form is submitted, **Then** a log is written to `/Premium/`. | High | `FR-004`, `FR-005`, `FR-006` |
| **US-003** | As an Operations Auditor, I want unknown department values logged to a default error folder, so that invalid submissions are flagged. | **Given** a department of `Legal`, **When** submitted, **Then** a log is written to the default fallback error folder. | High | `FR-003` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Department Routing** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-007` | `US-001`, `US-003` |
| **Threshold Flagging** | `BRD-002` | `PRD-002` | `FR-004`, `FR-005`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Add a Condition to a Cloud Flow](https://learn.microsoft.com/en-us/power-automate/add-condition)
*   [Use Switch Actions to Route Flows in Power Automate](https://learn.microsoft.com/en-us/power-automate/use-switch-actions)
