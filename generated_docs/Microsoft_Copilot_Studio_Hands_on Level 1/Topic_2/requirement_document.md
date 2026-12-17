# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 2: Knowledge-Based FAQ Copilot (Public Web & Documents)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Knowledge-Based FAQ Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to develop a **Knowledge-Based FAQ Copilot** that leverages **Generative Answers (RAG)** to index company knowledge sources—specifically an uploaded employee benefits handbook (PDF) and a public corporate policy portal (URL)—to answer unstructured employee questions with verifiable, cited responses.

#### 2.2 Project Scope
* **In Scope:**
  * Provisioning a generative knowledge copilot titled `Corporate Knowledge & FAQ Copilot`.
  * Uploading and indexing an enterprise PDF document (`Employee_Handbook_2026.pdf`).
  * Connecting a public web knowledge source (e.g., `https://learn.microsoft.com/en-us/training/`).
  * Configuring the **Create generative answers** node inside the Conversational Boosting system topic.
  * Tuning moderation sensitivity levels (Medium vs. High).
  * Enforcing citation requirements for auditability.
* **Out of Scope:**
  * Ingesting authenticated internal SharePoint sites (covered in Topic 7).
  * Custom vector chunking scripts or external Azure AI Search indexing services.

---

### 3. Prerequisites & Environment Setup
* Access to Microsoft Copilot Studio portal (`https://copilotstudio.microsoft.com/`).
* A sample PDF document with structured corporate policies (e.g., health insurance, travel allowance, bereavement leave).
* Generative AI features enabled in the Power Platform environment settings.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Instant Information Retrieval** | Employees spend over 20 minutes searching through 80-page policy PDFs for simple benefit questions. | High |
| **BRD-002** | **Citation Compliance** | Answers must cite exact page numbers and document titles to avoid legal and administrative misunderstandings. | Critical |
| **BRD-003** | **Zero Manual Q&A Maintenance** | Updating a policy document must automatically refresh copilot knowledge without manual topic authoring. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Multi-Source Knowledge Ingestion** | The agent must accept both file uploads (PDF/DOCX) and public web URLs as authoritative sources. | High |
| **PRD-002** | **Grounded RAG Response Synthesis** | The agent must synthesize natural-language answers exclusively from ingested sources without external hallucinations. | High |
| **PRD-003** | **Interactive Citations** | Responses must include superscript citations that open a drawer displaying the source title and excerpt. | High |
| **PRD-004** | **Configurable Content Moderation** | System administrators must be able to select High, Medium, or Low moderation filters. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | File Ingestion | The system shall successfully upload and index a PDF file up to 3 MB into Dataverse storage. | High |
| **FR-002** | Web Ingestion | The system shall index up to 2 sub-levels of a public domain URL for semantic retrieval. | High |
| **FR-003** | Generative Node Activation | When a user submits an utterance not matched to a custom topic, the `Conversational boosting` topic shall execute the `Create generative answers` node. | High |
| **FR-004** | Grounding Verification | The agent shall formulate responses containing inline citations linking to the exact file or web URL. | High |
| **FR-005** | Ambiguity Refusal | When asked an ungrounded question (e.g., *"What is the recipe for chocolate cake?"*), the agent shall state that the information is not found in the documents. | High |
| **FR-006** | Moderation Settings | Setting moderation to **High** shall strictly filter out any speculative responses. | Medium |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Retrieval Speed | Generative answer synthesis shall complete within 3.0 seconds. | Copilot Test Canvas Trace |
| **NFR-002** | Hallucination Rate | Hallucination rate on out-of-domain queries shall be 0% when High Moderation is enabled. | Golden Evaluation Test Set |
| **NFR-003** | Data Privacy | Uploaded files shall remain confined to the tenant boundary and never used to train public LLM models. | Microsoft Trust Center SLA |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Model Engine | Azure OpenAI Service GPT-4o / GPT-4 Turbo (Managed by Copilot Studio) |
| **TR-002** | Ingestion Storage | Microsoft Dataverse File Table (`msydyn_copilotfiles`) |
| **TR-003** | Semantic Search | Azure AI Search (Built-in hybrid keyword + vector indexing) |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As an** employee reviewing corporate benefits,  
* **I want to** ask *"What is the annual dental allowance for dependents?"*,  
* **So that I can** find my coverage limit immediately without reading the entire insurance policy.

**Acceptance Criteria:**
* **AC-001.1:** The copilot extracts the exact dollar figure from the uploaded handbook.
* **AC-001.2:** An inline citation `[1]` appears; clicking it highlights the dental benefits clause.

#### User Story US-002
* **As an** HR compliance officer,  
* **I want the** copilot to refuse to answer questions outside the official handbook,  
* **So that** employees do not receive inaccurate or unauthorized corporate policy guidance.

**Acceptance Criteria:**
* **AC-002.1:** Asking an unrelated question prompts: *"I'm sorry, I couldn't find information about that in the company documents."*

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Ingested PDF documents have selectable text (not scanned flat images without OCR).
* **Dependencies:** Tenant allows Generative AI features under Power Platform Admin Center governance.
* **Risks:** Public website URLs may contain dynamic JavaScript rendering that delays Bing indexing. *Mitigation: Ingest static documentation paths.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-002** | **US-001** | `TC-02-01` |
| **BRD-001** | **PRD-002** | **FR-003, FR-004** | **US-001** | `TC-02-02` |
| **BRD-002** | **PRD-003** | **FR-004** | **US-001** | `TC-02-03` |
| **BRD-003** | **PRD-004** | **FR-005, FR-006** | **US-002** | `TC-02-04` |
