# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 10: Connectors

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - Connectors |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the configuration, governance, and architecture of **Connectors** in Microsoft Power Automate. Connectors act as API wrappers enabling cloud flows to talk to disparate services. Trainees will implement a multi-system pipeline using standard M365 connectors (OneDrive, Outlook, Forms) and Excel Online. Trainees will study the structural differences between Standard, Premium, and Custom connectors, connection security, connection references, and administrative Data Loss Prevention (DLP) policies.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Authenticating and managing Connection instances inside the Power Platform.
    *   Leveraging Microsoft Forms, Excel Online, OneDrive, and Outlook in a single workflow.
    *   Configuring **Connection References** inside Solutions to ensure transportability between environments.
    *   Differentiating between Standard, Premium, and Custom connector categories.
    *   Analyzing Data Loss Prevention (DLP) policies and their effect on connector execution.
*   **Out of Scope:**
    *   Building custom connector definitions from raw OpenAPI Swagger files (Custom connector creation is out of scope).
    *   Connecting premium instances (SQL, Dataverse) requiring paid subscriptions.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 9.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Cross-App Integration | Systems must connect form responses, spreadsheets, files, and email notification platforms seamlessly. | High |
| **BRD-002** | Security & Compliance | Organization workflows must comply with company Data Loss Prevention (DLP) security rules to prevent leaks. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Unified OAuth Handshakes | Connectors establish secure API channels using standard user SSO or OAuth credential tokens. | High |
| **PRD-002** | Solution Connection References | Connection details are abstracted into connection references for dynamic deployment. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Forms Trigger | The flow shall trigger automatically when a user submits a Microsoft Form response. | High |
| **FR-002** | Excel Row Read | The flow shall query an Excel spreadsheet table to search for records matching the form input. | High |
| **FR-003** | OneDrive File Write | The flow shall write a text file to `/PowerAutomateWork/ConnectorsLogs/` containing the consolidated details. | High |
| **FR-004** | Outlook Mail Dispatch | The flow shall dispatch an email confirmation containing the processed receipt details. | High |
| **FR-005** | Solution References | All flow cards (Forms, Excel, OneDrive, Outlook) shall utilize **Connection References** instead of direct connection credentials. | High |
| **FR-006** | DLP Compliance Check | The flow shall compile and execute successfully, verifying that no DLP policy block prevents data movement. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | Connection credentials must be stored securely inside Entra ID (Azure AD) and never exposed in flow code views. | Security audit |
| **NFR-002** | Reliability | Connector operations must handle API throttling (rate limits) dynamically using standard retries. | Connector settings |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Connection References | The Solution must bundle `Connection References` for: OneDrive, Excel Online, Forms, and Outlook. |
| **TR-002** | Excel Schema Definition | The target Excel file must contain a formatted table with columns: `TaskName`, `Owner`, and `Status`. |
| **TR-003** | OAuth Lifecycle | Connection authorization tokens must refresh automatically without developer manual intervention. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an IT Admin, I want flows to use Connection References, so that I can import solutions to production without re-authenticating cards manually. | **Given** a Solution containing connection references, **When** imported, **Then** I map connections at the solution level. | High | `FR-005` |
| **US-002** | As an Operations Clerk, I want Forms, Excel, OneDrive, and Outlook linked, so that customer inquiries are logged and emailed automatically. | **Given** a new Form response, **When** processed, **Then** Excel is read, a file is saved in OneDrive, and email is dispatched. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Cross-App Sync** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-002` |
| **Solution ALM References**| `BRD-002` | `PRD-002` | `FR-005`, `FR-006` | `US-001` |

---

### 10. References
*   [Microsoft Learn: Connectors in Power Automate](https://learn.microsoft.com/en-us/connectors/connectors)
*   [Connection References in Power Platform Solutions](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-connection-references)
*   [Data Loss Prevention (DLP) Policies Guide](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention)
