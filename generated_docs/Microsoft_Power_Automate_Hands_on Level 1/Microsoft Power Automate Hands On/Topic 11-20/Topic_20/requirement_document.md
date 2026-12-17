# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 20: Scopes

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 20 - Scopes |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through organizing complex workflows using **Scopes** in Power Automate. Trainees will study how scopes provide logical structure, simplify execution tracking, support bulk error handling, and optimize designer rendering speeds. The course covers grouping initialization, processing, and output steps into collapsed containers.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Grouping related action cards inside Scope containers.
    *   Collapsing/expanding scope blocks to manage visual space and editor performance.
    *   Using scopes to isolate distinct process boundaries (e.g. `Initialization`, `DataProcessing`, `Archiving`).
    *   Inspecting collective status flags (Success/Failure) of parent scope blocks in run traces.
*   **Out of Scope:**
    *   Configuring dynamic logic routing inside Scope settings (scopes contain no logical variables; they are structural envelopes).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 19.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Standardized Layouts | Production-grade automation designs must be organized in standard blocks to ensure readable logic handovers. | High |
| **BRD-002** | Efficient Operations | Large-scale flow designs must render and load quickly in visual editors to prevent designer timeouts. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Visual Code Collapsibility | Developers can collapse groups of actions into named headers, hiding complex sub-steps from view. | High |
| **PRD-002** | Collective Status Propagation | The status of a parent Scope matches the state of its children (if any child fails, the scope reports failure). | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Scope Initialization | The flow shall execute manual trigger and group variables inside `Scope_Initialize`. | High |
| **FR-002** | Scope Processing | The flow shall group core calculations (compose cards) inside `Scope_Process`. | High |
| **FR-003** | Scope Logging | The flow shall group OneDrive text file outputs inside `Scope_Archive`. | High |
| **FR-004** | Collapsed Display | The design shall show all three scopes collapsed by default in documentation screenshots. | High |
| **FR-005** | Sequential Execution | The scopes shall execute sequentially in order: Initialize -> Process -> Archive. | High |
| **FR-006** | File Sync Output | A success log receipt file shall be written to `/PowerAutomateWork/ScopesLogs/` inside the final scope. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Maintainability | The total number of un-scoped top-level action cards in the flow designer tree must equal zero. | Visual logic check |
| **NFR-002** | Performance | Wrapping cards inside scopes must not introduce measurable execution latency. | Run trace duration |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Scope Card Selection | The flow must invoke the container card: **Scope - Control** (built-in action). |
| **TR-002** | Nested Operations | Each scope must contain at least 2 nested operations. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Flow Developer, I want to organize actions inside named scopes, so that I can easily navigate long complex workflows. | **Given** 6 actions, **When** grouped into Initialize, Process, and Archive, **Then** only 3 top-level cards are shown. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As an Operations Analyst, I want the parent scope status to indicate success or failure collectively, so that I check issues quickly. | **Given** a run trace, **When** a step inside Process fails, **Then** the parent `Scope_Process` header displays a red cross. | High | `FR-002`, `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Visual Code Collapsibility** | `BRD-001`, `BRD-002` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Status Propagation**         | `BRD-001`            | `PRD-002` | `FR-005`, `FR-006`                     | `US-002` |

---

### 10. References
*   [Microsoft Learn: Group Actions using Scopes in Cloud Flows](https://learn.microsoft.com/en-us/power-automate/group-actions-scopes)
*   [Best Practices for Organizing and Naming Flow Actions](https://learn.microsoft.com/en-us/power-automate/guidance/planning/flow-design-best-practices)
 Richmond, USA
