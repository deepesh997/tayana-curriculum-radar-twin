# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 7: Enterprise SharePoint Document Search Assistant

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Enterprise SharePoint Document Search Assistant |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to build an **Enterprise SharePoint Document Search Assistant** in Microsoft Copilot Studio. The assistant connects directly to an authenticated Microsoft SharePoint Online site library, enables Single Sign-On (SSO) authentication via Microsoft Entra ID, enforces document security trimming, and provides cited answers to complex organizational policy and operational inquiries.

#### 2.2 Project Scope
* **In Scope:**
  * Connecting an active SharePoint Online site URL (e.g. `https://[tenant].sharepoint.com/sites/EnterprisePolicies`) as a primary Knowledge Source.
  * Enabling **User Authentication** (`Authenticate with Microsoft`) in agent settings.
  * Validating security trimming across public vs. restricted document libraries.
  * Configuring Generative Answers to synthesize multi-document summaries with deep citations.
* **Out of Scope:**
  * Custom Microsoft Graph connector pipelines using Azure Logic Apps.
  * Hybrid on-premises SharePoint Server 2019 crawlers.

---

### 3. Prerequisites & Environment Setup
* Access to a Microsoft 365 tenant with SharePoint Online administrator or site owner rights.
* A test SharePoint site with at least 2 uploaded documents (e.g. `Procurement_Policy.docx` and `Travel_Expenses_Guide.docx`).
* Copilot Studio license in the same M365 tenant.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Intranet Knowledge Discovery** | Employees spend an average of 1.8 hours daily looking for internal documents across cluttered SharePoint folders. | High |
| **BRD-002** | **Strict Data Access Governance** | Conversational AI must not expose confidential executive compensation or legal documents to unauthorized employees. | Critical |
| **BRD-003** | **Real-Time Knowledge Freshness** | As soon as a policy document is edited on SharePoint, the copilot must reflect the updated guidelines immediately. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **SharePoint Grounding** | The copilot must accept full SharePoint site or document library URLs as knowledge sources. | High |
| **PRD-002** | **Single Sign-On (SSO)** | The copilot must authenticate the user via Entra ID before issuing search queries to SharePoint. | High |
| **PRD-003** | **Document Security Trimming** | Answers must only be generated from files the authenticated user has explicit read access to. | Critical |
| **PRD-004** | **Authenticated Link Citations** | Citations must link directly to the SharePoint Online document viewer. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | SharePoint Connector | Knowledge base shall register SharePoint URL: `https://[tenant].sharepoint.com/sites/[sitename]`. | High |
| **FR-002** | Authentication Setup | Security settings shall require `Authenticate with Microsoft` (Teams/Power Apps SSO). | High |
| **FR-003** | Generative Query Ingestion | When asked a policy question, the copilot shall issue a semantic search query via Microsoft Graph. | High |
| **FR-004** | Security Trimming Filter | Results returned from Graph shall be filtered by the user's Entra ID group memberships. | Critical |
| **FR-005** | Deep Citation Generation | Each answer shall include citations linking directly to the SharePoint document URL. | High |
| **FR-006** | Unauthorized Refusal | If a query pertains to a document the user cannot access, the agent shall treat the information as non-existent. | Critical |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Compliance | Solution must comply with Microsoft Purview Data Loss Prevention (DLP) policies. | Purview Audit Log |
| **NFR-002** | Query Latency | SharePoint RAG answers shall synthesize within 4.0 seconds. | Copilot Test Canvas Trace |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Identity Provider | Microsoft Entra ID (Azure Active Directory) |
| **TR-002** | Search Provider | Microsoft Graph Semantic Index / SharePoint Online Search Engine |
| **TR-003** | Authentication Mode | `Authenticate with Microsoft` (SSO) |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As a** procurement manager,  
* **I want to** ask *"What is our spending threshold requiring three competitive vendor bids?"*,  
* **So that** the copilot quotes the procurement policy and links me directly to the approved SOP document.

**Acceptance Criteria:**
* **AC-001.1:** The copilot extracts the dollar threshold from `Procurement_Policy.docx`.
* **AC-001.2:** A citation badge links directly to the SharePoint file in Word Online.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Trainee has access to a SharePoint site where they can create a document library.
* **Dependencies:** Tenant admin allows Copilot Studio to connect to SharePoint Online.
* **Risks:** Indexing delay on newly created SharePoint sites. *Mitigation: Allow up to 15 minutes for Microsoft Graph search crawler indexing.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-003** | **US-001** | `TC-07-01` |
| **BRD-002** | **PRD-002** | **FR-002** | **US-001** | `TC-07-02` |
| **BRD-002** | **PRD-003** | **FR-004, FR-006** | **US-001** | `TC-07-03` |
| **BRD-001** | **PRD-004** | **FR-005** | **US-001** | `TC-07-04` |
