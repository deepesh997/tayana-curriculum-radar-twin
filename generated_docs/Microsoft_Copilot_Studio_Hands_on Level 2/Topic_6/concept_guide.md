# Lesson 6: Enterprise Knowledge Assistant with RAG
## Concept Guide • Topic 6: Enterprise Knowledge Assistant with RAG

---

### Architectural Overview
The **Enterprise Knowledge Assistant** employs **Retrieval-Augmented Generation (RAG)** over Microsoft 365 enterprise data. Grounding prevents LLM hallucinations by retrieving relevant text passages from verified corporate repositories before passing them to the generative model.

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Authenticated Employee
    participant Copilot as Copilot Studio RAG Agent
    participant Entra as Microsoft Entra ID (SSO)
    participant Graph as Microsoft Graph Semantic Search
    participant SP as SharePoint / Dataverse
    participant LLM as Azure OpenAI (Generative Model)

    Employee->>Copilot: "What are the travel reimbursement caps for NYC?"
    Copilot->>Entra: Verify User Token (Delegated Auth)
    Entra-->>Copilot: User Identity: sjenkins@contoso.com
    Copilot->>Graph: Query Index with User Security Context
    Graph->>SP: Security Trimming Filter (Read ACL Check)
    SP-->>Graph: Return Authorized Chunks (Corporate_Travel_Guidelines.txt)
    Graph-->>Copilot: Chunks: "NYC hotel maximum is $350/night..."
    Copilot->>LLM: Prompt (User Question + Grounded Context Chunks)
    LLM-->>Copilot: Grounded Answer with Inline Citations [1]
    Copilot->>Employee: "For New York City, lodging is capped at $350/night. [1]"
```

---

### Key Technical Concepts

#### 1. Security Trimming via Microsoft Graph
In an enterprise, two employees asking the exact same question may receive different answers depending on their access rights. When **Authenticate with Microsoft** is enabled:
* The user's Entra ID OAuth token is passed downstream to Microsoft Graph.
* Search queries execute strictly under the user's delegated identity.
* If a document in SharePoint has restricted permissions, Graph excludes it from the RAG search index for that session, eliminating data exfiltration risks.

#### 2. Moderation Thresholds & Hallucination Mitigation
Copilot Studio offers three moderation sensitivity settings:
* **High:** Strictest filter. Requires dense semantic overlap between prompt and knowledge source. Returns no answer if confidence is marginal.
* **Medium (Default):** Balanced synthesis. Allows conversational paraphrasing while remaining grounded.
* **Low:** Maximum flexibility. Synthesizes answers even with sparse source data (higher hallucination risk).
