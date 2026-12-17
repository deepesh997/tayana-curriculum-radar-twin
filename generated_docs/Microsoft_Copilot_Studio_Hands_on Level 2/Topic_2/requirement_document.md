# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 2: HR Employee Lifecycle Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - HR Employee Lifecycle Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to construct a unified **HR Employee Lifecycle Copilot** that autonomously manages personnel interactions across the entire corporate tenure: pre-boarding and Day-1 onboarding milestones, real-time PTO balance lookups and submissions, corporate benefits inquiries grounded via RAG, official document verification, and automated offboarding checklists. The agent integrates directly with **Microsoft Dataverse**, **SharePoint Online Document Libraries**, **Office 365 Outlook**, and **Power Automate**.

#### 2.2 Project Scope
* **In Scope:**
  * Relational data queries in Microsoft Dataverse against the `sample_employee_lifecycle.csv` schema.
  * Retrieval-Augmented Generation (RAG) over employee benefits documentation stored in SharePoint Online.
  * Multi-action Power Automate flow (`HR_Lifecycle_Orchestrator_Flow`) supporting multi-scenario dispatch (Query Balance, Submit Document, Initiate Offboarding).
  * Automated manager task generation in Outlook and Teams when offboarding is triggered.
  * Power Fx logic to compute remaining vacation days dynamically.
* **Out of Scope:**
  * Direct payroll disbursement gateway connections (e.g. ADP / Workday REST APIs).
  * Medical HIPAA document OCR verification (covered in general document processing).

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-201** | **Unified Employee Lifecycle Portal** | Employees currently consult 4 separate systems for PTO, onboarding tasks, benefits policies, and offboarding. A consolidated concierge eliminates cross-portal confusion. | High |
| **BRD-202** | **Zero-Latency PTO Balance Lookup** | Employees frequently email HR coordinators asking for remaining vacation balance. Querying Dataverse directly via chat eliminates routine HR ticket volume. | Medium |
| **BRD-203** | **Enforced Offboarding Asset Compliance** | Departing employees who fail to return hardware represent a security risk. Automated offboarding workflows notify IT and facilities to revoke access and collect assets. | Critical |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-201** | **Identity-Aware Lifecycle Dashboard** | The copilot must identify the user by `System.User.Email`, query Dataverse, and present current onboarding/employment status and PTO balance. | High |
| **PRD-202** | **Grounded Benefits RAG** | The agent must answer healthcare, dental, and parental leave questions grounded in SharePoint policy handbooks with citations. | High |
| **PRD-203** | **Interactive Offboarding Initiator** | When an employee or manager initiates departure, the bot captures effective date, reason, and automatically creates asset collection tasks. | High |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-201:** The agent shall read the user email from `System.User.Email` and execute an OData filter in Dataverse: `contoso_workemail eq '{user_email}'`.
* **FR-202:** If the employee status is `Pre-Boarding` or `Day 1-3`, the copilot displays pending onboarding checklists (badge photo, I-9 document submission, IT asset confirmation).
* **FR-203:** If PTO balance inquiry is requested, the flow returns `PTO_Balance_Days` and formats output using Power Fx.
* **FR-204:** If offboarding is initiated, the flow creates an Outlook task assigned to `ManagerEmail` and posts a notice to the HR Operations Teams channel.
