# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 3: Customer Support Conversation Bot

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Customer Support Conversation Bot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to build an interactive, multi-turn **Customer Support Conversation Bot** in Microsoft Copilot Studio. The bot collects customer contact details, identifies the support category using a custom entity with synonyms, captures ticket details via slot-filling, and provides appropriate self-help troubleshooting before offering escalation to a human agent.

#### 2.2 Project Scope
* **In Scope:**
  * Creating a custom closed-list entity named `SupportCategoryEntity` containing items: `Billing`, `Technical Support`, and `Account Access` with extensive synonyms.
  * Capturing customer name and email using pre-built System Entities (`Person name` and `Email`).
  * Storing user profile data in a **Global Variable** (`Global.CustomerEmail`) for session persistence.
  * Multi-turn branching logic routing users through category-specific troubleshooting steps.
  * Human handoff escalation path redirecting unresolved requests to the `Escalate` topic.
* **Out of Scope:**
  * Live Omnichannel for Customer Service agent desktop queue integration.
  * Payment gateway credit card processing.

---

### 3. Prerequisites & Environment Setup
* Access to Microsoft Copilot Studio portal (`https://copilotstudio.microsoft.com/`).
* Power Platform Developer or Sandbox environment.
* Modern web browser.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Customer Triage Automation** | Customer service teams spend 40% of their call time gathering basic customer account information. | High |
| **BRD-002** | **Accurate Ticket Categorization** | Misrouted support tickets delay resolution by an average of 18 hours. Standardized categorization prevents routing errors. | High |
| **BRD-003** | **Deflection of Tier-1 Calls** | Providing immediate self-help for common billing and account issues reduces contact center operating costs. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Intelligent Intake Flow** | Bot must prompt for customer name, verified email, and support category before opening a ticket. | High |
| **PRD-002** | **Synonym-Aware Category Extraction** | Bot must recognize varied phrasing (e.g. *"payment failed"*, *"charge issue"*) as the `Billing` category. | High |
| **PRD-003** | **Interactive Troubleshooting** | Bot must deliver step-by-step resolution advice tailored to the chosen category. | High |
| **PRD-004** | **Seamless Escalation Handoff** | If self-help fails, bot must summarize the collected ticket details and transfer to human support. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Custom Entity Creation | The system shall maintain an entity `SupportCategoryEntity` with items: `Billing`, `Technical Support`, `Account Access`. | High |
| **FR-002** | Synonym Mapping | `Billing` shall map synonyms: `invoice`, `charge`, `refund`, `payment`, `receipt`. `Technical Support` shall map: `bug`, `crash`, `error`, `glitch`, `not working`. `Account Access` shall map: `login`, `password`, `locked`, `2fa`, `mfa`. | High |
| **FR-003** | Email Validation | The bot shall use the System Entity `Email` to validate email syntax before proceeding. | High |
| **FR-004** | Global Variable Assignment | The collected email shall be assigned to `Global.CustomerEmail` so it can be referenced across all topics. | High |
| **FR-005** | Category Branching | The topic shall branch into three distinct dialog paths based on `SupportCategoryEntity`. | High |
| **FR-006** | Ticket Summary Card | Before ending or escalating, the bot shall display a summary message formatted as: *"Ticket Summary: Customer [Name] | Category [Category] | Email [Email]"*. | High |
| **FR-007** | Escalation Redirect | If the user indicates the issue remains unresolved, the bot shall redirect to the `Escalate` topic. | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **FR-008** | Extraction Accuracy | Entity recognition accuracy on sample synonym utterances shall exceed 95%. | Test Canvas Run |
| **FR-009** | Conversation Brevity | Slot-filling shall minimize required turns; if the user provides email in the initial prompt, the email question must be bypassed. | Test Canvas Run |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Custom Entity Type | Closed List Entity with Smart Matching enabled |
| **TR-002** | Variable Naming Convention | `varCustomerName` (String), `Global.CustomerEmail` (String), `varCategory` (Choice) |
| **TR-003** | Condition Logic | Standard equality operators (`varCategory == 'Billing'`) |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As a** customer facing an incorrect credit card charge,  
* **I want to** report *"I need help with an incorrect invoice"*,  
* **So that** the bot automatically routes me to billing assistance without manual navigation.

**Acceptance Criteria:**
* **AC-001.1:** The bot identifies the word *"invoice"* and selects `Billing`.
* **AC-001.2:** The bot prompts for customer name and email to open a billing inquiry.

#### User Story US-002
* **As a** customer who tried self-help troubleshooting without success,  
* **I want to** request a human agent,  
* **So that** my ticket is escalated with all my previously entered details intact.

**Acceptance Criteria:**
* **AC-002.1:** When the customer clicks *"No, I need a human"*, the bot displays the ticket summary and triggers the Escalation topic.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Customers are conversing in English.
* **Dependencies:** Pre-built System Entities enabled in tenant language settings.
* **Risks:** User enters invalid email string. *Mitigation: System Entity automatically prompts: "Please enter a valid email address".*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-003, FR-004** | **US-001** | `TC-03-01` |
| **BRD-002** | **PRD-002** | **FR-001, FR-002** | **US-001** | `TC-03-02` |
| **BRD-003** | **PRD-003** | **FR-005, FR-006** | **US-001** | `TC-03-03` |
| **BRD-001** | **PRD-004** | **FR-007** | **US-002** | `TC-03-04` |
