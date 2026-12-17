# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 9: Sales Inquiry & Lead Qualification Copilot

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Sales Inquiry & Lead Qualification Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to develop an automated **Sales Inquiry & Lead Qualification Copilot** in Microsoft Copilot Studio. The copilot captures inbound sales inquiries, qualifies prospects using BANT criteria (Budget, Authority, Need, Timeline), calculates a dynamic lead tier (Hot, Warm, Cold), writes the record directly to a **Microsoft Dataverse** table, and alerts sales executives via Power Automate.

#### 2.2 Project Scope
* **In Scope:**
  * Authoring a conversational sales discovery topic `Inbound Sales Qualification`.
  * Collecting prospect name, business email, company name, project budget tier, and deployment timeline.
  * Creating a custom or standard Dataverse table `Sales_Lead` to store prospect attributes.
  * Building a Power Automate flow `Capture_Dataverse_Lead_Flow` to insert rows via the Microsoft Dataverse connector.
  * Implementing lead scoring logic: Hot leads trigger urgent sales rep notification emails.
  * Returning a lead reference ID and custom next-steps message to the buyer.
* **Out of Scope:**
  * Complex CRM deduplication rules against millions of records.
  * Credit scoring and Dun & Bradstreet API enrichments.

---

### 3. Prerequisites & Environment Setup
* Access to Microsoft Copilot Studio and Power Automate in a Dataverse-provisioned environment.
* Permissions to create/write to tables in Microsoft Dataverse.
* Active Office 365 Outlook connection.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Instant Inbound Lead Capture** | Contacting an inbound lead within 5 minutes increases qualification conversion rates by 9x compared to waiting 24 hours. | Critical |
| **BRD-002** | **Automated BANT Qualification** | Eliminates manual sales intake calls for low-budget prospects by routing them automatically to self-service materials. | High |
| **BRD-003** | **Single Source of Truth** | All captured prospect data must immediately persist in enterprise Microsoft Dataverse CRM tables. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Discovery Conversation** | Bot engages prospective buyers in structured qualification asking for company, budget, and timeline. | High |
| **PRD-002** | **Dynamic Lead Classification** | Bot classifies leads into Hot, Warm, or Cold based on budget thresholds and launch urgency. | High |
| **PRD-003** | **Dataverse Record Creation** | Flow creates a new record in Dataverse with all conversation attributes mapped to relational columns. | High |
| **PRD-004** | **Instant Sales Notification** | Hot leads immediately trigger an urgent notification email with buyer requirements to sales leadership. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Sales Trigger | Topic shall trigger on: *"I want to buy your product"*, *"Sales inquiry"*, *"Pricing question"*, *"Request a quote"*, *"Enterprise demo"*. | High |
| **FR-002** | Prospect Identification | Capture `FullName` (Person name), `CompanyEmail` (Email), and `CompanyName` (Text). | High |
| **FR-003** | Budget Qualification | Ask budget with options: `Under $10k`, `$10k to $50k`, `Over $50k` $\rightarrow$ save as `varBudget`. | High |
| **FR-004** | Timeline Qualification | Ask timeline: `Immediately (< 1 month)`, `1 to 3 months`, `6+ months` $\rightarrow$ save as `varTimeline`. | High |
| **FR-005** | Lead Scoring Condition | If `varBudget == 'Over $50k'` AND `varTimeline == 'Immediately (< 1 month)'`, assign `varLeadTier = 'Hot'`. Else `varLeadTier = 'Standard'`. | High |
| **FR-006** | Dataverse Insert Flow | Call `Capture_Dataverse_Lead_Flow` to insert row into `Sales_Lead` table. | High |
| **FR-007** | Lead ID Return | Flow returns `LeadReferenceID` (e.g. `LEAD-2026-XXXX`). | High |
| **FR-008** | Response Messaging | If Hot: *"🔥 Thank you {FullName}! An Enterprise Account Director will reach out within 2 hours."* | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Data Integrity | Null email or corrupted names must be rejected at the conversational boundary. | Validation Tracing |
| **NFR-002** | Security | Lead records stored in Dataverse must inherit tenant role-based access security. | Dataverse Security Roles |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Target Table | Microsoft Dataverse `Lead` (or custom table `cr_sales_lead`) |
| **TR-002** | Connector Action | `Microsoft Dataverse - Add a new row` |
| **TR-003** | Scoring Logic | Power Fx or Power Automate conditional expressions |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As a** prospective enterprise client visiting the website,  
* **I want to** ask for enterprise pricing and submit my project details through the copilot,  
* **So that** I receive a prompt follow-up from a dedicated solutions specialist.

**Acceptance Criteria:**
* **AC-001.1:** The copilot captures my company name, budget, and deployment timeline.
* **AC-001.2:** A record is created in Microsoft Dataverse with my details.
* **AC-001.3:** An email notification is sent to the sales team flagging me as a high-priority prospect.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Dataverse database is provisioned in the Power Platform environment.
* **Dependencies:** Dataverse connector user permissions configured.
* **Risks:** User enters fake email. *Mitigation: System Entity enforces valid syntax; verification email sent.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-002, FR-003, FR-004** | **US-001** | `TC-09-01` |
| **BRD-002** | **PRD-002** | **FR-005** | **US-001** | `TC-09-02` |
| **BRD-003** | **PRD-003** | **FR-006, FR-007** | **US-001** | `TC-09-03` |
| **BRD-001** | **PRD-004** | **FR-008** | **US-001** | `TC-09-04` |
