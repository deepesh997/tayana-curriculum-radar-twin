# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 15: Production-Ready Business Automation Capstone (Document AI, Multi-System Orchestration & Resilient Rollback)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/requirement_document.md) | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/implementation_plan.md) | **Concept Guide** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/test_plan.md)

---

### 1. Enterprise Multi-System Architecture & Resilient Rollbacks

```mermaid
graph TD
    WH[Webhook Intake: Candidate & Signed PDF] --> EXT[Extract from File Node: PDF]
    EXT --> PARSE[Transform Data Node: Contract Parsing & Idempotency]
    PARSE --> DEC{Is Signed & Valid?}
    
    DEC -->|No| REJ[Log Quarantine & Reject]
    DEC -->|Yes| HRIS[HTTP Request: HRIS BambooHR Mock]
    
    HRIS --> IDP[HTTP Request: Okta IdP Mock]
    IDP --> BUNDLE[Transform Data: Role-Based Hardware]
    BUNDLE --> SPLIT[Item Lists Node: Split Hardware Units]
    SPLIT --> JIRA[HTTP Request: Jira Hardware Requisition Mock]
    JIRA --> SLACK[HTTP Request: Slack Welcome Announcement]
    SLACK --> AUDIT[Code Node: Master Audit Summary]
    
    subgraph Saga Rollback Engine
        ERR[Error Trigger Node] --> ROLLBACK[Code Node: Revoke IdP & Rollback HRIS]
    end
    
    JIRA -.->|On Crash| ERR
```

### 2. Architectural Design Patterns
* **Intelligent Document Processing (IDP)**: Uses `Extract from File (PDF)` to ingest binary contract streams directly in-memory, extracting textual contract provisions without external OCR SaaS fees.
* **Saga Pattern / Compensating Rollbacks**: When integrating multiple distributed cloud systems without a two-phase commit protocol, any failure in step $N$ must trigger compensating undo operations for steps $1$ to $N-1$.
* **Batch Decomposition with Item Lists**: Using n8n's native `Item Lists` node to split array bundles into single-item streams for downstream inventory ticketing.
