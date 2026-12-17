# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 2: Advanced Expressions, PDF Data Extraction & Dynamic Data Transformation

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/requirement_document.md) | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/implementation_plan.md) | **Concept Guide** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/test_plan.md)

---

### 1. Architectural Deep-Dive: Intelligent Document Processing & Data Normalization

In modern enterprise workflows, incoming data rarely matches target schemas. Systems must handle two fundamentally different data archetypes:
1. **Unstructured Binary Documents (PDFs, Scans)**: Documents arriving as base64 or binary attachments. n8n utilizes the **Extract from File** node to parse binary content into streamable text.
2. **Semi-Structured Messy JSON**: Payloads with irregular timezone offsets, dirty names, and non-numeric currency strings.

```mermaid
graph LR
    subgraph Ingestion
        A1[Binary PDF Invoice]
        A2[Messy JSON Payload]
    end
    subgraph Extraction & Parsing
        A1 --> B1[Extract from File Node]
        B1 --> B2[Code Node: Regex Text Parsing]
    end
    subgraph Transformation
        A2 --> C1[Code Node: Luxon DateTime]
        C1 --> C2[Code Node: Math & Array Reduce]
    end
    subgraph Schema Canonicalization
        B2 --> D[Edit Fields / Set Node]
        C2 --> D
    end
    subgraph ERP Delivery
        D --> E[DummyJSON / Postman Mock ERP]
    end
```

---

### 2. Core Node Deep-Dives

#### A. Extract from File Node (PDF Parsing)
* **Node Type**: `n8n-nodes-base.extractFromFile`
* **Operation**: `Extract from PDF`
* **Mechanism**: Reads the binary stream stored in `$binary.data` and extracts readable ASCII and Unicode text directly from PDF text layers without consuming external OCR tokens.

#### B. Transform Data & Code Nodes (Regex Parsing Engine)
Once the text is extracted, JavaScript regular expressions extract target fields:
```javascript
// Extracting Invoice Number
const invoiceMatch = rawText.match(/INVOICE NUMBER:\s*([A-Z0-9-]+)/i);
const invoiceId = invoiceMatch ? invoiceMatch[1] : null;

// Global regex loop for itemized lines
const itemRegex = /ITEM:\s*([^x]+)x([0-9]+)\s*@\s*([0-9.]+)\s*USD/gi;
let match;
while ((match = itemRegex.exec(rawText)) !== null) {
  items.push({ description: match[1].trim(), qty: parseInt(match[2]), rate: parseFloat(match[3]) });
}
```

#### C. Edit Fields (Set) Node
Transforms varying JSON structures into a unified ERP contract, guaranteeing that downstream nodes always receive predictable field names (`accountName`, `amountPayable`, `erpTransactionId`).

---

### 3. Key Takeaways
> [!TIP]
> Always parse binary files as early in the pipeline as possible to release binary memory buffers and keep n8n execution memory lean.

> [!NOTE]
> Combining n8n's **Extract from File** node with **DummyJSON Custom Response** creates a 100% self-sufficient portfolio demonstration that recruiters can review live.
