# Requirement Document: SAP & n8n Hands-On Course
## Topic 20: Tender Analysis Agent
### *Official SAP Discovery Center Specification • Process Code: AD.7*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 20 - Tender Analysis Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.7 (Industry AI)** |
| **Catalog Reference** | [Tender Analysis Agent](https://discovery-center.cloud.sap/ai-agent/AD.7-Tender) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Draft quotes to boost sales efficiency and increase revenue with an AI agent. Parses technical RFQ tender specifications, matches customer requirements with ERP product bills of materials, and calculates competitive bid margins.

Enterprise organizations using SAP Intelligent Product Recommendation frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Industry AI. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-20-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_SourcingProject and A_BillOfMaterial in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-20-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Automated RFQ tender specification parsing, BOM matching, and bid margin evaluation) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-20-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-20-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_PURCHASEREQUISITION_PROCESS_SRV and API_BILL_OF_MATERIAL_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-20-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "tender_id": "TENDER-MUNICIPAL-2026-08",
  "client_name": "City of Vienna Water Authority",
  "submission_deadline": "2026-11-20",
  "target_margin_pct": 22.0,
  "line_items": [
    {
      "item": 1,
      "description": "Submersible Wastewater Pump 150kW with telemetry sensor",
      "requested_qty": 6
    }
  ],
  "requestor_email": "bid.director@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_PURCHASEREQUISITION_PROCESS_SRV and API_BILL_OF_MATERIAL_SRV`
* **Primary Entity:** `A_SourcingProject and A_BillOfMaterial`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_PURCHASEREQUISITION_PROCESS_SRV/A_SourcingProject?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "tender_id": "TENDER-MUNICIPAL-2026-08",
  "client_name": "City of Vienna Water Authority",
  "submission_deadline": "2026-11-20",
  "bid_feasibility_score": 94,
  "matched_products": [
    {
      "tender_item": 1,
      "catalog_material": "FG-PUMP-SUBMERSIBLE-150KW",
      "bom_explosion_verified": true,
      "unit_manufacturing_cost_eur": 18200.0,
      "unit_bid_price_eur": 23333.33,
      "line_bid_total_eur": 140000.0,
      "projected_margin_pct": 22.0,
      "compliance_exceptions": "None. Meets all municipal acoustic & corrosion specs."
    }
  ],
  "total_bid_value_eur": 140000.0,
  "total_estimated_cost_eur": 109200.0,
  "total_projected_gross_profit_eur": 30800.0,
  "overall_bid_margin_pct": 22.0,
  "sap_sales_quotation_draft": "200001092",
  "risk_assessment": "LOW_EXECUTION_RISK",
  "formatted_markdown": "### \ud83d\udccb S/4HANA Tender Proposal Generated: Vienna Water (#TENDER-MUNICIPAL-2026-08)\n* **Client:** City of Vienna Water Authority | **Deadline:** Nov 20, 2026\n* **Feasibility Score:** 94/100 (100% technical BOM match)\n* **Bid Value:** **\u20ac140,000.00 EUR** (Cost: \u20ac109,200.00 / Profit: \u20ac30,800.00)\n* **Target Margin:** 22.0% achieved\n* **Draft Quotation:** SAP S/4HANA Sales Quote **#200001092** created for executive sign-off."
}
```
