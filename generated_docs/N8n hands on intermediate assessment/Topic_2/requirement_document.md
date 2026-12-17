# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 2: Advanced Expressions, PDF Data Extraction & Dynamic Data Transformation

### 🗺️ Document Navigation
**Requirement Document** | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/implementation_plan.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/concept_guide.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/test_plan.md)

---

### 1. Document Control
- **Document Version**: 2.0.0 (Portfolio & Multi-Modal Document Upgrade)
- **Status**: APPROVED
- **Author**: Enterprise Automation Architect
- **Module**: Topic 2 — Data Transformation, Intelligent Document Processing & ERP Synchronization

---

### 2. Business Context & Problem Statement
Enterprises ingest purchase orders and supplier invoices across multiple heterogeneous formats: semi-structured JSON payloads from e-commerce checkouts and unstructured PDF attachments from vendor emails. Processing these manually consumes over 12 hours per week and generates a 4.2% data entry error rate, resulting in invoice discrepancies and delayed accounting cycles.

An enterprise automated pipeline in n8n must ingest both PDF invoice documents and unformatted JSON orders, extract line-item data without external OCR licensing costs, transform and normalize timestamps and currency fields, and push standardized records to the ERP system via Postman Mock or DummyJSON custom endpoints.

---

### 3. Functional Requirements (FR)
- **FR-01 (Multi-Modal Ingestion)**: Ingest both binary PDF invoices and unformatted JSON order records.
- **FR-02 (PDF Text Extraction)**: Parse binary PDF streams into raw text strings using n8n's native **Extract from File (PDF)** node.
- **FR-03 (Intelligent Regex Transformation)**: Use a **Transform Data / Code** node to extract invoice number, vendor name, issue date, itemized line items, and financial totals from unstructured text.
- **FR-04 (DateTime Standardization)**: Convert inconsistent date representations (e.g., `MM/dd/yyyy` vs ISO 8601) to standard UTC ISO 8601 format using Luxon.
- **FR-05 (Financial Aggregations)**: Sanitize string currency values (e.g. `" $129.99 "` or `"499.00 USD"`), compute item subtotal sums, apply discount percentages, and calculate sales tax (8.5%).
- **FR-06 (Canonical Schema Mapping)**: Normalize disparate outputs into an enterprise ERP format using the **Edit Fields (Set)** node.
- **FR-07 (Mock ERP Dispatch)**: Send clean records to a zero-blocker mock ERP server ([DummyJSON Custom Response](https://dummyjson.com/custom-response) or Postman Mock Server).

---

### 4. Technical Constraints (TR)
- **TR-01**: Must execute in self-hosted or cloud n8n (v1.0.0+) without paid external OCR APIs.
- **TR-02**: All intermediate transformations must preserve item line arrays and numerical precision.
- **TR-03**: The workflow must provide an importable JSON payload enabling learners to include the solution in their portfolio.
