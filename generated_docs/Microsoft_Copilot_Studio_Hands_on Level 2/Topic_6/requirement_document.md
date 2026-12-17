# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 6: Enterprise Knowledge Assistant with RAG

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Enterprise Knowledge Assistant with RAG |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to construct an **Enterprise Knowledge Assistant with Retrieval-Augmented Generation (RAG)** capable of synthesizing answers across multiple enterprise knowledge repositories: **SharePoint Online Document Libraries**, **Microsoft Dataverse knowledge tables**, **uploaded unstructured corporate PDF/DOCX policy files**, and **public corporate websites**. Learners configure **Generative Answers**, enforce strict **Microsoft Entra ID Single Sign-On (SSO)** with **Document Security Trimming**, optimize search query parameters, and calibrate content moderation levels.

#### 2.2 Project Scope
* **In Scope:**
  * Multi-source grounding across SharePoint, Dataverse, uploaded documents, and web URLs.
  * Configuring Entra ID authentication with delegated permissions for document-level security trimming.
  * Adjusting Generative Answers moderation thresholds (Low, Medium, High).
  * Authoring custom topic fallback logic when grounding confidence is insufficient.
  * Configuring rich citation badges with deep URLs linking to source document headers.
* **Out of Scope:**
  * Custom third-party vector databases (e.g. Pinecone / Milvus) - focused on native Microsoft 365 Copilot RAG architecture.

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-601** | **Unified Multi-Source Knowledge Retrieval** | Corporate data is fragmented across SharePoint, Dataverse, and local PDFs. Unifying search saves employees 4.5 hours weekly spent hunting for policy answers. | Critical |
| **BRD-602** | **Strict Document Security Trimming** | Employees must never see AI answers derived from documents they do not have explicit Entra ID / SharePoint permissions to read (e.g. executive payroll, unreleased mergers). | Critical |
| **BRD-603** | **Hallucination Prevention & Citations** | Unverifiable AI answers cause regulatory and compliance risks. Requiring exact citations ensures every generated response is verifiable. | High |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-601** | **Multi-Source Grounding Hub** | The agent must evaluate user queries simultaneously across SharePoint document libraries and Dataverse tables. | High |
| **PRD-602** | **Entra ID SSO Enforcement** | The copilot must mandate user authentication before executing RAG queries to enforce identity-based security trimming. | High |
| **PRD-603** | **Moderation & Fallback Guardrails** | When grounding answers fall below confidence thresholds, the copilot must execute a graceful fallback asking for clarification. | Medium |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-601:** Knowledge sources shall include:
  * SharePoint Library: `https://contoso.sharepoint.com/sites/EnterprisePolicies`
  * Uploaded Document: `Contoso_Benefits_Handbook.txt`
  * Public Web: `https://learn.microsoft.com`
* **FR-602:** Content moderation level shall be set to `High` for legal, HR, and compliance queries.
* **FR-603:** Generated responses shall render clickable citation links formatting document titles and paragraph references.
* **FR-604:** When a query yields no grounded chunks, the copilot must trigger the `Fallback` topic with contact options for the respective department.
