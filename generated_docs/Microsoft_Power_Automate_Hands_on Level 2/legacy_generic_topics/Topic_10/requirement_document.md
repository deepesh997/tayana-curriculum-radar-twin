# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Build a Parent–Child Flow Architecture

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 10 - Build a Parent–Child Flow Architecture |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and building a **Parent–Child Flow Architecture** in Microsoft Power Automate. Trainees will design reusable **Child Flows** that encapsulate discrete business logic (email notification, SharePoint logging, and data validation), expose typed **input and output parameters**, and invoke those Child Flows from multiple **Parent Flows** using the **Run a Child Flow** action. The solution demonstrates centralized business logic, modular composition, error propagation, and scalable enterprise automation design principles.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Building three **Child Flows** (instant, manually triggered solution flows) inside a Power Platform **Solution**:
        *   **Child Flow 1 – `CF_SendNotification`**: Accepts `RecipientEmail` (string) and `MessageBody` (string) as inputs; sends an email; returns `NotificationStatus` (string) as output.
        *   **Child Flow 2 – `CF_LogToSharePoint`**: Accepts `EventTitle` (string), `EventDetails` (string), and `EventType` (string) as inputs; creates an item in SharePoint list `WorkflowLogs`; returns `LogItemID` (integer) as output.
        *   **Child Flow 3 – `CF_ValidateEmployeeData`**: Accepts `EmployeeName` (string) and `EmployeeEmail` (string) as inputs; validates non-empty fields and email format; returns `IsValid` (boolean) and `ValidationMessage` (string) as outputs.
    *   Building two **Parent Flows** that invoke all three Child Flows with parameters:
        *   **Parent Flow 1 – `PF_NewEmployeeOnboarding`**: Triggered manually; validates employee data, logs the onboarding event, and sends a welcome notification.
        *   **Parent Flow 2 – `PF_EmployeeExitProcess`**: Triggered manually; logs the exit event, sends an exit confirmation notification.
    *   Pre-creating the SharePoint Online list `WorkflowLogs` with required columns.
    *   Demonstrating **error propagation**: Child Flow failures surface as failures in the Parent Flow run history.
    *   All flows must reside in the same **Solution** to enable Child Flow discovery.
*   **Out of Scope:**
    *   Building fully automated triggers (e.g., SharePoint list item triggers or HTTP webhooks) for Parent Flows in this module.
    *   Premium connector licensing beyond the HTTP/Child Flow mechanism itself.
    *   Cross-environment Child Flow invocation.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 9**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled), SharePoint Online, and access to the **Solutions** area in Power Platform.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Reusable Notification Logic | Notification workflows must be built once and reused across onboarding, offboarding, and other HR processes without duplicating actions. | High |
| **BRD-002** | Centralized Audit Logging | All business process events must be logged to a single SharePoint registry by a single reusable logging flow. | High |
| **BRD-003** | Standardized Data Validation | Employee data validation rules must be centralized so all parent processes enforce identical business rules. | High |
| **BRD-004** | Modular Process Design | Business processes (onboarding, exit) must be composed from reusable building blocks, reducing maintenance overhead. | High |
| **BRD-005** | Transparent Error Visibility | Failures in any reusable component must surface in the parent process run history for rapid diagnosis. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Notification Child Flow | Delivers email alerts from any parent process using a single, centrally maintained notification flow. | High |
| **PRD-002** | SharePoint Logging Child Flow | Records any business event to a central audit list from any parent flow using a single call. | High |
| **PRD-003** | Validation Child Flow | Enforces consistent employee data validation rules across all HR automation processes. | High |
| **PRD-004** | Onboarding Parent Flow | Orchestrates new employee setup by composing validation, logging, and notification child flows. | High |
| **PRD-005** | Exit Process Parent Flow | Orchestrates employee exit by composing logging and notification child flows. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Solution Container | All flows (Child and Parent) must be created inside a single named Power Platform Solution. | High |
| **FR-002** | CF_SendNotification – Inputs | The flow shall expose two string input parameters: `RecipientEmail` and `MessageBody`. | High |
| **FR-003** | CF_SendNotification – Logic | The flow shall send an email (V2) to `RecipientEmail` with body `MessageBody`. | High |
| **FR-004** | CF_SendNotification – Output | The flow shall return a string output `NotificationStatus` with value `Sent` on success. | High |
| **FR-005** | CF_LogToSharePoint – Inputs | The flow shall expose three string input parameters: `EventTitle`, `EventDetails`, `EventType`. | High |
| **FR-006** | CF_LogToSharePoint – Logic | The flow shall create a new item in the SharePoint list `WorkflowLogs` using the input parameters. | High |
| **FR-007** | CF_LogToSharePoint – Output | The flow shall return an integer output `LogItemID` containing the newly created SharePoint item ID. | High |
| **FR-008** | CF_ValidateEmployeeData – Inputs | The flow shall expose two string input parameters: `EmployeeName` and `EmployeeEmail`. | High |
| **FR-009** | CF_ValidateEmployeeData – Logic | The flow shall validate that `EmployeeName` is not empty, and `EmployeeEmail` contains `@` and `.`. | High |
| **FR-010** | CF_ValidateEmployeeData – Output | The flow shall return boolean `IsValid` and string `ValidationMessage`. | High |
| **FR-011** | PF_NewEmployeeOnboarding | The parent flow shall invoke CF_ValidateEmployeeData, then conditionally invoke CF_LogToSharePoint and CF_SendNotification. | High |
| **FR-012** | PF_EmployeeExitProcess | The parent flow shall invoke CF_LogToSharePoint and CF_SendNotification with exit-specific parameters. | High |
| **FR-013** | Error Propagation | If any Child Flow fails (e.g., SharePoint unavailable), the Parent Flow run must reflect a failed status. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Reusability | Each Child Flow must be invocable from at least two different Parent Flows without modification. | Design review |
| **NFR-002** | Maintainability | Business logic changes (e.g., email template) must only require editing the relevant Child Flow. | Design review |
| **NFR-003** | Performance | Each parent flow run (including all child flow calls) must complete within 2 minutes. | Run duration check |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint List Schema – `WorkflowLogs`):**
    *   `Title` (Event Title), `EventDetails` (Multiple lines of text), `EventType` (Choice: Onboarding / Exit / General), `TriggeredBy` (Text), `EventTime` (Date and Time).
*   **TR-002 (Child Flow Trigger):** All Child Flows must use the **Manually trigger a flow** trigger with **User input** parameters defined.
*   **TR-003 (Output Response):** Child Flows must use the **Respond to a Power App or flow** action to return output values to the Parent Flow.
*   **TR-004 (Parent Flow Invocation):** Parent Flows must use the **Run a Child Flow** action (requires Premium; flows must be in the same Solution).
*   **TR-005 (Validation Expression):**
    *   Name not empty: `not(empty(triggerBody()?['text']))`
    *   Email contains `@`: `contains(triggerBody()?['text_1'], '@')`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an HR Automation Engineer, I want a reusable notification flow, so that I don't duplicate email logic in every HR process. | **Given** a Parent Flow invokes CF_SendNotification, **When** the child flow runs, **Then** an email is sent and `NotificationStatus = Sent` is returned. | High | `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As a Compliance Manager, I want all business events logged to a central SharePoint list, so that I can audit all automated processes from one location. | **Given** any Parent Flow invokes CF_LogToSharePoint, **When** the child flow runs, **Then** a new item appears in `WorkflowLogs`. | High | `FR-005`, `FR-006`, `FR-007` |
| **US-003** | As an HR Admin, I want employee data validated before onboarding automation runs, so that invalid entries are caught before triggering downstream processes. | **Given** an invalid email is provided, **When** CF_ValidateEmployeeData runs, **Then** `IsValid = false` and a descriptive `ValidationMessage` is returned. | High | `FR-008`, `FR-009`, `FR-010` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **CF_SendNotification** | `BRD-001` | `PRD-001` | `FR-002`, `FR-003`, `FR-004` | `US-001` |
| **CF_LogToSharePoint** | `BRD-002` | `PRD-002` | `FR-005`, `FR-006`, `FR-007` | `US-002` |
| **CF_ValidateEmployeeData** | `BRD-003` | `PRD-003` | `FR-008`, `FR-009`, `FR-010` | `US-003` |
| **PF_NewEmployeeOnboarding** | `BRD-004` | `PRD-004` | `FR-011` | `US-001`, `US-002`, `US-003` |
| **PF_EmployeeExitProcess** | `BRD-004` | `PRD-005` | `FR-012` | `US-001`, `US-002` |
| **Error Propagation** | `BRD-005` | — | `FR-013` | — |

---

### 10. References
*   [Run a Child Flow – Power Automate Documentation](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [Respond to a Power App or flow action](https://learn.microsoft.com/en-us/power-automate/flow-run-actions#respond-to-a-power-app-or-flow)
*   [Power Platform Solutions Overview](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm)
*   [SharePoint Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
*   [Send an email (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/office365/#send-an-email-(v2))
