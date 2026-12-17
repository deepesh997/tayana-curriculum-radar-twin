# Requirement Document: SAP & n8n Hands-On Course
## Topic 5: Central Purchase Contract Agent
### *Official SAP Discovery Center Specification • Process Code: AD.2.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Central Purchase Contract Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Strategic Buyers, Category Managers, SCM/MM Functional Consultants, Integration Architects |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.2.2 (Autonomous Spend)** |
| **Catalog Reference** | [SAP Discovery Center AI Agents: 6233 (Infosys/SAP)](https://discovery-center.cloud.sap/ai-agent/6233/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Procurement organizations struggle to manage the lifecycle of hundreds of enterprise purchasing contracts. Category managers lack automated visibility into contract spend consumption, resulting in under-utilization penalties, missed volume rebates, and contract expiration blindspots. Furthermore, when contracts expire or exhaust their target values, subsequent purchase orders are placed at unfavorable spot prices.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-CON-01** | Real-Time Contract Spend Tracking | Monitor released contract spend vs. total target commitment value directly from SAP S/4HANA via natural language. | Reduces contract monitoring overhead by 70%. |
| **BRD-CON-02** | Automated Expiration Alerts | Automatically calculate days remaining until contract validity end date and alert procurement teams at 90, 60, and 30 days. | Eliminates 100% of unmanaged contract lapses. |
| **BRD-CON-03** | Over-Consumption & Leakage Detection | Detect contracts exceeding 90% of target value and recommend negotiation of amended volume tiers. | Prevents off-contract pricing leakage. |
| **BRD-CON-04** | Call-Off Order Proposal Generation | Provide buyers with one-click release order creation proposals against active, valid central contracts. | Accelerates purchase order turnaround time. |
| **BRD-CON-05** | Audit & Governance Traceability | Ensure that all contract balances, vendor IDs, and material prices are sourced directly from SAP S/4HANA without model hallucination. | Guarantees compliance with procurement policies. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "purchase_contract": "4600000123",
  "purchasing_org": "1010",
  "expiry_alert_days": 60,
  "requestor_email": "category.manager@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Step 1 (Fetch Contract Header & Items):**
  ```text
  GET /sap/opu/odata/sap/API_PURCHASECONTRACT_PROCESS_SRV/A_PurchaseContract('4600000123')?$expand=to_PurchaseContractItem&$format=json
  ```

> [!NOTE]
> **Enterprise Credentials & Mock API Alternative**
> * **Production Engagements:** SAP S/4HANA credentials (OAuth2 / Technical User Basic Auth) are provisioned by the client's SAP Basis team or managed via an **SAP BTP Destination**.
> * **Assessment / Demo Practice:** Trainees can connect using a demo account or a **Mock API** endpoint simulating `API_PURCHASECONTRACT_PROCESS_SRV`. Switching the base URL connects the workflow to live S/4HANA without altering downstream logic.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "contract_number": "4600000123",
  "supplier": "100045 - SIEMENS AG",
  "purchasing_org": "1010",
  "target_amount": 500000.00,
  "released_amount": 425000.00,
  "remaining_amount": 75000.00,
  "consumption_pct": 85.0,
  "currency": "EUR",
  "validity_start": "2026-01-01",
  "validity_end": "2026-11-30",
  "days_until_expiry": 47,
  "lifecycle_status": "EXPIRING_SOON",
  "items_count": 2,
  "recommended_action": "Contract expires in 47 days with 85% consumed. Initiate supplier renewal negotiations immediately.",
  "formatted_markdown": "### 📜 SAP Central Purchase Contract Status (AD.2.2)\n* **Contract:** `4600000123` | **Supplier:** SIEMENS AG (100045)\n* **Target Amount:** €500,000.00 EUR | **Consumed:** **85.0%** (€425,000.00)\n* **Remaining Balance:** €75,000.00 EUR\n* **Validity End:** November 30, 2026 (⚠️ **Expires in 47 days**)\n* **Action Required:** Initiate contract extension or new RFQ before expiry."
}
```
