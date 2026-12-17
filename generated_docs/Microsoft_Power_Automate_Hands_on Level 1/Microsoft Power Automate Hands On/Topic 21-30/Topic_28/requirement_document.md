# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 28: Co-authoring & Sharing

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 28 - Co-authoring & Sharing |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through **Co-authoring & Sharing** cloud flows. Trainees will study ownership governance, learn how to add co-owners (users or Entra ID security groups) to share editing privileges, configure **Run-only users** permissions on button-triggered flows, and analyze the security risks associated with sharing connections.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Adding users or security groups as Co-owners on cloud flows.
    *   Configuring **Run-only users** settings for instant flows.
    *   Comparing the security boundaries of: "Provided by run-only user" vs "Use this connection".
    *   Adding flows to Microsoft Teams environments to enable group management.
    *   Auditing connection usage inside shared flows.
*   **Out of Scope:**
    *   Configuring complex tenant-wide administrative sharing restrictions (handled in DLP and environment governance).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 27.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Team Collaboration | Automation assets must support multi-developer co-authoring to prevent single-point-of-failure risks. | High |
| **BRD-002** | Execution Security Governance | Button-triggered workflows run by end-users must execute safely without leaking developer access tokens. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Shared Flow Ownership | Multiple users can edit, inspect run logs, and manage connections on shared (Team) flows. | High |
| **PRD-002** | Run-Only Authorization Config | Flow owners can specify whether run-only users execute actions using their own logins or shared profiles. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Co-owner Assignment | The portal shall allow adding co-owners (users) to convert a personal flow into a shared Team flow. | High |
| **FR-002** | Warning Validation | The portal shall display a security warning notifying users that co-owners can access shared connection tokens. | High |
| **FR-003** | Run-Only Config | The flow details page shall display a **Run-only users** configuration block for manual button triggers. | High |
| **FR-004** | User Token delegation | The system shall support setting the OneDrive connection to "Provided by run-only user". | High |
| **FR-005** | Shared Profile Map | The system shall support setting the Outlook connection to "Use this connection (Owner)". | High |
| **FR-006** | File Sync Logger | The flow shall execute OneDrive file creation and Outlook mail dispatch based on the mapped auth rules. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | Run-only users must not be able to modify the flow logic or view connection credential passwords. | Security audit |
| **NFR-002** | Usability | Converting a flow to a Team flow must occur instantly without requiring code compilation. | Sharing latency check |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Shared Flow Object | The flow schema resource type must transition from: `Microsoft.Flow/flows` to shared status. |
| **TR-002** | Run-Only JSON schema | The action user access schema must map connection parameters: `allowedUsers` and `invitation` objects. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Flow Developer, I want to add a co-owner to my flow, so that my teammates can maintain the workflow when I am on vacation. | **Given** a personal flow, **When** I add a co-owner, **Then** the flow appears in their "Shared with me" tab. | High | `FR-001`, `FR-002` |
| **US-002** | As an IT Admin, I want users to run flows using their own OneDrive accounts, so that files are logged under their names. | **Given** a button-triggered flow, **When** set to "Provided by run-only user", **Then** the OneDrive action uses the run-only user's token. | High | `FR-003`, `FR-004`, `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Team Collaboration**    | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`                     | `US-001` |
| **Run-Only Permissions**  | `BRD-002` | `PRD-002` | `FR-003`, `FR-004`, `FR-005`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Share a Cloud Flow with Co-Owners](https://learn.microsoft.com/en-us/power-automate/share-buttons)
*   [Configure Run-Only User Permissions for Instant Flows](https://learn.microsoft.com/en-us/power-automate/run-only-user-permissions)
 Richmond, USA
