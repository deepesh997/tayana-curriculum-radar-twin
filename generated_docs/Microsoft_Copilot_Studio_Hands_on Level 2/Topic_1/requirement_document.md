# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 1: Enterprise IT Service Management Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Enterprise IT Service Management Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to engineer an enterprise-grade **IT Service Management (ITSM) Copilot** that automates tier-1 and tier-2 IT support requests. The copilot orchestrates multi-system processes across **Power Automate**, **Microsoft Teams**, and **ServiceNow REST APIs** (or **Microsoft Lists / Dataverse**). It handles self-service password resets with identity challenge verification, automated hardware/software provisioning, incident logging with algorithmic SLA calculation, and real-time ticket status inquiries.

#### 2.2 Project Scope
* **In Scope:**
  * Authoring a conversational agent in Microsoft Copilot Studio with Generative Orchestration enabled.
  * Building an interactive Adaptive Card (v1.5) intake form for hardware/software requests and incident reporting using `it_service_request_card.json`.
  * Integrating a resilient Power Automate cloud flow (`ITSM_Orchestrator_Flow`) utilizing **Scope Try/Catch** blocks and exponential backoff retry policies.
  * Automating password reset workflows with simulated Entra ID verification code checks.
  * Performing transactional CRUD operations against ServiceNow REST Table APIs (`api/now/table/incident`) or Microsoft Lists fallback table.
  * Calculating dynamic SLA deadlines using Power Automate Workflow Definition Language (WDL) formulas.
  * Sending automated incident assignment notifications and approval requests in Microsoft Teams.
* **Out of Scope:**
  * Active Directory domain controller direct LDAP sync (handled via Graph API / Entra ID).
  * Physical hardware delivery logistics tracking.

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-101** | **Automated Identity-Verified Password Resets** | Account lockouts account for 38% of helpdesk call volume. Enabling secure self-service password resets reduces helpdesk overhead and eliminates user downtime. | Critical |
| **BRD-102** | **Standardized Multi-Tier Incident Intake** | Unstructured chat inquiries result in missing diagnostic data (asset tags, priority, error traces). Structured Adaptive Card intake enforces complete data capture on first submission. | High |
| **BRD-103** | **Automated SLA Calculation & Routing** | Incidents must be classified dynamically (P1 to P4) with enforced SLA response clocks to comply with corporate ITIL operational standards. | High |
| **BRD-104** | **Fault-Tolerant Enterprise Integration** | If the primary ITSM endpoint (ServiceNow/Lists) encounters rate limits or network outages, the agent must fail gracefully, log errors, and notify on-call engineers. | Critical |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-101** | **Adaptive Card ITSM Portal** | The copilot must render an interactive Adaptive Card in chat allowing users to select service category, enter incident summary, and choose urgency. | High |
| **PRD-102** | **Synchronous Cloud Flow Execution** | Copilot must pass structured parameters to `ITSM_Orchestrator_Flow` and return a ticket ID within 5 seconds. | High |
| **PRD-103** | **Real-Time Ticket Status Inquiry** | Users must be able to input an existing ticket number (e.g. `INC-9021`) and receive real-time status, assigned engineer, and ETA. | Medium |
| **PRD-104** | **Manager Approval for Hardware** | Requests for laptops or privileged software licenses must automatically trigger an approval card to the employee manager in Microsoft Teams. | High |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-101:** The agent shall parse user intent for password resets, incidents, hardware requests, and status inquiries using Generative Orchestration.
* **FR-102:** The cloud flow shall accept JSON payload: `{ Category: string, Summary: string, Urgency: string, Details: string, RequesterEmail: string }`.
* **FR-103:** The flow shall generate a unique incident tracking ID formatted as `INC-yyyyMMdd-HHmmss`.
* **FR-104:** Urgency levels shall map to resolution SLAs:
  * Critical (P1): 1 hour
  * High (P2): 4 hours
  * Medium (P3): 24 hours
  * Low (P4): 48 hours
* **FR-105:** The flow must contain `Scope_Try`, `Scope_Catch`, and `Scope_Finally` blocks. The catch block must trigger a Teams webhook alert if an error occurs.

#### 5.2 Non-Functional Requirements
* **NFR-101:** Total conversational roundtrip latency for ticket creation must not exceed 5,000 ms.
* **NFR-102:** Zero unhandled runtime exceptions exposed to the user chat canvas.
