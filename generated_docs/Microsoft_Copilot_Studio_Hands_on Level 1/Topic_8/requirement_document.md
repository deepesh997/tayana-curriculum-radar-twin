# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 8: Employee Onboarding & Task Assistant

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Employee Onboarding & Task Assistant |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to develop an **Employee Onboarding & Task Assistant** in Microsoft Copilot Studio. The assistant guides new hires through an interactive Day-1 to Week-1 onboarding checklist, branches into specialized tracks based on department (Engineering vs. Sales vs. Operations), and triggers a Power Automate flow to provision actionable onboarding tasks in a tracking list and notify their hiring manager.

#### 2.2 Project Scope
* **In Scope:**
  * Primary topic `New Hire Onboarding` welcoming the employee and capturing department.
  * Modular sub-topics: `Onboarding_Engineering_Track` and `Onboarding_General_Track`.
  * Topic redirection using `Redirect to another topic` nodes.
  * Developing a cloud flow `Provision_Onboarding_Tasks_Flow` that creates tasks and sends an onboarding summary email.
  * Returning task completion confirmation to the employee.
* **Out of Scope:**
  * Workday or SuccessFactors enterprise HRIS API provisioning.
  * Automated physical building badge hardware programming.

---

### 3. Prerequisites & Environment Setup
* Copilot Studio and Power Automate unified environment.
* Office 365 Outlook connection.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Accelerate Time-to-Productivity** | Streamlining new hire onboarding reduces the time required for a new employee to become productive from 4 weeks to 2 weeks. | High |
| **BRD-002** | **Consistent Compliance Completion** | 100% of new hires must complete security and compliance modules within their first 72 hours. | Critical |
| **BRD-003** | **Manager Visibility** | Hiring managers must receive automated confirmation when a new hire begins and completes their setup milestones. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Interactive Role Selection** | Bot prompts for new hire name, start date, and department (Engineering, Sales, Operations). | High |
| **PRD-002** | **Departmental Topic Routing** | Bot redirects dynamically to specialized track sub-topics based on the department variable. | High |
| **PRD-003** | **Automated Task Provisioning** | Cloud flow generates structured onboarding milestones and sends an introductory task sheet. | High |
| **PRD-004** | **Milestone Progress Tracking** | Bot presents interactive checklists confirming Day 1 readiness. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Onboarding Trigger | Topic shall trigger on phrases: *"New hire onboarding"*, *"Start onboarding"*, *"I just joined Contoso"*, *"First day setup"*. | High |
| **FR-002** | Department Intake | Ask question: *"Which department are you joining?"* Options: `Engineering`, `Sales`, `Operations` $\rightarrow$ save in `varDepartment`. | High |
| **FR-003** | Modular Redirection | If `varDepartment == 'Engineering'`, redirect to `Onboarding_Engineering_Track`. Else redirect to `Onboarding_General_Track`. | High |
| **FR-004** | Cloud Flow Call | The sub-topic shall call `Provision_Onboarding_Tasks_Flow` passing `EmployeeName`, `EmployeeEmail`, `Department`. | High |
| **FR-005** | Email Task Dispatch | Flow shall email the new hire and hiring manager with the full week-1 checklist. | High |
| **FR-006** | Task Output Ingestion | Flow returns `TasksCreatedCount` (Number) and `BuddyContact` (String) to Copilot Studio. | High |
| **FR-007** | Checklist Display | Copilot displays summary: *"🚀 Onboarding Initialized! {TasksCreatedCount} tasks assigned. Your onboarding buddy is {BuddyContact}."* | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | User Experience | Flow of questions must follow progressive disclosure, never displaying more than 3 bullet points per turn. | Usability Audit |
| **NFR-002** | Reliability | Task provisioning flow execution success rate shall be 100%. | Power Automate Monitor |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Redirection Node | Copilot Studio `Topic management -> Go to another topic` |
| **TR-002** | Output Binding | Integer binding for `varTasksCount` and String binding for `varBuddyName` |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As a** newly hired software engineer,  
* **I want to** start my onboarding through the copilot,  
* **So that** I get instructions for setting up my development environment and receiving repository access.

**Acceptance Criteria:**
* **AC-001.1:** Selecting `Engineering` routes to the engineering setup track.
* **AC-001.2:** The copilot explains GitHub access and IDE setup, then emails my week-1 milestone tasks.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** New hire has already received initial email access to Microsoft 365.
* **Dependencies:** Outlook connector active to deliver checklist emails.
* **Risks:** User selecting wrong department. *Mitigation: Allow an option to change department selection.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-002** | **US-001** | `TC-08-01` |
| **BRD-001** | **PRD-002** | **FR-003** | **US-001** | `TC-08-02` |
| **BRD-002** | **PRD-003** | **FR-004, FR-005** | **US-001** | `TC-08-03` |
| **BRD-003** | **PRD-004** | **FR-006, FR-007** | **US-001** | `TC-08-04` |
