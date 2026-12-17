# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 21: Solutions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 21 - Solutions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through **Solutions** inside the Power Platform. Trainees will study Application Lifecycle Management (ALM) concepts, differentiate between Managed and Unmanaged solutions, and practice bundling workflows, connection references, and environment variables into a single transportable package for deployment across development, testing, and production environments.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Creating a new Solution container inside the Power Apps portal.
    *   Adding existing cloud flows, connection references, and environment variables to a solution.
    *   Exporting a solution as an **Unmanaged** zip package (for backup/further development).
    *   Exporting a solution as a **Managed** zip package (for production deployment).
    *   Importing solution zip files into target environments and mapping connection parameters.
*   **Out of Scope:**
    *   Writing customized code plug-ins (solutions will package standard configuration elements only).
    *   Setting up Azure DevOps or GitHub automated pipelines (the module focuses on *manual solution operations*).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 20.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Standardized Release Management | Workflows must be packaged, versions-controlled, and transported across environments without manual card configuration. | High |
| **BRD-002** | Production Code Lock | Deployments in production environments must be locked to prevent citizen developers from modifying active systems. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Solutions Sandbox Wrapper | Users can group multiple interrelated assets (flows, configs) into a single entity to trace dependencies. | High |
| **PRD-002** | Managed Release Lock | Deployments designated as managed cannot be edited inside the target environment details panel. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Solution Creation | The portal shall support creating a Solution container defining: `Display name`, `Name` (schema), and `Publisher`. | High |
| **FR-002** | Asset Inclusion | The system shall support adding components: `Cloud Flow`, `Connection Reference`, and `Environment Variable`. | High |
| **FR-003** | Dependency Check | The system shall check dependencies before export, alerting users of any missing connections. | High |
| **FR-004** | Export Options | The portal shall allow exporting the solution as `Unmanaged` or `Managed` zip packages. | High |
| **FR-005** | Import Configuration | The portal shall allow importing solution zip files, forcing mapping inputs for connection references. | High |
| **FR-006** | Version Increment | The system shall prompt the developer to increment the version number (e.g. `1.0.0.1`) during export. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Reliability | Managed solutions must enforce strict read-only lockouts on flow configurations in target environments. | Flow editor audit |
| **NFR-002** | Portability | Zip files exported must compile under standard XML format definitions compatible with target Power Platform environments. | Import verification checks |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Publisher Definition | The publisher prefix must be customized (e.g. `tr_` representing Trainee). |
| **TR-002** | Solution Zip Structure | The zip package must bundle: `customizations.xml`, `solution.xml`, and folder references. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Release Manager, I want to export our workflow as a managed package, so that users in the target environment do not alter it. | **Given** a finished solution, **When** exported as Managed and imported, **Then** edit buttons are locked. | High | `FR-004`, `FR-005` |
| **US-002** | As an Automation Architect, I want dependencies validated before export, so that we prevent missing action references at deployment. | **Given** a flow containing OneDrive actions, **When** adding components, **Then** connection references are added automatically. | High | `FR-002`, `FR-003` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Release Management** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-006` | `US-002` |
| **Managed Lockout**    | `BRD-002` | `PRD-002` | `FR-004`, `FR-005`                     | `US-001` |

---

### 10. References
*   [Microsoft Learn: Solutions in Power Platform](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm)
*   [Managed and Unmanaged Solutions Comparison Guide](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/managed-unmanaged-solutions)
 Richmond, USA
