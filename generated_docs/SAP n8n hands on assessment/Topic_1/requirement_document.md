# Requirement Document: SAP & n8n Hands-On Course
## Topic 1: Accounts Payable Orchestration Agent (Cloud ERP)
### *Official SAP Discovery Center Specification • Process Code: AD.1.4*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Accounts Payable Orchestration Agent (Cloud ERP) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | SAP Functional Consultants (FICO/MM), Automation Engineers, Citizen Developers, Integration Leads |
| **Version** | 2.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.1.4 (Autonomous Finance)** |
| **Catalog Reference** | [SAP Discovery Center AI Agents: AD.1.4](https://discovery-center.cloud.sap/ai-assistants/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Accounts Payable clerks in SAP enterprises spend up to 40% of their working hours answering repetitive vendor inquiries and manually researching invoice payment blocks. Most payment delays stem from:
1. Missing Goods Receipts (GR not posted in `MIGO`).
2. Price variances between PO price and Supplier Invoice price exceeding tolerance limits.
3. Ambiguity regarding net due dates, cash discount periods, and payment run schedules (`F110`).

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-AP-01** | Supplier Payment Status Inquiry | Allow suppliers and internal buyers to instantly query the status, net due date, and payment run schedule of any invoice using conversational AI. | Reduces AP inquiry handling time by 50%. |
| **BRD-AP-02** | Automated Discrepancy Detection | Automatically execute 3-way matching between Invoice, Purchase Order, and Goods Receipt to detect quantity or price variances. | Prevents duplicate payments and invoice leakage. |
| **BRD-AP-03** | Root-Cause Payment Block Triage | When an invoice is flagged with a block code (e.g., `R`, `ZL`), identify the exact line item and root cause (e.g., *"Price variance of €25.00 on Item 10"*). | Accelerates invoice dispute resolution by 3x. |
| **BRD-AP-04** | Zero-Hallucination Delivery | All dates, currency figures, and status flags must originate directly from SAP S/4HANA OData service `API_SUPPLIERINVOICE_PROCESS_SRV`. | 100% compliance with financial audit standards. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "supplier_invoice": "5105600123",
  "fiscal_year": "2026",
  "supplier_id": "100045",
  "requestor_email": "supplier.relations@siemens.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_SUPPLIERINVOICE_PROCESS_SRV`
* **Header Query URL:**
  ```text
  GET /sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV/A_SupplierInvoice(SupplierInvoice='5105600123',FiscalYear='2026')?$expand=to_SuplrInvcItemPurOrd&$format=json
  ```
* **PO Verification Query URL:**
  ```text
  GET /sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV/A_PurchaseOrderItem(PurchaseOrder='4500010928',PurchaseOrderItem='10')?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or n8n Webhook mock) returning the sample S/4HANA OData payload. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "invoice_number": "5105600123",
  "fiscal_year": "2026",
  "supplier": "100045 - SIEMENS AG",
  "gross_amount": 14500.00,
  "currency": "EUR",
  "document_date": "2026-09-10",
  "due_date": "2026-10-10",
  "is_blocked": true,
  "blocking_reason": "R - Invoice Verification Block",
  "payment_status": "BLOCKED",
  "discrepancy_details": {
    "type": "PRICE_VARIANCE",
    "po_number": "4500010928",
    "item_number": "10",
    "po_unit_price": 7200.00,
    "invoice_unit_price": 7250.00,
    "variance_amount": 100.00,
    "tolerance_exceeded": true
  },
  "action_required": "Supervisor price approval required or credit memo request to vendor.",
  "formatted_markdown": "### 🧾 SAP Supplier Invoice #5105600123 (FY 2026)\n* **Supplier:** SIEMENS AG (100045)\n* **Gross Amount:** €14,500.00 EUR\n* **Due Date:** October 10, 2026\n* **Payment Status:** ⚠️ **BLOCKED** (`R - Invoice Verification`)\n* **Root Cause:** Price variance on PO 4500010928 / Item 10 (+€100.00 over tolerance)."
}
```
