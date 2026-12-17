# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 6: Multi-Source Data Aggregation, PDF Invoice Extraction & Workflow Synchronization

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/requirement_document.md) | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/implementation_plan.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_6/concept_guide.md) | **Test Plan**

---

### 1. Test Cases

| Test Case ID | Test Category | Target Node | Input Conditions | Expected Result | Priority |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-001** | Document Extraction | `Extract_PDF_Invoice` | Synthesized binary PDF expense report | Extracts text containing customer IDs and expense sums. | Critical |
| **TC-002** | Regex Transformation | `Transform_ParseInvoiceText` | Extracted text stream | Returns structured JSON with `customerId: 'CUST-1001'` and `pdfExpenseUSD: 12500.00`. | High |
| **TC-003** | Key Merging | `Merge_CRM_With_SQL` | CRM and SQL items with matching `customerId` | Emits single unified item containing both company metadata and order balances. | Critical |
| **TC-004** | Document Merging | `Merge_With_PDFExpenses` | Merged profile and extracted PDF expense | Merges expense total into customer profile without dropping unmatched records. | Critical |
| **TC-005** | Financial Metrics | `Transform_ComputeCustomer360` | Profile with $145.2K spend and $12.5K expense | Computes net margin of $132.7K, margin % of 91.4%, and tier 'Enterprise Tier 1'. | High |
| **TC-006** | Warehouse Export | `HTTP_PostToWarehouse` | Customer 360 JSON record | Receives `200 OK` from DummyJSON Custom Response URL or Postman Mock. | High |
