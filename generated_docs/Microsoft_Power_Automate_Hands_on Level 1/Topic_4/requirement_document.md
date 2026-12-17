# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 4: Dynamic Content

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - Dynamic Content |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through mastering **Dynamic Content** inside Power Automate cloud workflows. Trainees will learn how data outputs from trigger events and prior action steps are passed as dynamic tokens, how these values are formatted in the backend, how to parse nested attributes within JSON output properties, and how to write explicit logic references to access output keys when the designer dynamic panel hides the required tokens.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Mapping standard dynamic content tokens (e.g. file properties and content) across OneDrive action steps.
    *   Evaluating JSON object models and identifying the paths to nested keys.
    *   Writing explicit reference formulas (e.g. `outputs('Action_Name')?['body/Property']`) to access attributes when dynamic tokens are missing from the panel.
    *   Consolidating dynamic values from multiple actions into a unified email notification body.
*   **Out of Scope:**
    *   Writing complex javascript parsers (all parsing must be done using standard workflow expression references).
    *   Connecting Premium Custom Connector payloads.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 3.
*   A valid M365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Multi-System Data Continuity | Automation flows must transport key details (file names, paths, sizes) dynamically between file triggers and communication connectors. | High |
| **BRD-002** | Resilient Parsing | Workflows must support retrieving hidden or nested JSON properties to prevent integration roadblocks when designer panels fail to load tokens. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Visual Token Insertion | Users can search, filter, and select dynamic parameters from preceding actions in a dedicated helper window. | High |
| **PRD-002** | Expression-Based Reference | Users can manually write references to extract nested values within complex JSON payloads. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Automated Storage Monitor | The flow shall trigger automatically when a file is uploaded to OneDrive folder `/PowerAutomateWork/DynamicIncoming/`. | High |
| **FR-002** | Metadata Extraction | The OneDrive connector shall retrieve file properties (Name, Path, Size, Last Modified). | High |
| **FR-003** | Visual Dynamic Mapping | The flow shall map the `Name` and `Path` tokens into a `Compose` card using the visual designer. | High |
| **FR-004** | Explicit Output Access | The flow shall use manual expression mapping to extract the `Size` property from the OneDrive trigger outputs (`triggerOutputs()?['body/Size']`). | High |
| **FR-005** | Notification Assembly | The flow shall assemble the extracted properties and send an email report containing the filename, size, and location metadata. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | The dynamic parameter resolution must occur instantaneously during flow runtime (under 1 second). | Run history trace |
| **NFR-002** | Reliability | Accessing outputs via manual expressions must be case-insensitive to whitespace in action names (replacing spaces with underscores). | Syntax validation check |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Dynamic JSON Path | Explicit references must follow the pattern: `outputs('Action_Name')?['body/Property']` or `body('Action_Name')?['Property']`. |
| **TR-002** | Action Naming Rule | If action names contain spaces, the expression compiler requires replacing spaces with underscores: e.g. `outputs('Get_file_metadata')?['body/Size']`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Flow Creator, I want to insert dynamic variables visually, so that I can configure actions quickly without writing code. | **Given** a text input field, **When** I click the dynamic panel, **Then** I can select tokens like File Name and Path. | High | `FR-003` |
| **US-002** | As an Integration Engineer, I want to reference properties manually, so that I can access properties when the visual designer fails to list the tokens. | **Given** a hidden property (e.g. Size), **When** I write a manual output expression, **Then** the value is successfully evaluated at runtime. | High | `FR-004` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Visual Mapping** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-005` | `US-001` |
| **Manual Referencing** | `BRD-002` | `PRD-002` | `FR-004` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Use Dynamic Content in Cloud Flows](https://learn.microsoft.com/en-us/power-automate/use-dynamic-content)
*   [Reference Action Outputs in Workflow Definition Language](https://learn.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference#actions)
