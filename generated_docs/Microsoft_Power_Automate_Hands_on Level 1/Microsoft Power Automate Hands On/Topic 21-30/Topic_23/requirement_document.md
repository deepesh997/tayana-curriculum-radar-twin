# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 23: Connection References

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 23 - Connection References |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the configuration, management, and troubleshooting of **Connection References** in Power Automate. When migrating workflows between environments, connections must be abstracted from the flow JSON definition to prevent deployment crashes. Trainees will learn to create connection references inside solutions, map them to cloud connector actions, and configure credential mappings during solution transport.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Declaring Connection References (OneDrive, Outlook) inside a solution context.
    *   Mapping connection references to flow trigger and action cards.
    *   Differentiating between Connection instances (credentials) and Connection References (solution pointers).
    *   Customizing connection references names and schema keys.
    *   Updating connection references in target environments during imports.
*   **Out of Scope:**
    *   Using connection references inside non-solution flows (references require solution context).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 22.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Secure ALM Portability | Solution release packages must decouple user credentials from code files to ensure transportability between staging and prod. | High |
| **BRD-002** | Centralized Credential Updates | System integrations must support shifting authorization tokens globally without opening and re-saving individual workflows. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Connection Abstraction Layer | Flows reference abstract connection keys that map to connection instances at the environment level. | High |
| **PRD-002** | Import Connection Mapping Wizard| The import wizard prompts deployment engineers to authenticate target connections before initializing flows. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Reference Creation | The solution shall support creating a Connection Reference card (OneDrive/Outlook). | High |
| **FR-002** | Custom Schema Key | The connection reference shall expose display names and custom schema keys (e.g. `tr_shared_onedrive`). | High |
| **FR-003** | Flow Association | The cloud flow shall execute triggers and actions linked to the connection reference component. | High |
| **FR-004** | Solution Export Packaging| The exported solution package shall bundle the connection reference metadata without containing raw user passwords. | High |
| **FR-005** | Import Association | The import wizard shall resolve connection references, linking them to valid target connections in the environment. | High |
| **FR-006** | Global Credential Switch | Editing the reference's target connection shall update all linked flows instantly without re-saving. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | Connection references must never expose plain-text passwords or OAuth refresh keys in XML configuration code. | Code audit validation |
| **NFR-002** | Performance | The connection reference indirection layer must introduce zero measurable runtime call latency. | Run history audit |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Connection Schema | The solution schema component prefix must compile as: `tr_shared_onedriveforbusiness`. |
| **TR-002** | Flow Reference Bind | Flow actions must map connection bindings to: `connectionReferenceSignatures` JSON arrays. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Release Engineer, I want connection references used on all flows, so that staging packages import without re-authorizing cards. | **Given** a flow containing connection references, **When** imported to production, **Then** I map the prod connection once. | High | `FR-001`, `FR-003`, `FR-004`, `FR-005` |
| **US-002** | As an IT Administrator, I want to update account credentials in a single place, so that password resets do not break 20 separate flows. | **Given** a reference linking 20 flows, **When** target connection is changed, **Then** all 20 flows update dynamically. | High | `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Connection Abstraction**    | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **Centralized Credential Sync**| `BRD-002` | `PRD-002` | `FR-005`, `FR-006`                     | `US-002` |

---

### 10. References
*   [Microsoft Learn: Connection References in Power Platform Solutions](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-connection-references)
*   [Troubleshoot Connection Mapping Failures during Solution Imports](https://learn.microsoft.com/en-us/power-platform/alm/alm-connection-references)
 Richmond, USA
