# Requirement Document: SAP & n8n Hands-On Course
## Topic 4: AP Exception Agent
### *Official SAP Discovery Center Specification • Process Code: AD.1.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - AP Exception Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | SAP Functional Consultants (FICO/MM), Accounts Payable Managers, Citizen Developers, Integration Leads |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.1.2 (Autonomous Finance)** |
| **Catalog Reference** | [SAP Discovery Center AI Agents: AD.1.2 (T-Systems/SAP)](https://discovery-center.cloud.sap/ai-assistants/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
In enterprise Accounts Payable, up to 15-20% of supplier invoices fail automated invoice verification (`MIRO`) and enter a payment block. Many of these invoices carry substantial cash discount terms (e.g., $2/10\text{ net }30$). Because AP clerks must manually research each block, discount windows frequently lapse, resulting in hundreds of thousands of dollars in lost early-payment savings per quarter.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-EX-01** | Proactive Blocked Invoice Scanning | Automatically monitor SAP S/4HANA for newly blocked supplier invoices without requiring manual user execution. | Reduces exception identification latency from 48 hours to $< 5$ minutes. |
| **BRD-EX-02** | Cash Discount Expiration Tracking | Calculate hours remaining until early-payment discount expiration and prioritize invoices by potential cash savings at risk. | Captures up to 85% of previously lost cash discounts. |
| **BRD-EX-03** | Root-Cause Exception Classification | Categorize payment blocks into distinct actionable types: Price Variance, Quantity Overbill, Missing Goods Receipt, or Manual Management Hold. | Accelerates invoice dispute triage by 3x. |
| **BRD-EX-04** | One-Click Remediation Proposals | Formulate exact remediation steps (e.g. Notify Buyer for Price Approval, Request Vendor Credit Memo, Expedite Warehouse GR). | Streamlines inter-departmental collaboration. |
| **BRD-EX-05** | Audit & Governance Traceability | Ensure all exception classifications, timestamps, and savings calculations are recorded in audit logs. | 100% compliance with financial internal controls. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "company_code": "1010",
  "min_invoice_amount": 1000.00,
  "discount_urgency_hours": 48,
  "requestor_email": "ap-supervisor@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Step 1 (Query Blocked Invoices):**
  ```text
  GET /sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV/A_SupplierInvoice?$filter=CompanyCode eq '1010' and PaymentBlockingReason ne ''&$expand=to_SuplrInvcItemPurOrd&$format=json
  ```
* **Step 2 (Query PO Item for Tolerance Comparison):**
  ```text
  GET /sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV/A_PurchaseOrderItem(PurchaseOrder='4500010928',PurchaseOrderItem='00010')?$format=json
  ```

> [!NOTE]
> **Enterprise Credentials & Mock API Alternative**
> * **Production Engagements:** SAP S/4HANA credentials (OAuth2 / Technical User Basic Auth) are provisioned by the client's SAP Basis team or managed via an **SAP BTP Destination**.
> * **Assessment / Demo Practice:** Trainees can connect using a demo account or a **Mock API** endpoint simulating `API_SUPPLIERINVOICE_PROCESS_SRV`. Switching the base URL connects the workflow to live S/4HANA without altering downstream logic.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "company_code": "1010",
  "blocked_invoices_count": 1,
  "total_cash_discount_at_risk": 290.00,
  "high_priority_exceptions": [
    {
      "invoice_number": "5105600123",
      "fiscal_year": "2026",
      "supplier": "100045 - SIEMENS AG",
      "gross_amount": 14500.00,
      "currency": "EUR",
      "blocking_code": "R",
      "root_cause": "PRICE_VARIANCE",
      "cash_discount_pct": 2.0,
      "discount_amount_at_risk": 290.00,
      "discount_expiration_date": "2026-09-20T23:59:59",
      "hours_remaining": 36,
      "urgency_level": "CRITICAL",
      "recommended_action": "Approve price variance (+€25/unit) or request credit memo before Sept 20 to capture €290 discount."
    }
  ],
  "formatted_markdown": "### ⚠️ SAP AP Exception Alert: Cash Discount at Risk!\n* **Invoice:** `5105600123` | **Supplier:** SIEMENS AG\n* **Gross Amount:** €14,500.00 EUR\n* **Discount at Risk:** 🚨 **€290.00** (2% discount expiring in **36 hours**)\n* **Blocking Reason:** `R - Price Variance` on PO 4500010928\n* **Action:** Review price discrepancy immediately to capture €290 discount."
}
```
