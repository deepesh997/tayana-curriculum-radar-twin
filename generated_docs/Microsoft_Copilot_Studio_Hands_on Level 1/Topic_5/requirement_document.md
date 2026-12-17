# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 5: Leave Request & HR Assistant with Adaptive Cards

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Leave Request & HR Assistant with Adaptive Cards |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to build an interactive **Leave Request & HR Assistant** in Microsoft Copilot Studio. The copilot captures leave dates using system entities, computes total requested days, renders an interactive **Adaptive Card** for confirmation, triggers a cloud approval workflow in Microsoft Teams, and reports the manager's decision back to the employee.

#### 2.2 Project Scope
* **In Scope:**
  * Capturing start date and end date using the `Date and time` system entity.
  * Capturing leave type (Vacation, Sick, Personal) and reason.
  * Validating that End Date is greater than or equal to Start Date.
  * Designing a custom **Adaptive Card JSON template** with dynamic Power Fx property bindings.
  * Developing a Power Automate flow that triggers a Teams approval action (`Start and wait for an approval`).
  * Ingesting the approval outcome (`Approved` / `Rejected`) and manager notes into the conversation.
* **Out of Scope:**
  * Direct payroll / SAP HR ERP database synchronization.
  * Multi-level executive board approvals.

---

### 3. Prerequisites & Environment Setup
* Copilot Studio and Power Automate in a unified Power Platform environment.
* Microsoft Teams account enabled for Approvals.
* Adaptive Cards Designer reference (`https://adaptivecards.io/designer/`).

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Leave Request Self-Service** | Transitioning leave submission from email forms to conversational AI reduces approval turnaround by 60%. | High |
| **BRD-002** | **Rich Visual Confirmation** | Visual cards eliminate date ambiguity and ensure employees review their booking details before managerial submission. | High |
| **BRD-003** | **Integrated Manager Governance** | Managers must be able to review and approve time off directly within Microsoft Teams without opening secondary portals. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Intelligent Date Gathering** | Bot must prompt for start date and end date, converting natural language (e.g. *"next Monday"*) to formal dates. | High |
| **PRD-002** | **Logical Date Validation** | Bot must reject end dates earlier than start dates and prompt for re-entry. | High |
| **PRD-003** | **Interactive Adaptive Card** | Bot must render an Adaptive Card displaying leave type, start/end dates, total business days, and a confirmation button. | High |
| **PRD-004** | **Teams Approval Routing** | Cloud flow must send an actionable approval card to the manager's Teams channel or personal chat. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Entity Extraction | System shall extract `Date and time` entities into variables `varStartDate` and `varEndDate`. | High |
| **FR-002** | Condition Validation | Condition node shall verify `varEndDate >= varStartDate`. If false, display error and loop to re-enter. | High |
| **FR-003** | Adaptive Card Render | The system shall render an Adaptive Card JSON template with a title, FactSet (Dates, Type, Reason), and submit action. | High |
| **FR-004** | Approval Flow Trigger | Flow shall accept parameters: `EmployeeEmail`, `ManagerEmail`, `LeaveType`, `StartDate`, `EndDate`, `Reason`. | High |
| **FR-005** | Teams Approval Action | Flow shall execute `Start and wait for an approval` (Approval type: `Approve/Reject - First to respond`). | High |
| **FR-006** | Status Return | Flow shall return output parameters `Outcome` (Approved/Rejected) and `ApproverComments`. | High |
| **FR-007** | Employee Confirmation | Copilot shall display outcome-specific message: Approved displays celebratory message; Rejected displays explanation and manager comments. | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Mobile Responsiveness | Adaptive Card layout shall resize gracefully on both desktop and mobile Microsoft Teams clients. | Teams Mobile Emulation |
| **NFR-002** | Approval Timeout | The synchronous cloud flow wait action shall handle manager response within designated session limits. | Flow Run Monitor |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Adaptive Card Schema | Adaptive Card Schema Version 1.5 |
| **TR-002** | Approval Connector | Microsoft Approvals Connector (`Approvals - Start and wait for an approval`) |
| **TR-003** | Formula Language | Power Fx expressions for string interpolation and date formatting |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As an** employee,  
* **I want to** book 3 days of vacation time through the copilot,  
* **So that** an approval request is automatically submitted to my supervisor.

**Acceptance Criteria:**
* **AC-001.1:** The copilot asks for dates, captures them accurately, and displays an Adaptive Card summary.
* **AC-001.2:** Upon user confirmation, an approval alert appears in the manager's Teams activity feed.
* **AC-001.3:** Once the manager approves, the copilot informs the employee.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** The testing tenant has Microsoft Teams and Approvals app provisioned.
* **Dependencies:** Approvals database created in the environment Dataverse instance.
* **Risks:** Manager takes longer than synchronous timeout to respond. *Mitigation: For training, manager approves within 60 seconds; in production, asynchronous flow notification pattern is used.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-002** | **US-001** | `TC-05-01` |
| **BRD-002** | **PRD-003** | **FR-003** | **US-001** | `TC-05-02` |
| **BRD-003** | **PRD-004** | **FR-004, FR-005** | **US-001** | `TC-05-03` |
| **BRD-001** | **PRD-004** | **FR-006, FR-007** | **US-001** | `TC-05-04` |
