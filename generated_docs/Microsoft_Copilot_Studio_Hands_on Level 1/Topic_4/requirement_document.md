# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 4: IT Service Desk Copilot with Power Automate

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - IT Service Desk Copilot with Power Automate |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to develop an **IT Service Desk Copilot** that interfaces seamlessly with **Power Automate** cloud flows. The copilot captures incident title, urgency level, and user contact details, securely invokes a cloud flow to generate an incident tracking number, delivers confirmation to the user, and sends a notification email via Office 365 Outlook.

#### 2.2 Project Scope
* **In Scope:**
  * Provisioning a dedicated cloud flow named `Create_IT_Support_Ticket_Flow` inside a Power Platform Solution.
  * Configuring the `When Power Virtual Agents calls a flow` trigger with three parameters: `TicketSubject`, `UrgencyLevel`, `RequesterEmail`.
  * Generating a dynamic ticket ID using Power Automate expressions (e.g. `concat('INC-', utcNow('yyMMdd-HHmmss'))`).
  * Sending an automated confirmation email to the requester via Office 365 Outlook.
  * Returning two output parameters to Copilot Studio: `TicketID` and `ResolutionTargetHours`.
  * Authoring a conversational topic in Copilot Studio that collects inputs and executes the **Call an action** node.
* **Out of Scope:**
  * ServiceNow or Jira Service Desk REST API authentication (covered in Level 2).
  * On-premises Active Directory password reset scripts.

---

### 3. Prerequisites & Environment Setup
* Access to Microsoft Copilot Studio and Power Automate portal (`https://make.powerautomate.com/`).
* A shared Power Platform Developer or Sandbox environment.
* Valid Office 365 Outlook connection.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Incident Intake Standardization** | Incomplete incident reports submitted via chat cause back-and-forth email delays. Enforcing structured intake eliminates delays. | High |
| **BRD-002** | **Automated Receipt Delivery** | Requesters require immediate proof of ticket submission with a verifiable tracking ID. | High |
| **BRD-003** | **Zero Human Manual Dispatch** | Automated ticket dispatching saves IT helpdesk technicians approximately 8 hours per week of manual data entry. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Structured Parameter Gathering** | Copilot must systematically collect issue description, priority (Low, Medium, High), and requester email. | High |
| **PRD-002** | **Synchronous Flow Execution** | Copilot must invoke the backend flow and ingest output values within a single conversational turn. | High |
| **PRD-003** | **Interactive Tracking Confirmation** | Copilot must output the generated Ticket ID and SLA response target to the chat window. | High |
| **PRD-004** | **Email Receipt Notification** | Cloud flow must send a formatted HTML email containing ticket details to the requester's inbox. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Cloud Flow Trigger | Cloud flow shall accept 3 text inputs: `TicketSubject`, `UrgencyLevel`, and `RequesterEmail`. | High |
| **FR-002** | Ticket ID Generation | Cloud flow shall generate a unique identifier formatted as `INC-[YearMonthDay]-[HourMinuteSecond]`. | High |
| **FR-003** | SLA Target Calculation | The flow shall assign resolution SLA: High = `4 Hours`, Medium = `24 Hours`, Low = `48 Hours`. | High |
| **FR-004** | Email Dispatch | The flow shall dispatch an email via Office 365 Outlook with subject `IT Incident Confirmation: [TicketID]`. | High |
| **FR-005** | Response Action | The flow shall return `TicketID` (string) and `ResolutionTargetHours` (string) to Copilot Studio. | High |
| **FR-006** | Call an Action Node | Copilot Studio topic shall execute the flow and bind returned outputs to topic variables `varNewTicketID` and `varSLA`. | High |
| **FR-007** | Confirmation Output | The copilot shall display: *"✅ Your incident has been registered as Ticket ID: {varNewTicketID}. Expected resolution time is {varSLA}."* | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Execution Latency | Cloud flow round-trip response to the copilot canvas shall complete within 4 seconds. | Power Automate Run Trace |
| **NFR-002** | Fault Handling | If the flow fails to respond within 20 seconds, the copilot must notify the user to contact the helpdesk phone hotline. | Test Canvas Error Trace |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Trigger Connector | `Power Virtual Agents` / `Copilot Studio` Built-in Trigger |
| **TR-002** | Email Connector | `Office 365 Outlook` (Action: `Send an email (V2)`) |
| **TR-003** | Expression Engine | Power Automate Workflow Definition Language (WDL) |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As an** employee whose monitor has stopped working,  
* **I want to** say *"Log an urgent IT hardware ticket for my broken monitor"*,  
* **So that** a ticket is logged immediately and a tracking number is returned.

**Acceptance Criteria:**
* **AC-001.1:** The copilot captures the urgency as `High`.
* **AC-001.2:** The copilot triggers the flow, returning ticket ID `INC-...` and an SLA of `4 Hours`.
* **AC-001.3:** An email arrives in the user's inbox with matching details.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Outlook 365 connection is authorized with valid send permissions.
* **Dependencies:** Cloud flow and Copilot Studio agent exist in the same environment.
* **Risks:** Exchange spam filters blocking notification emails. *Mitigation: Send from authentic tenant user account.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-006** | **US-001** | `TC-04-01` |
| **BRD-002** | **PRD-002** | **FR-002, FR-005** | **US-001** | `TC-04-02` |
| **BRD-003** | **PRD-004** | **FR-004** | **US-001** | `TC-04-03` |
| **BRD-002** | **PRD-003** | **FR-007** | **US-001** | `TC-04-04` |
