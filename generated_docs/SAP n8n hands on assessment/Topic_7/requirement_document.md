# Requirement Document: SAP & n8n Hands-On Course
## Topic 7: Category Sourcing Opportunity Agent
### *Official SAP Discovery Center Specification • Process Code: AD.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Category Sourcing Opportunity Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.2 (Autonomous Spend)** |
| **Catalog Reference** | [Category Sourcing Opportunity Agent](https://discovery-center.cloud.sap/ai-agent/6297/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Helps category managers identify sourcing opportunities that merit further investigation. The agent looks for patterns such as fragmented supplier spend, repeated demand, and price dispersion across plants.

Enterprise organizations using SAP S/4HANA Cloud Private Edition frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous Spend. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-7-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_PurchaseOrderItem and A_Supplier in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-7-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Spend data clustering, supplier consolidation identification, and RFQ generation) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-7-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-7-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_PURCHASEORDER_PROCESS_SRV and API_BUSINESS_PARTNER) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-7-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "material_group": "L001-IT-HARDWARE",
  "purchasing_org": "1010",
  "timeframe_months": 12,
  "min_supplier_count": 3,
  "requestor_email": "category.lead@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_PURCHASEORDER_PROCESS_SRV and API_BUSINESS_PARTNER`
* **Primary Entity:** `A_PurchaseOrderItem and A_Supplier`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV/A_PurchaseOrderItem?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "material_group": "L001-IT-HARDWARE",
  "material_group_desc": "Enterprise IT Hardware & Peripherals",
  "timeframe_months": 12,
  "total_spend": 2845000.0,
  "currency": "EUR",
  "active_supplier_count": 8,
  "primary_suppliers": [
    {
      "supplier_id": "100021",
      "name": "Dell Technologies",
      "spend": 1240000.0,
      "share_pct": 43.58
    },
    {
      "supplier_id": "100045",
      "name": "HP Enterprise",
      "spend": 890000.0,
      "share_pct": 31.28
    },
    {
      "supplier_id": "100092",
      "name": "Lenovo Global",
      "spend": 415000.0,
      "share_pct": 14.59
    },
    {
      "supplier_id": "Others",
      "name": "5 Fragmented Local Vendors",
      "spend": 300000.0,
      "share_pct": 10.55
    }
  ],
  "price_dispersion_detected": true,
  "consolidation_opportunity_score": 88,
  "estimated_annual_savings": 227600.0,
  "savings_percentage": 8.0,
  "recommendation": "Consolidate 5 peripheral vendors into Primary Supplier 100021 under Global Master Framework Agreement.",
  "rfq_draft_initiated": true,
  "formatted_markdown": "### \ud83c\udfaf S/4HANA Category Sourcing Opportunity: IT Hardware (L001)\n* **Annual Category Spend:** \u20ac2,845,000.00 EUR across 8 vendors\n* **Fragmentation Index:** High (10.55% tail spend across 5 local suppliers)\n* **Consolidation Savings Potential:** **\u20ac227,600.00 EUR** (~8.0% margin improvement)\n* **Action:** Sourcing RFQ draft created for volume consolidation."
}
```
