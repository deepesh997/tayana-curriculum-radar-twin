# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 2: Advanced Expressions, PDF Data Extraction & Dynamic Data Transformation

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/requirement_document.md) | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/implementation_plan.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_2/concept_guide.md) | **Test Plan**

---

### 1. Test Strategy Overview
This test plan validates multi-modal document extraction (PDF) and data normalization across heterogeneous streams before ERP ingestion.

---

### 2. Detailed Test Cases

| Test Case ID | Test Category | Target Node | Input Conditions | Expected Result | Priority |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-001** | Binary Processing | `Extract_PDF_Text` | Binary PDF stream synthesized in memory | Extracts raw textual stream including `INVOICE NUMBER` and line items. | Critical |
| **TC-002** | Data Transformation | `Transform_ParsePDFInvoice` | Raw PDF text with 2 item lines | Returns structured JSON with `orderId: 'INV-PDF-2026-904'`, line items array of length 2, and calculated total. | High |
| **TC-003** | Date Normalization | `Code_NormalizeDates` | Slashed date `10/14/2026` with timezone `America/New_York` | Standardized to ISO 8601 UTC timestamp `2026-10-14T04:00:00.000Z`. | High |
| **TC-004** | Financial Calculation | `Transform_ProcessLineItems` | Messy currency `$129.99` with 10% discount and 8.5% tax | Strips symbols, calculates line totals, subtracts discount, and computes correct tax. | High |
| **TC-005** | Schema Standardization | `Edit_Fields_StandardizeERP` | Multi-source items (PDF + JSON) | Maps both sources into unified keys (`documentType`, `accountName`, `amountPayable`). | Critical |
| **TC-006** | Cloud Mock Delivery | `HTTP_PostCleanOrderToERP` | Clean ERP JSON payload | Receives `200 OK` response from DummyJSON Custom Response URL or Postman Mock. | High |
