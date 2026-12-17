# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 07: Enterprise RFP & Proposal Intelligence System
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 06: E-Commerce Engine](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_06_Multi_Channel_Ecommerce_Operations_Engine.md) | **Project 07: Enterprise RFP Intelligence** | [Project 08: Fraud Quarantine](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_08_AI_Data_Quality_and_Fraud_Quarantine_Gateway.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 07: Enterprise RFP & Proposal Intelligence System |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-07** |
| **Difficulty Level** | Very Hard (Enterprise Document AI & Vector RAG Architecture) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Per-RFP Proposal Fee (₹25,000–₹1,00,000) + Monthly Pre-Sales Retainer |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Document Nodes, Code nodes, AI Agent & PostgreSQL nodes
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker) with `vector` Extension
 [3] VECTOR DATABASE   : pgvector, Pinecone, or Qdrant Vector Store
 [4] EMBEDDINGS & LLM  : OpenAI `text-embedding-3-small` + Anthropic Claude 3.5 Sonnet / `gpt-4o`
 [5] MULTI-DOC PARSER  : n8n "Extract from File" (PDF, DOCX, XLSX, Plaintext)
 [6] TEAM COLLABORATION: Slack Webhook / Microsoft Teams (SME section assignment & approval alerts)
 [7] HUMAN APPROVAL    : n8n Form Trigger / Webhook Approval Callback Node (SME Sign-Off)
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Enterprise IT service companies and consulting firms spend 100+ engineer hours per Request for Proposal (RFP) manually reading through 200-page tenders, identifying mandatory compliance criteria, searching historical winning proposals, drafting technical responses, and tracking subject-matter expert (SME) sign-offs. Key failure modes:
1. **Disqualification on Missed Mandatory Criteria:** Missing a single mandatory requirement (e.g. ISO 27001 certification, specific data residency clause) leads to instant tender disqualification.
2. **Hallucinated Product Capabilities:** Sales engineers drafting proposals make ungrounded technical promises, exposing the delivery team to legal penalties.
3. **SME Coordination Delays:** Tracking section reviews via email threads results in missed submission deadlines.

#### 2.2 The Automation Solution
Candidates must build an **Enterprise RFP & Proposal Intelligence System** in n8n that:
* Ingests multi-format RFP documents (PDF, DOCX, XLSX).
* Decomposes the tender into individual atomic requirements using an LLM structuring engine.
* Builds a dynamic **Traceable Compliance Matrix** in PostgreSQL linking every requirement to explicit customer evaluation criteria.
* Searches an approved knowledge base of verified past winning proposals using vector semantic search (`pgvector`/Pinecone).
* Synthesizes draft responses with mandatory **in-line source citations** (Document Name, Section, Page Number).
* Flags unsupported claims (`status: EVIDENCE_MISSING`) when vector similarity is low.
* Routes sections to assigned domain SMEs for mandatory human review via Slack/Form.
* Consolidates approved sections into a unified response document and tracks deadline health.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook Ingest POST /v1/rfp/tender-upload] -->|Binary RFP PDF/DOCX/XLSX| B[Phase 1: Multi-Format Document Parsing Engine]
    B -->|Extracted Document Text Stream| C[Phase 2: LLM Requirement Decomposition Engine]
    
    C -->|Array of Mandatory Requirements| D[Phase 3: Populate PostgreSQL Compliance Matrix]
    D --> E[Phase 4: Split in Batches Looping Process Requirements]
    
    E --> F[Phase 5: Vector Semantic Search pgvector / Pinecone Knowledge Base]
    F -->|Retrieve Winning Historical Passages| G{Semantic Similarity >= 0.80?}
    
    G -->|Yes: Grounded Evidence Located| H[Phase 6: Synthesize Draft Response with Source Citations]
    G -->|No: Unsupported Claim| I[Set Status: EVIDENCE_MISSING & Flag for Manual Drafting]
    
    H --> J[Phase 7: Interactive Human Approval Gate SME Review Slack/Form]
    I --> J
    
    J -->|SME Approves / Edits| K[Update Compliance Matrix & Mark SECTION_APPROVED]
    J -->|SME Rejects| L[Mark REVISION_REQUIRED & Re-Queue]
    
    K --> M{Are All RFP Requirements Approved?}
    M -->|No: More Items| E
    M -->|Yes: 100% Completed| N[Phase 8: Assemble Consolidated Proposal Document & Executive Dashboard]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "vector";

-- 1. Historical Winning Proposal Knowledge Base
CREATE TABLE rfp_knowledge_base (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_title VARCHAR(255) NOT NULL,
    section_name VARCHAR(255) NOT NULL,
    page_number INT,
    content_text TEXT NOT NULL,
    embedding VECTOR(1536) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. RFP Tenders Master Table
CREATE TABLE rfp_tenders (
    tender_id VARCHAR(50) PRIMARY KEY,
    client_name VARCHAR(255) NOT NULL,
    project_title VARCHAR(255) NOT NULL,
    submission_deadline_utc TIMESTAMP WITH TIME ZONE NOT NULL,
    total_requirements_count INT DEFAULT 0,
    approved_requirements_count INT DEFAULT 0,
    status VARCHAR(50) DEFAULT 'IN_PROGRESS', -- IN_PROGRESS, READY_FOR_SUBMISSION, SUBMITTED
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Traceable Compliance Matrix Table
CREATE TABLE compliance_matrix (
    requirement_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tender_id VARCHAR(50) REFERENCES rfp_tenders(tender_id),
    clause_reference VARCHAR(50) NOT NULL, -- e.g. "Section 4.2.1"
    requirement_text TEXT NOT NULL,
    is_mandatory BOOLEAN DEFAULT TRUE,
    assigned_sme VARCHAR(100) NOT NULL,
    proposed_response TEXT,
    supporting_evidence_citations JSONB, -- Array of [{ "doc": "ISO27001_Cert.pdf", "page": 4 }]
    evidence_status VARCHAR(50) NOT NULL, -- GROUNDED_EVIDENCE, EVIDENCE_MISSING, MANUAL_OVERRIDE
    review_status VARCHAR(50) DEFAULT 'PENDING_REVIEW', -- PENDING_REVIEW, APPROVED, REJECTED
    reviewed_by VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Ingestion & Document Decomposition
* **Trigger:** Webhook `POST /v1/rfp/tender-upload` taking binary tender document.
* **Extraction:** Use n8n `Extract from File` to retrieve raw text.
* **LLM Requirement Decomposer:**
  * Pass tender text to `gpt-4o` or Claude 3.5 Sonnet with a strict prompt:
    * Decompose document into atomic requirements.
    * Identify: Clause Number (`clauseReference`), Full Text (`requirementText`), Mandatory Flag (`isMandatory`), and Domain SME Category (`Cloud`, `Security`, `Legal`, `Pricing`).
  * Insert requirements into `compliance_matrix` table.

#### Phase 2 & 3: Vector Semantic Retrieval & Evidence Grounding
* **Vector Search:**
  * For each requirement, generate embedding via `text-embedding-3-small`.
  * Query `rfp_knowledge_base` using Cosine Similarity (`<=>`).
  * Fetch top 2 matching passages and retrieve citation metadata (`document_title`, `section_name`, `page_number`).

#### Phase 4 & 5: Grounded Proposal Drafting Engine
* **Prompt Engineering Constraints:**
  * If top chunk similarity $\ge 0.80$:
    * Generate response draft incorporating technical facts from retrieved context.
    * Mandate in-text citations: e.g. `[Source: Cloud_Architecture_SOP_v2.pdf, Section 3.1, Page 12]`.
    * Set `evidence_status = 'GROUNDED_EVIDENCE'`.
  * If top chunk similarity $< 0.80$:
    * Do NOT hallucinate capabilities.
    * Set `proposed_response = "EVIDENCE REQUIRED: No approved company documentation found verifying compliance with this clause."`
    * Set `evidence_status = 'EVIDENCE_MISSING'`.

#### Phase 6: Interactive SME Human Approval Gate
* **Review Dispatcher:**
  * Send interactive review card via Slack or n8n Form to assigned SME (`assigned_sme`).
  * Form displays: Clause Reference, Requirement, Proposed Response, Source Citations, and Evidence Status flag.
  * SME can edit text directly in form and click `[CONFIRM & APPROVE]`.
  * Update `compliance_matrix.review_status = 'APPROVED'` and record `reviewed_by`.

#### Phase 7: Consolidated Submission Assembly & Deadline Dashboard
* **Consolidation Code Node:**
  * When all requirements are approved (`approved_requirements_count == total_requirements_count`):
    * Assemble full proposal into a formatted Markdown / HTML report.
    * Calculate deadline countdown (hours remaining until `submission_deadline_utc`).
    * Send alert to Pre-Sales Leadership with consolidated proposal download link.

---

### 6. Synthetic Mock Payloads & Test Assets

#### Mock RFP Upload Payload (`POST /v1/rfp/tender-upload`)
```json
{
  "tenderId": "TNDR-BANK-2026-99",
  "clientName": "Standard Chartered Private Bank",
  "projectTitle": "Core Banking AI Automation Platform",
  "submissionDeadlineUtc": "2026-11-15T18:00:00Z"
}
```

#### Mock RFP Text Content (For Testing Parsing)
```text
======================================================================
               TENDER SPECIFICATION: PRIVATE BANKING RFQ
======================================================================
Section 2.1.1 (MANDATORY): The proposed platform must support zero-downtime
automated OAuth2 token refreshes and encrypt all data at rest using AES-256.

Section 2.1.2 (MANDATORY): All customer financial disbursements must
enforce dual human-in-the-loop authorization gates for amounts over ₹50,000.

Section 2.1.3: The vendor must provide native integration with SAP S/4HANA
OData supplier invoice services.
======================================================================
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Grounded Requirement Response** | Section 2.1.1 matched with historical AES-256 policy document (sim = 0.91). | LLM drafts response citing internal security policy; evidence status = GROUNDED; Slack card sent to Security SME; approved. |
| **TC-02** | **Evidence Missing Alert** | Obscure clause not found in knowledge base (sim = 0.54). | Flagged `EVIDENCE_MISSING`; LLM refuses to hallucinate capabilities; highlights gap to SME. |
| **TC-03** | **SME Edit & Approval Gate** | SME modifies proposed response text directly in form. | Database updates proposed_response with SME's edited text; marked APPROVED. |
| **TC-04** | **Deadline Rollover Health Check** | Tender deadline is within 48 hours. | Workflow calculates remaining deadline hours; elevates notification priority to P1 in Slack. |
| **TC-05** | **Full RFP Consolidation** | All 3 requirements marked approved in matrix. | Workflow transitions tender to `READY_FOR_SUBMISSION`; generates consolidated final proposal draft. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is it vital to enforce in-text source citations when generating RFP responses with an LLM?"*
  * **Expected Answer:** In public and enterprise tenders, making unverified technical representations constitutes fraudulent misrepresentation and can lead to immediate contract termination, forfeiture of bid bonds, and blacklisting. Explicit citations prove every claim is backed by approved engineering documentation.
* **Question 2:** *"How does your workflow handle document parsing if an RFP consists of both a text narrative in DOCX and an itemized compliance matrix in XLSX?"*
  * **Expected Answer:** The workflow uses a multi-branch document router inspecting MIME types. The DOCX branch extracts narrative sections via text parsing, while the XLSX branch converts rows into structured JSON tables, uniting both datasets under the same parent `tender_id`.

