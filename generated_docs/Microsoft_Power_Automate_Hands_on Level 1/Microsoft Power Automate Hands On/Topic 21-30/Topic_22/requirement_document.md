# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 22: Environment Variables

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 22 - Environment Variables |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through parameterizing solution assets using **Environment Variables**. Trainees will learn how to declare environment variable schemas (defining names, data types, default values, and current values), reference these variables dynamically inside flow triggers and actions, and customize values during deployment to abstract configurations from code.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Declaring Environment Variables (string type) inside a Solution context.
    *   Defining **Default Value** parameters (fallback configurations).
    *   Defining **Current Value** parameters (environment-specific overrides).
    *   Referencing environment variable tokens dynamically inside OneDrive action properties.
    *   Modifying environment variable values during solution import routines.
*   **Out of Scope:**
    *   Querying environment variables programmatically via C# plugin code.
    *   Connecting variables to premium Dataverse entities (variables will target standard flow configurations only).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 21.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Parameterized Deployments | Workflow settings (such as folder paths, email targets) must be abstracted into configurable parameters to simplify deployments. | High |
| **BRD-002** | Secure Configuration Management | Production target folder configurations must remain hidden from development environment code repositories. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Solution Parameter Registry | Users can declare dynamic config variables (text, numbers, JSON) that persist outside individual flow cards. | High |
| **PRD-002** | Import-Time Customization | The solution import engine prompts administrators to input current value parameters at the boundary. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Variable Declaration | The solution shall support creating an Environment Variable named `TargetFolder` (string). | High |
| **FR-002** | Default Definition | The variable shall support a **Default Value** set to `/PowerAutomateWork/Dev/`. | High |
| **FR-003** | Current Override | The variable shall support a **Current Value** set to `/PowerAutomateWork/Prod/` (overriding default). | High |
| **FR-004** | Dynamic Flow Reference | The cloud flow shall reference the environment variable token in its folder path input card. | High |
| **FR-005** | Output Compilation | The flow shall execute OneDrive create file using the folder path resolved dynamically from the variable. | High |
| **FR-006** | Import Prompting | Exporting the solution shall strip the Current Value, forcing target environments to prompt for the path. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Portability | Changing the environment variable current value must update the flow execution folder path without editing flow cards. | Logic trace verification |
| **NFR-002** | Integrity | The system must prevent saving environment variables with data types mismatching their definition. | Save validation |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Schema Parameters | The variable display name must be `tr_TargetFolder` (type: text/string). |
| **TR-002** | Flow Token Reference | The flow parameter JSON schema must link: <br>`@parameters('tr_TargetFolder (tr_TargetFolder)')` |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a DevOps Engineer, I want target folders parameterized, so that I can redirect file sync locations dynamically during UAT. | **Given** an environment variable referencing a path, **When** current value is edited, **Then** files write to the new path. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004`, `FR-005` |
| **US-002** | As an Administrator, I want to define default fallbacks, so that if no local value is set, the system uses dev paths. | **Given** no current value is set, **When** flow executes, **Then** files write to the default path `/Dev/`. | High | `FR-002`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Solution Parameterization** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004`, `FR-005` | `US-001` |
| **Import-Time Prompts**       | `BRD-002` | `PRD-002` | `FR-006`                                         | `US-002` |

---

### 10. References
*   [Microsoft Learn: Use Environment Variables in Solutions](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Parameterize Cloud Flows using Solution Environment Variables](https://learn.microsoft.com/en-us/power-automate/use-environment-variables-in-flows)
 Richmond, USA
