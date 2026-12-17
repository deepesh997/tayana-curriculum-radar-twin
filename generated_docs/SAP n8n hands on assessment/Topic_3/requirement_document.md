# Requirement Document: SAP & n8n Hands-On Course
## Topic 3: Accounts Receivable Orchestration Agent
### *Official SAP Discovery Center Specification • Process Code: AD.1.5*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Accounts Receivable Orchestration Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | SAP Functional Consultants (FICO/SD), Credit Analysts, Collection Specialists, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.1.5 (Autonomous Finance)** |
| **Catalog Reference** | [SAP Discovery Center AI Agents: AD.1.5](https://discovery-center.cloud.sap/ai-assistants/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Accounts Receivable departments face increasing pressure to reduce Days Sales Outstanding (DSO) and accelerate working capital recovery. Credit controllers spend countless hours manually extracting customer open item ledgers (`FBL5N`), calculating overdue aging buckets, identifying unapplied deductions/credit memos, and drafting collection emails. Delays in identifying disputed items lead to aged delinquent balances and avoidable bad-debt write-offs.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-AR-01** | Real-Time Customer Exposure Inquiry | Retrieve customer credit limits, total open balance, and current credit utilization directly from SAP S/4HANA via natural language. | Reduces customer account review time by 60%. |
| **BRD-AR-02** | Automated Aging Bucket Classification | Group open customer invoices into deterministic aging buckets: Current ($0-30$ days), $31-60$ days, $61-90$ days, and $>90$ days delinquent. | Accelerates cash collection prioritization. |
| **BRD-AR-03** | Dispute & Deduction Identification | Flag invoices with active dispute cases, customer deduction codes, or payment holds. | Reduces dispute resolution cycle time by 40%. |
| **BRD-AR-04** | Automated Dunning Notice Generation | Generate customer payment reminders pre-populated with open invoice numbers, baseline due dates, and bank remittance details. | Enhances on-time customer collections. |
| **BRD-AR-05** | Audit & Financial Compliance | Ensure that all balance calculations and credit limit figures are sourced directly from S/4HANA without model hallucination. | 100% adherence to financial controls. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "customer_id": "1000001",
  "company_code": "1010",
  "include_aging_details": true,
  "requestor_email": "credit.manager@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Step 1 (Customer Master & Credit Limit):**
  ```text
  GET /sap/opu/odata/sap/API_BUSINESS_PARTNER/A_Customer('{{ $json.customer_id }}')?$format=json
  ```
* **Step 2 (Customer Open Accounting Items):**
  ```text
  GET /sap/opu/odata/sap/API_OPERATIONALDOCUMENTITEM_SRV/A_OperationalDocumentItem?$filter=Customer eq '{{ $json.customer_id }}' and CompanyCode eq '{{ $json.company_code }}' and ClearingStatus eq 'Open'&$format=json
  ```

> [!NOTE]
> **Enterprise Credentials & Mock API Alternative**
> * **Production Engagements:** SAP S/4HANA credentials (OAuth2 / Technical User Basic Auth) are provisioned by the client's SAP Basis team or managed via an **SAP BTP Destination**.
> * **Assessment / Demo Practice:** Trainees can connect using a demo account or a **Mock API** endpoint simulating `API_BUSINESS_PARTNER` and `API_OPERATIONALDOCUMENTITEM_SRV`. Switching the base URL connects the workflow to live S/4HANA without altering downstream logic.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "customer_id": "1000001",
  "customer_name": "ACME Industrial Corp",
  "company_code": "1010",
  "currency": "EUR",
  "credit_limit": 100000.00,
  "total_open_balance": 35200.00,
  "credit_utilization_pct": 35.2,
  "aging_buckets": {
    "current_0_30": 20000.00,
    "overdue_31_60": 10200.00,
    "overdue_61_90": 5000.00,
    "overdue_over_90": 0.00
  },
  "open_invoices_count": 3,
  "disputed_items_count": 1,
  "dunning_action_required": "SEND_REMINDER_LEVEL_1",
  "formatted_markdown": "### 💼 Accounts Receivable Account Status (AD.1.5)\n* **Customer:** `1000001 - ACME Industrial Corp`\n* **Credit Limit:** €100,000.00 | **Utilization:** 35.2%\n* **Total Open Balance:** €35,200.00 EUR\n* **Overdue Balance ($>30$ Days):** ⚠️ €15,200.00 EUR\n* **Active Disputes:** 1 invoice under price dispute (€5,000.00)\n* **Action Recommended:** Dispatch Level 1 Dunning Reminder."
}
```
