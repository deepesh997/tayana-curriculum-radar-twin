# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 10: Enterprise Self-Service AI Assistant (Capstone)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - Enterprise Self-Service AI Assistant (Capstone) |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this **Capstone Project** is to architect, configure, test, and deploy a unified **Enterprise Self-Service AI Assistant** in Microsoft Copilot Studio. The assistant unifies all skills developed across the Level 1 curriculum, incorporating multi-topic routing (HR Leave, IT Ticketing, Meeting Scheduling), Generative Answers (RAG) over corporate policies, Power Automate cloud workflow automation, Adaptive Card presentation, Microsoft Teams publishing, and CSAT telemetry monitoring.

#### 2.2 Project Scope
* **In Scope:**
  * Consolidating 4 core transactional capabilities into one production-ready agent:
    1. HR Leave Request with Adaptive Cards and Manager Approval.
    2. IT Incident Ticket Logging with automated notification emails.
    3. Outlook 365 Meeting Scheduling with Microsoft Teams video links.
    4. Generative Answers (RAG) over uploaded corporate policy documents.
  * Harmonizing trigger routing between structured dialogs and generative search.
  * Configuring the Microsoft Teams channel with custom icons and welcome messaging.
  * Auditing runtime telemetry, resolution rates, and CSAT survey logs.
* **Out of Scope:**
  * Custom C# Bot Framework Composer extensions.
  * Telephony IVR voice calling integration (covered in Level 2).

---

### 3. Prerequisites & Environment Setup
* Successful completion of Topics 1 through 9.
* Fully provisioned Power Platform solution containing previously authored cloud flows and Dataverse tables.
* Microsoft Teams desktop or web client with application sideloading permissions.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Unified Employee Portal** | Replacing fragmented point solutions with a single digital front door saves employees an estimated 45 minutes per week. | High |
| **BRD-002** | **End-to-End Enterprise Automation** | Cross-functional processes (IT requests, time-off, meeting bookings) must execute end-to-end without manual intervention. | High |
| **BRD-003** | **Measurable ROI & Governance** | Executive leadership requires visible analytics on conversation volume, deflection rates, and user satisfaction. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Unified Conversational Hub** | The agent must seamlessly route between HR, IT, Scheduling, and Policy Q&A based on user prompt. | High |
| **PRD-002** | **Generative Fallback Ingestion** | Unmatched policy questions must automatically fall back to Generative Answers with verifiable citations. | High |
| **PRD-003** | **Native Teams Channel Deployment** | The agent must be published to Microsoft Teams with customized branding, welcome cards, and SSO. | High |
| **PRD-004** | **Analytics & CSAT Telemetry** | Every session must conclude with a CSAT resolution check feeding into the admin analytics dashboard. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Multi-Topic Inclusion | Agent shall incorporate topics: `Submit Leave Request`, `Log IT Incident`, and `Schedule Calendar Meeting`. | High |
| **FR-002** | Generative Knowledge Grounding | Knowledge base shall index `Contoso_Benefits_Handbook.txt` to answer unmodeled policy questions. | High |
| **FR-003** | Flow Chaining | Agent shall retain active connections to `HR_Leave_Approval_Flow`, `Create_IT_Support_Ticket_Flow`, and `Schedule_Outlook_Meeting_Flow`. | High |
| **FR-004** | Rich UI Cards | Leave request summary shall render using Adaptive Card JSON schema version 1.5. | High |
| **FR-005** | Teams Channel Publication | Agent shall be published to Microsoft Teams, generating an app package with custom manifest details. | High |
| **FR-006** | End of Conversation Survey | System topic `End of Conversation` shall present: *"Did that answer your question? (Yes / No)"* logging CSAT. | High |
| **FR-007** | Analytics Ingestion | Session transcripts, intent matches, and CSAT scores shall be recorded into Dataverse `ConversationTranscript` table. | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Single-Point Deflection | The unified assistant shall target a 70% self-service resolution rate across common inquiries. | Copilot Studio Analytics |
| **NFR-002** | Channel Fidelity | Adaptive cards and formatting must render identically across Teams Desktop, Teams Web, and Mobile. | Multi-Client Verification |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Channel Connector | Microsoft Teams Channel Provider |
| **TR-002** | Solution Packaging | All components bundled into managed/unmanaged Solution `Copilot_Studio_HandsOn_L1` |
| **TR-003** | Telemetry Store | Microsoft Dataverse `ConversationTranscript` entity |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As an** employee using Microsoft Teams,  
* **I want to** access a single pinned assistant for all my daily workplace tasks,  
* **So that** I can book time off, schedule calls, log IT tickets, and read company policies in one conversation.

**Acceptance Criteria:**
* **AC-001.1:** The assistant opens in Teams with an interactive welcome greeting.
* **AC-001.2:** Asking to book leave launches the Adaptive Card flow.
* **AC-001.3:** Asking an HR policy question triggers Generative Answers with source citations.
* **AC-001.4:** Session resolution survey records CSAT satisfaction.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Tenant administrator has enabled custom app sideloading in Teams.
* **Dependencies:** Pre-built Power Automate flows from Topics 4, 5, and 6 remain active.
* **Risks:** Trigger phrase collision across consolidated topics. *Mitigation: Perform rigorous trigger phrase semantic testing.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-003** | **US-001** | `TC-10-01` |
| **BRD-001** | **PRD-002** | **FR-002** | **US-001** | `TC-10-02` |
| **BRD-002** | **PRD-001** | **FR-004** | **US-001** | `TC-10-03` |
| **BRD-003** | **PRD-003** | **FR-005** | **US-001** | `TC-10-04` |
| **BRD-003** | **PRD-004** | **FR-006, FR-007** | **US-001** | `TC-10-05` |
