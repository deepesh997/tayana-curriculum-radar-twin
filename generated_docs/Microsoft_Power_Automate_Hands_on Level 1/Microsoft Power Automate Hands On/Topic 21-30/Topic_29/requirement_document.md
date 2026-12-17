# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 29: Admin Governance & DLP

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 29 - Admin Governance & DLP |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through **Admin Governance & DLP** (Data Loss Prevention) configurations in Power Automate. Trainees will study the architectural structure of DLP policies set by corporate IT administrators, learn how connectors are categorized (Business, Non-Business, Blocked), and trace how these boundaries prevent data leakage across environments.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Evaluating administrator environment segregation.
    *   Analyzing the three default DLP connector classification groups.
    *   Differentiating between Business and Non-Business connector designations.
    *   Tracing compiler validation errors when a flow combines connectors across group boundaries.
    *   Reviewing DLP compliance states inside Solution checkers.
*   **Out of Scope:**
    *   Configuring tenant-wide active DLP policies (all lessons will simulate policy boundaries on standard Developer environments using educational scenarios).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 28.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Exfiltration Protection | Corporate workflows must block developers from writing company files to personal cloud services (e.g. personal Gmail/Twitter). | High |
| **BRD-002** | Security Compliance auditing | Tenant administrators must audit active solutions to ensure compliance with company DLP rules. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Connector Classification groups | Admin portals segregate connectors into distinct logical groups (Business, Non-business, Blocked). | High |
| **PRD-002** | DLP Compiler block | The workflow engine refuses to save or run flows that link connectors across Business/Non-business groups. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Solution Assessment | Trainees shall build a compliance test flow inside the solution `EnterpriseInvoiceSolution`. | High |
| **FR-002** | Business Connection | The flow shall include a trigger card using **OneDrive for Business** (classified under Business group). | High |
| **FR-003** | Non-Business Card | The flow shall attempt to execute an action card using a personal connector (e.g., **RSS** or personal Gmail). | High |
| **FR-004** | Compliance Audit | The system shall evaluate the flow structure against simulated DLP boundaries during saves. | High |
| **FR-005** | Compiler Error output | The flow designer shall reject saving if a DLP policy is violated, displaying a policy violation warning. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | Flows flagged for DLP violations must be deactivated automatically by the execution engine. | Run status check |
| **NFR-002** | Stability | DLP policy audits must run in under 5 seconds during solution checker analysis. | Analysis latency check |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | DLP Group Boundary | A single flow cannot combine actions where: <br>`connectorGroup(OneDrive) != connectorGroup(Gmail)`. |
| **TR-002** | Error Schema code | The saving response code for DLP blocks must return: `FlowDlpPolicyViolation`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an IT Security Analyst, I want DLP rules to block exfiltration, so that corporate data is never written to public feeds. | **Given** a flow with OneDrive Business, **When** attempting to send data to a personal connector, **Then** save is blocked. | High | `FR-002`, `FR-003`, `FR-004`, `FR-005` |
| **US-002** | As an Administrator, I want compliance errors displayed clearly in the portal, so that developers know why a flow fails to save. | **Given** a DLP block, **When** checking flow details, **Then** the DLP policy violation warning is shown. | High | `FR-004`, `FR-005` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Connector Grouping** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003` | `US-001` |
| **DLP Save Intercept**  | `BRD-002` | `PRD-002` | `FR-004`, `FR-005`           | `US-002` |

---

### 10. References
*   [Microsoft Learn: Data Loss Prevention (DLP) Policies](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention)
*   [Manage Connector Grouping and Security Boundaries](https://learn.microsoft.com/en-us/power-platform/admin/prevent-data-loss)
 Richmond, USA
