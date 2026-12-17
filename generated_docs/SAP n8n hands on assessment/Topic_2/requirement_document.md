# Requirement Document: SAP & n8n Hands-On Course
## Topic 2: Accounting Accruals Agent (Cloud ERP)
### *Official SAP Discovery Center Specification • Process Code: AD.1.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Accounting Accruals Agent (Cloud ERP) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | SAP Functional Consultants (FICO/MM), Financial Accountants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.1.2 (Autonomous Finance)** |
| **Catalog Reference** | [SAP Discovery Center AI Agents: AD.1.2](https://discovery-center.cloud.sap/ai-assistants/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
During period-end close, finance teams manually reconcile hundreds of purchase orders where goods or services have been delivered, but the supplier invoice has not yet been processed. Manually calculating accruals, cross-referencing G/L accounts, and creating journal entries takes up to 3 to 5 business days per month, introduces human calculation errors, and delays financial closing statements.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-ACC-01** | Unbilled Goods Receipt Identification | Automatically query SAP S/4HANA to identify all PO items with delivered quantities exceeding invoiced quantities (`DeliveredQty > InvoicedQty`). | Accelerates period-end close cycle by 50%. |
| **BRD-ACC-02** | Automated Linear Accrual Math | Compute the exact accrual balance for each line item deterministically: $(\text{Delivered} - \text{Invoiced}) \times \text{Net Price}$. | Eliminates 100% of manual calculation discrepancies. |
| **BRD-ACC-03** | Threshold-Based Governance (HITL) | Accrual amounts exceeding corporate risk threshold (e.g., $\ge \$5,000.00$) must pause for finance manager approval via interactive card before posting. | Enforces strict financial risk controls and SOX compliance. |
| **BRD-ACC-04** | Automated S/4HANA Journal Entry Posting | Generate and post balanced double-entry accounting records (Debit Expense, Credit Accrued Liabilities) with an automated reversal date set to the first day of the following period. | Zero-touch G/L entry generation. |
| **BRD-ACC-05** | Audit Logging & Conversational Summary | Return a structured Markdown summary card to Joule Studio containing the posted S/4HANA Document Number, fiscal year, and cost center breakdown. | Provides full audit traceability. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "company_code": "1010",
  "fiscal_year": "2026",
  "posting_period": "09",
  "cost_center": "10101101",
  "approval_threshold": 5000.00,
  "auto_post": true,
  "requestor_email": "accountant.jones@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Step 1 (Fetch Unbilled Deliveries):**
  ```text
  GET /sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV/A_PurchaseOrderItem?$filter=CompanyCode eq '1010' and GoodsReceiptIsExpected eq true&$format=json
  ```
* **Step 2 (Post Journal Entry):**
  ```text
  POST /sap/opu/odata/sap/API_JOURNALENTRY_SRV/A_JournalEntryCreateRequest
  ```

> [!NOTE]
> **Enterprise Credentials & Mock API Alternative**
> * **Production Engagements:** SAP S/4HANA connection credentials (OAuth2 / Technical User Basic Auth) are provisioned by the client's SAP Basis team or managed via an **SAP BTP Destination**.
> * **Assessment / Demo Practice:** Trainees can connect using a demo account or a **Mock API** endpoint simulating `API_PURCHASEORDER_PROCESS_SRV` and `API_JOURNALENTRY_SRV`. Switching the base URL connects the workflow to live S/4HANA without altering downstream logic.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "accounting_period": "09/2026",
  "company_code": "1010",
  "total_accrual_amount": 14500.00,
  "currency": "EUR",
  "action_taken": "POSTED",
  "sap_document_number": "100004928",
  "reversal_date": "2026-10-01",
  "items_processed": 2,
  "items": [
    {
      "po_number": "4500010928",
      "po_item": "10",
      "material": "P-100",
      "unbilled_quantity": 2,
      "unit_price": 7250.00,
      "accrual_amount": 14500.00,
      "expense_gl": "61000000",
      "liability_gl": "21100000",
      "cost_center": "10101101"
    }
  ],
  "formatted_markdown": "### 📊 SAP Period-End Accruals Summary (AD.1.2)\n* **Company Code:** `1010` | **Period:** `09/2026`\n* **Total Accrued Amount:** €14,500.00 EUR\n* **S/4HANA Journal Entry:** `100004928`\n* **Reversal Scheduled:** October 1, 2026\n* **Status:** ✅ **POSTED & BALANCED**"
}
```
