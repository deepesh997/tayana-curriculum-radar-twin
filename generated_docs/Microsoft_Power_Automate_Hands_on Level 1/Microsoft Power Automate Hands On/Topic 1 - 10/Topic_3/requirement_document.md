# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 3: Actions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Actions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the execution, configuration, and testing of **Actions** in Microsoft Power Automate. Trainees will learn the differences between standard built-in actions and connector actions, how data payloads map between action inputs and outputs, and how to configure critical production settings. These settings include adjusting **Run After** configurations to handle task branching, enabling **Secure Inputs/Outputs** to protect credentials, and utilizing **Static Results (mock outputs)** to test flows without triggering live system calls.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Adding standard built-in actions (e.g. `Compose`) and connector actions (e.g. OneDrive `Create file` and `Get file content`).
    *   Inspecting action raw input/output JSON schemas in the run history dashboard.
    *   Configuring **Configure Run After** parameters to run alternative error-handler branches when prior actions fail.
    *   Configuring **Secure Inputs** and **Secure Outputs** inside action settings to obfuscate sensitive passwords/tokens in history logs.
    *   Configuring **Static Results** on cards to return predefined fake payloads for testing.
*   **Out of Scope:**
    *   Setting custom retry values using standard logic apps JSON code views (all configurations must be done in the visual designer).
    *   Using premium custom API connectors without a standard M365 developer sandbox.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topic 1 and Topic 2.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Fault Isolation | Errors in one action must not immediately crash the entire workflow if alternative recovery paths are available. | High |
| **BRD-002** | Security Compliance | Sensitive data (passwords, social security numbers) processed by flows must not be stored in clear-text inside run history logs. | High |
| **BRD-003** | Dry-Run Sandbox Testing | Developers must be able to test workflows using mock payloads without writing actual files to live directories. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Error-Branching Configuration | Users can adjust Run After rules on any card to run on success, failure, skip, or timeout. | High |
| **PRD-002** | Log Obfuscation Settings | Users can toggle Secure Inputs/Outputs in card settings to hide sensitive parameters in the run history. | High |
| **PRD-003** | Mock Card Execution | Users can enable Static Results to bypass real API calls and output standard mock test data. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Input/Output Mapping | The flow shall pass the output payload of `Get file content` directly into the input body of a `Create file` action. | High |
| **FR-002** | Static Result Mocking | The system shall support toggling **Static Result** on the `Get file content` card, returning a predefined text payload. | High |
| **FR-003** | Run After Configuration | The system shall support configuring a `Create file` (error log) action to execute ONLY if the preceding `Create file` (destination document) action fails. | High |
| **FR-004** | Success Branching | The primary folder cleanup action shall execute ONLY if the preceding file creation is successful. | High |
| **FR-005** | Secure Log Toggle | The system shall support enabling **Secure Inputs** and **Secure Outputs** on a `Compose` card containing a mock secret. | High |
| **FR-006** | Log Obfuscation | When Secure Inputs/Outputs are enabled, the portal run history dashboard shall display a padlock symbol and the text `Content not shown due to security policies`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | Under secure logging, no plain-text values of inputs/outputs must be logged in the database run history. | Administrative trace audit |
| **NFR-002** | Test Efficiency | Turning on Static Results must bypass connection handshakes and API endpoint traffic entirely. | Run execution latency |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Static Result Payload | The static mock result JSON for the OneDrive action must contain a base64 encoded text string. |
| **TR-002** | Run After Code Mapping | The designer must compile the workflow configuration with runAfter objects set to `["Failed", "TimedOut", "Skipped"]`. |
| **TR-003** | Secure Logs Flag | The card configuration must include `secureInput: true` and `secureOutput: true` metadata. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Flow Developer, I want to mock connector results, so that I can test parsing logic before connecting real folder endpoints. | **Given** Static Result is enabled on a card, **When** I run the flow, **Then** the card returns the configured mock text. | High | `FR-002` |
| **US-002** | As an Operations Manager, I want failsafe logs, so that if a file copy fails, an error file is written automatically to alert the team. | **Given** a failed copy action, **When** Run After is set to 'has failed', **Then** the error log action executes successfully. | High | `FR-003`, `FR-004` |
| **US-003** | As an InfoSec Auditor, I want sensitive inputs hidden in run logs, so that developers cannot see raw credentials in execution history. | **Given** Secure Inputs is enabled, **When** I inspect the run history, **Then** the inputs values are hidden with a lock icon. | High | `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Failsafe Branching** | `BRD-001` | `PRD-001` | `FR-003`, `FR-004` | `US-002` |
| **Log Obfuscation** | `BRD-002` | `PRD-002` | `FR-005`, `FR-006` | `US-003` |
| **Mock Static Testing** | `BRD-003` | `PRD-003` | `FR-001`, `FR-002` | `US-001` |

---

### 10. References
*   [Microsoft Learn: Customize Action Run After Settings](https://learn.microsoft.com/en-us/power-automate/custom-run-after)
*   [Secure Inputs and Outputs in Power Automate](https://learn.microsoft.com/en-us/power-automate/secure-inputs-outputs)
*   [Test Flows with Static Results](https://learn.microsoft.com/en-us/power-automate/static-results-flows)
