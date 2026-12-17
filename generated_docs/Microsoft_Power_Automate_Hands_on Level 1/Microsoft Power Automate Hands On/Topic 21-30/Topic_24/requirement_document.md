# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 24: Security

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 24 - Security |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through securing data inside Power Automate workflows. Trainees will study security governance rules, specifically **Secure Inputs** and **Secure Outputs** features on action settings. The course covers how to prevent passwords, API keys, and sensitive personally identifiable information (PII) from being recorded in plaintext inside flow run history execution logs.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Toggling **Secure Inputs** to **On** inside action card settings.
    *   Toggling **Secure Outputs** to **On** inside action card settings.
    *   Verifying log trace masks inside run history logs.
    *   Understanding the risks of logging sensitive data to text files or email bodies.
*   **Out of Scope:**
    *   Managing enterprise Entra ID credential policies or configuring vault infrastructure (focused on *flow-level data security configuration*).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 23.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Data Privacy Compliance | workflows must prevent sensitive client records and authentication keys from being visible to support staff auditing run histories. | High |
| **BRD-002** | Zero-Leak Audits | Internal and external security auditors must verify that passwords are masked at all boundary transitions. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Input Masking Settings | Developers can toggle input/output security properties on individual actions to mask data streams. | High |
| **PRD-002** | Log Warning Redaction | The execution trace engine redacts secure payloads, rendering a security warning block instead of plaintext JSON. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Trigger Prompt | The flow shall trigger manually, prompting inputs: `Username` (text) and `Password` (text). | High |
| **FR-002** | Secret Processing | The flow shall execute a `Compose` card containing the password value. | High |
| **FR-003** | Secure Input Lock | The Compose card settings shall support **Secure Inputs** turned **On**. | High |
| **FR-004** | Secure Output Lock | The Compose card settings shall support **Secure Outputs** turned **On**. | High |
| **FR-005** | OneDrive Write | The flow shall write a log to OneDrive `/PowerAutomateWork/SecurityLogs/`. | High |
| **FR-006** | File Secure Binds | The OneDrive file action shall also support **Secure Inputs** turned **On** to mask data transfer. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | Run history execution logs must redact secure parameters completely, rendering: `Content not shown due to security configuration.` | Log trace check |
| **NFR-002** | Stability | Enabling secure inputs/outputs must not alter expression calculations or break dynamic content data downstream. | Logic check |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Settings JSON Bind | The action card configuration schema must specify: <br>`"secureInput": true` and `"secureOutput": true`. |
| **TR-002** | Mask Target Value | The redacted outputs in run traces must hide both headers and body keys. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Security Officer, I want passwords masked inside run history traces, so that support analysts cannot see credentials. | **Given** secure inputs is ON, **When** checking run histories, **Then** password text shows as a redacted block. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As an Operator, I want secure files written to OneDrive, so that the file contents are masked during transfer traces. | **Given** a secure OneDrive action, **When** checking execution logs, **Then** inputs are masked. | High | `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Payload Redaction** | `BRD-001` | `PRD-002` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Secure File Writing**| `BRD-002` | `PRD-001` | `FR-005`, `FR-006`                     | `US-002` |

---

### 10. References
*   [Microsoft Learn: Secure Inputs and Outputs in Cloud Flows](https://learn.microsoft.com/en-us/power-automate/secure-inputs-outputs-flow-run-history)
*   [Data Privacy and Encryption in Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/security/data-privacy-compliance)
 Richmond, USA
