# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 6: Multi-Source Data Aggregation, PDF Invoice Extraction & Workflow Synchronization

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/requirement_document.md) | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/implementation_plan.md) | **Concept Guide** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/test_plan.md)

---

### 1. Multi-Stream Merging & Binary Document Synchronization
Enterprise ETL workflows frequently encounter synchronization bottlenecks when joining structured tabular databases with unstructured documents.

```mermaid
graph TD
    CRM[CRM Master Profile] --> M1[Merge Node 1: By Key customerId]
    SQL[SQL Database Orders] --> M1
    
    PDF[Binary PDF Expense] --> EXT[Extract from File Node: PDF]
    EXT --> PARSE[Code Node: Regex Extraction]
    
    M1 --> M2[Merge Node 2: Multi-Source Reconciliation]
    PARSE --> M2
    
    M2 --> CALC[Transform Data Node: Customer 360 & Margins]
    CALC --> WH[Cloud Warehouse Mock: DummyJSON / Postman]
```

### 2. Core Node Architecture
* **Extract from File (PDF)**: Decodes binary streams into readable text without external OCR API tokens.
* **Merge Node (`combine: mergeByFields`)**: Pairs items from two independent inputs that share a common identifier (`customerId`).
* **Transform Data / Code Node**: Calculates net financial margins and risk flags.

> [!NOTE]
> When merging multi-source streams, always configure `Include Unmatched` on outer joins to avoid dropping primary customer profiles that lack expense records.
