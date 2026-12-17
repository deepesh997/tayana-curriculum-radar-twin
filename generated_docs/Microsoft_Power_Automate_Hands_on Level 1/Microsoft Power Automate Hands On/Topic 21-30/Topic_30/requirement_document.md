# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 30: Best Practices & Design Patterns

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 30 - Best Practices & Design Patterns |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this final module is to guide trainees through compiling and auditing cloud flows against industry-standard **Best Practices & Design Patterns** in Power Automate. Trainees will study card naming conventions, document cards using description properties, implement standard try-catch scope boundaries, configure connection references inside solutions, and verify flows using Flow Checker tools to deliver production-grade automations.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Renaming default action cards to use standard PascalCase verb-noun structures (e.g. `FetchInvoiceMetadata` instead of `Get file content`).
    *   Inserting descriptive comments into the **Note** properties of action cards.
    *   Implementing a Try/Catch error handling architecture using Scope cards.
    *   Leveraging Solution Connection References and Environment Variables.
    *   Running and resolving all warnings inside the **Flow Checker** panel.
*   **Out of Scope:**
    *   Analyzing flow performance using third-party database profiling tools.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 29.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Maintainable Automations | Integration layouts must be self-documenting to allow secondary engineers to troubleshoot them instantly. | High |
| **BRD-002** | Zero-Defect Releases | Solutions deployed to production must resolve all Flow Checker warnings before deployment. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Note Annotation Engine | Developers can append text description notes directly to card headers to document logic. | High |
| **PRD-002** | Stethoscope Validation Checker | The built-in Flow Checker scans for missing parameters, performance limits, and security issues. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Solution Context | The audit workflow shall be created inside the solution `EnterpriseInvoiceSolution`. | High |
| **FR-002** | Action Card Renaming | All actions in the flow shall be renamed from their default names to custom verb-noun labels. | High |
| **FR-003** | Annotation Note | The trigger card and primary actions shall contain custom description text inside their **Note** configurations. | High |
| **FR-004** | Error Scope Wrap | The core processing steps shall be wrapped inside a `Try_Scope` and `Catch_Scope` error-handling container. | High |
| **FR-005** | Parameterization | The folder path settings shall map to an Environment Variable. | High |
| **FR-006** | Validation Audit | The flow shall execute Flow Checker validation, returning zero errors and zero warnings. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Quality | The final flow design must pass all compiler checks before solution export is enabled. | Flow Checker scan |
| **NFR-002** | Usability | Renamed actions must propagate their changed outputs to downstream cards dynamically. | Reference update |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Renaming Naming | Default `Compose` must be renamed to: `CalculateSLA`. Default `Create file` must be: `SaveAuditReceipt`. |
| **TR-002** | Flow Checker Query | The compiler diagnostic query must return: `{"errors": 0, "warnings": 0}`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Maintenance Engineer, I want cards renamed and annotated, so that I understand what they do without expanding them. | **Given** a collapsed flow, **When** I hover over cards, **Then** custom name tags and note summaries are visible. | High | `FR-002`, `FR-003` |
| **US-002** | As a Release Manager, I want flows validated by Flow Checker, so that deployment errors are caught before export. | **Given** a flow with missing parameters, **When** Flow Checker is opened, **Then** it flags the issue. | High | `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Maintainable Layout**   | `BRD-001` | `PRD-001` | `FR-002`, `FR-003`, `FR-004`, `FR-005` | `US-001` |
| **Flow Checker Validation**| `BRD-002` | `PRD-002` | `FR-006`                               | `US-002` |

---

### 10. References
*   [Best Practices for Designing Cloud Workflows in Power Automate](https://learn.microsoft.com/en-us/power-automate/guidance/planning/flow-design-best-practices)
*   [Use Flow Checker to Diagnose Validation Errors](https://learn.microsoft.com/en-us/power-automate/use-flow-checker)
 Richmond, USA
