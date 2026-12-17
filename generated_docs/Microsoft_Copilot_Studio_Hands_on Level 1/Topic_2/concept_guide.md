# Lesson 2: Knowledge-Based FAQ Copilot (Public Web & Documents)
## Concept Guide • Topic 2: Knowledge-Based FAQ Copilot

---

### Overview

Traditional chatbots require manual authoring of hundreds of static question-and-answer pairs. When company policies change or documents update, manual chatbots quickly become outdated and brittle. Microsoft Copilot Studio fundamentally solves this limitation with **Generative Answers** powered by **Retrieval-Augmented Generation (RAG)**.

In this module, learners will build an intelligent **Knowledge-Based FAQ Copilot** that automatically indexes unstructured company data—such as public web domains and uploaded policy PDF/Word documents—to answer questions in real time with verifiable citations, without writing single-turn rule-based dialog branches.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Explain** the RAG (Retrieval-Augmented Generation) pipeline inside Copilot Studio.
2. **Connect** and manage enterprise knowledge sources (Uploaded PDF/Word files and Public Web URLs).
3. **Configure** conversational **Content Moderation** sensitivity levels (High, Medium, Low).
4. **Evaluate** AI-generated responses for factual accuracy, grounding, and citation attribution.
5. **Architect** hybrid conversational patterns combining deterministic fallback with generative search.

---

### 1. How Generative Answers (RAG) Works in Copilot Studio

The RAG architecture decouples knowledge storage from the language model, ensuring the AI only answers based on vetted, authorized enterprise documents:

```mermaid
sequenceDiagram
    autonumber
    actor Employee as User / Employee
    participant Copilot as Copilot Studio Engine
    participant Index as Vector Search / Document Index
    participant LLM as Azure OpenAI (GPT Engine)

    Employee->>Copilot: Asks: "What is our reimbursement limit for business meals?"
    Note over Copilot: Generative Orchestrator identifies question requires Knowledge
    Copilot->>Index: Semantic search query across uploaded PDFs & Web sources
    Index-->>Copilot: Returns top relevant text chunks + document metadata
    Note over Copilot: Augments prompt with retrieved snippets and guardrails
    Copilot->>LLM: System Prompt + Context Chunks + User Question
    LLM-->>Copilot: Synthesizes grounded answer with inline citations [1]
    Note over Copilot: Evaluates Content Moderation filters
    Copilot->>Employee: Delivers answer with clickable source citations & references
```

---

### 2. Supported Knowledge Sources in Copilot Studio

Copilot Studio supports multiple knowledge ingestion channels:

| Knowledge Source Type | Ingestion Mechanism | Best Used For | Key Constraints |
| :--- | :--- | :--- | :--- |
| **Uploaded Files (PDF / DOCX / TXT)** | Ingested and stored directly in Microsoft Dataverse file storage. | Internal policies, employee handbooks, SOP manuals, compliance guidelines. | File size limits (up to 512 MB total per bot; max 3 MB per individual file for direct upload). |
| **Public Web URLs** | Bing-indexed search across public domain hierarchies (up to 2 levels deep). | Public product documentation, company FAQs, customer-facing knowledge bases. | Must be publicly indexable (cannot be behind login screens or VPNs). |
| **SharePoint & OneDrive** | Graph API search with Entra ID security trimming. | Departmental intranets, sensitive company manuals, active document libraries. | Requires Entra ID user authentication (covered in Topic 7). |
| **Dataverse Tables** | Direct semantic indexing of Dataverse records. | Structured CRM leads, asset lists, ERP records. | Requires Dataverse schema definition (covered in Topic 9). |

---

### 3. Moderation Sensitivity Levels

Under **Generative AI Settings**, Copilot Studio allows administrators to tune the strictness of the response synthesis engine:

```mermaid
graph LR
    Low["Low Moderation"] --> Med["Medium Moderation (Default)"] --> High["High Moderation"]
    Low -.->|Answers more broadly, higher hallucination risk| Low
    Med -.->|Balanced precision and coverage| Med
    High -.->|Strict grounding, will say 'I don't know' if confidence is low| High
```

* **High:** The copilot will only generate an answer if the relevant information is explicitly and unequivocally stated in the source documents. If there is slight ambiguity, it triggers the fallback response. Recommended for legal, compliance, and medical policies.
* **Medium (Default):** Balanced threshold providing natural, conversational synthesis while remaining grounded in source text.
* **Low:** Higher generative leeway; useful for broad creative inquiries, but increases the risk of hallucination in enterprise settings.

---

### 4. Citation and Verification Architecture

Every generative answer produced by Copilot Studio includes **Footnote Citations**:
* When an employee hovers over or clicks a citation number `[1]`, a citation drawer opens displaying the exact text snippet extracted from the source document.
* Clicking the link opens the original PDF page or web URL.
* This auditability eliminates the "black box" risk of generative AI, ensuring enterprise trust and compliance.

---

### 5. Portfolio Showcase Value

Adding this project to your professional portfolio demonstrates:
* Implementation of Retrieval-Augmented Generation (RAG) in enterprise workflows without writing custom Python code or managing Pinecone/LangChain vector databases.
* Expertise in transforming static PDF documents into an interactive, cited organizational intelligence engine.
* Deep knowledge of AI governance, content moderation controls, and enterprise citation compliance.
