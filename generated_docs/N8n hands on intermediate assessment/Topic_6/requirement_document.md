# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 6: Multi-Source Data Aggregation, PDF Invoice Extraction & Workflow Synchronization

### 🗺️ Document Navigation
**Requirement Document** | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/implementation_plan.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/concept_guide.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/test_plan.md)

---

### 1. Document Control
- **Document Version**: 2.0.0 (Multi-Source Document & Financial Aggregation Upgrade)
- **Status**: APPROVED
- **Author**: Enterprise Data Architect

---

### 2. Business Context
Organizations store customer engagement data in CRM platforms, operational orders in SQL databases, and vendor billing expenses in unstructured PDF attachments. To gain an accurate Customer 360 view and calculate true customer profitability, an automated pipeline must aggregate these heterogeneous streams, extract expense line items from binary PDFs, merge records on composite keys (`customerId`), compute live net profit margins, and load unified profiles into an enterprise cloud data warehouse.

---

### 3. Functional Requirements (FR)
- **FR-01 (Multi-Source Ingestion)**: Ingest customer profiles from a CRM API, order balances from a SQL database, and expense invoices from binary PDF files.
- **FR-02 (PDF Expense Extraction)**: Parse binary PDF expense streams using n8n's **Extract from File (PDF)** node.
- **FR-03 (Regex Field Extraction)**: Use a **Transform Data / Code** node to extract `customerId` and numerical expense totals from unstructured PDF text.
- **FR-04 (Multi-Stage Merging)**: Merge CRM records with SQL orders using a **Merge** node (mode: `Merge By Key`), then merge the result with extracted PDF expenses.
- **FR-05 (Customer 360 Metric Computation)**: Compute net revenue margins (`totalRevenue - expenses`), margin percentages, customer tiering, and financial risk flags.
- **FR-06 (Cloud Warehouse Delivery)**: Post unified Customer 360 records to an analytics warehouse mock via [DummyJSON Custom Response](https://dummyjson.com/custom-response) or Postman Mock Server.
