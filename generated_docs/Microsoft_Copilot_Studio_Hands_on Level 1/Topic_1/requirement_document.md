# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 1: Build Your First Employee Helpdesk Copilot

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Build Your First Employee Helpdesk Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The primary objective of this project is to develop, test, and publish an AI-powered conversational agent—the **Employee Helpdesk Copilot**—using Microsoft Copilot Studio. The agent serves as a centralized 24/7 internal service desk answering employee inquiries regarding office operating hours, annual leave balances, remote work policies, and basic IT support ticketing.

#### 2.2 Project Scope
* **In Scope:**
  * Provisioning a new agent in a Microsoft Power Platform Developer/Sandbox environment.
  * Customizing the built-in **Greeting** system topic with custom quick-reply buttons.
  * Authoring two distinct custom topics:
    * `Topic_HR_Policies`: Answers inquiries on working hours, leave types, and remote work policy with conditional branching.
    * `Topic_IT_Support`: Guides users through password self-service and IT ticket logging options.
  * Configuring the **Fallback** system topic for unrecognized prompts.
  * Real-time testing using the interactive Test Canvas and topic visual tracing.
  * Publishing the copilot to the Web Demo Page channel.
* **Out of Scope:**
  * Multi-agent orchestration and connected child agents (covered in advanced modules).
  * Direct OAuth 2.0 user authentication / SSO integration (covered in Level 2).
  * Custom REST API connectors or custom plugins (covered in Level 2).

---

### 3. Prerequisites & Environment Setup
* A Windows, macOS, or Linux machine with modern internet browser (Edge/Chrome).
* Microsoft Power Platform Developer Plan account or Microsoft 365 trial tenant with Copilot Studio license enabled.
* Access to `https://copilotstudio.microsoft.com/`.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Automate Repetitive Inquiries** | HR and IT departments spend ~30% of daily time answering identical questions regarding policies, leave, and hours. | High |
| **BRD-002** | **24/7 Self-Service Availability** | Remote and hybrid workers in various time zones require immediate answers without waiting for business hours. | High |
| **BRD-003** | **Zero-Code Deployment Speed** | Solutions must be built rapidly by business consultants without requiring C# or Python software development. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Interactive Welcome Greeting** | When a session starts, the copilot must introduce itself and display 3 starter action chips (*"HR Policies"*, *"Office Hours"*, *"IT Support"*). | High |
| **PRD-002** | **HR Policy Decision Tree** | The copilot must guide employees through leave types (Sick, Vacation, Parental) and explain entitlement guidelines. | High |
| **PRD-003** | **IT Self-Service Guidance** | The copilot must offer immediate password reset steps before directing users to submit an IT ticket. | High |
| **PRD-004** | **Graceful Escalation / Fallback** | Unrecognized inquiries must trigger a polite prompt with human contact details rather than crashing. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Agent Provisioning | The system shall allow creating an agent titled `Employee Helpdesk Copilot` configured in English (US). | High |
| **FR-002** | Greeting Customization | The Greeting topic shall display: *"Welcome to Contoso Helpdesk! I can assist with HR policies, office hours, and IT requests."* followed by multiple-choice options. | High |
| **FR-003** | HR Trigger Matching | The `HR Policies` topic shall match trigger phrases including *"What are the office hours?"*, *"How does leave work?"*, *"Work from home policy"*, and *"Holiday calendar"*. | High |
| **FR-004** | Branching Logic | The `HR Policies` topic shall ask the user which policy they need (Leave, Hours, Remote Work) and route to specific messages using a Condition node. | High |
| **FR-005** | IT Support Triggers | The `IT Support` topic shall trigger on phrases like *"Password reset"*, *"My computer is locked"*, *"Need IT help"*, and *"Submit ticket"*. | High |
| **FR-006** | IT Resolution Links | The `IT Support` message shall provide a direct URL link to the internal IT self-service portal (`https://helpdesk.contoso.com`). | Medium |
| **FR-007** | Fallback Handler | If no intent matches with confidence > 0.65, the Fallback topic shall execute, apologizing and providing `support@contoso.com`. | High |
| **FR-008** | Channel Publishing | The agent shall compile and deploy to the Web Demo channel, producing a shareable URL. | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Latency | Conversational response time shall be under 1.5 seconds per turn. | Test Canvas Network Trace |
| **NFR-002** | Accessibility | Web Demo channel shall conform to WCAG 2.1 AA screen reader standards. | Edge Accessibility Insights |
| **NFR-003** | Availability | Cloud-hosted runtime shall maintain 99.9% availability via Microsoft SaaS SLA. | Power Platform Admin Center |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Platform Version | Microsoft Copilot Studio (Unified Authoring Canvas 2024/2026 release) |
| **TR-002** | Environment Type | Microsoft Dataverse-backed Developer or Sandbox Environment |
| **TR-003** | Solution Packaging | Copilot components stored in Solution `Copilot_Studio_HandsOn_L1` |
| **TR-004** | Variable Data Types | String variables for `UserPolicySelection` and `ITCategory` |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As an** employee,  
* **I want to** ask the helpdesk copilot about our company's operating hours and leave policies,  
* **So that I can** plan my work week and time-off without contacting HR directly.

**Acceptance Criteria:**
* **AC-001.1:** When typing *"What are your office hours?"*, the agent responds with standard hours (*8:30 AM to 5:30 PM, Mon–Fri*).
* **AC-001.2:** When selecting *"Leave Policy"*, the copilot explains annual entitlement (20 days paid leave) and links to the portal.

#### User Story US-002
* **As an** employee experiencing login trouble,  
* **I want to** ask the copilot for password reset instructions,  
* **So that I can** unlock my account quickly without waiting in an IT phone queue.

**Acceptance Criteria:**
* **AC-002.1:** Triggering with *"I forgot my password"* routes immediately to the self-service reset guide.
* **AC-002.2:** The response includes the self-service URL and the emergency IT hotline number.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Trainees have active access to a Power Platform sandbox with Copilot Studio authoring permissions.
* **Dependencies:** Microsoft Copilot Studio cloud services operational in tenant region.
* **Risks:** Overlapping trigger phrases between HR and IT topics could trigger disambiguation prompts. *Mitigation: Adhere strictly to distinct keyword trigger sets.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-002** | **US-001** | `TC-01-01` |
| **BRD-001** | **PRD-002** | **FR-003, FR-004** | **US-001** | `TC-01-02` |
| **BRD-002** | **PRD-003** | **FR-005, FR-006** | **US-002** | `TC-01-03` |
| **BRD-003** | **PRD-004** | **FR-007, FR-008** | **US-001, US-002** | `TC-01-04` |
