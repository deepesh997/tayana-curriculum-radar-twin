# Requirement Document: SAP & n8n Hands-On Course
## Topic 10: Component Availability Risk Agent
### *Official SAP Discovery Center Specification • Process Code: AD.3*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - Component Availability Risk Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.3 (Autonomous SCM)** |
| **Catalog Reference** | [Component Availability Risk Agent](https://discovery-center.cloud.sap/ai-agent/AD.3-Risk) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Standard SAP predicts supplier delivery dates once a purchase order exists. This use case predicts earlier, where the answer still changes a decision, identifying BOM component shortages and rerouting vendors before production stops.

Enterprise organizations using SAP S/4HANA Cloud Private Edition frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous SCM. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-10-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_ProductionOrder2 and A_ProductionOrderItem in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-10-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Production BOM material shortage detection and proactive vendor re-routing) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-10-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-10-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_PRODUCTION_ORDER_2_SRV and API_MATERIAL_STOCK_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-10-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "production_order": "10004920",
  "plant": "1010",
  "scheduled_start_date": "2026-11-01",
  "risk_tolerance_threshold": 75,
  "requestor_email": "plant.manager@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_PRODUCTION_ORDER_2_SRV and API_MATERIAL_STOCK_SRV`
* **Primary Entity:** `A_ProductionOrder2 and A_ProductionOrderItem`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_PRODUCTION_ORDER_2_SRV/A_ProductionOrder2?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "production_order": "10004920",
  "plant": "1010 - Munich Advanced Assembly",
  "assembly_material": "FG-TURBINE-G4",
  "order_quantity": 25,
  "scheduled_start_date": "2026-11-01",
  "bom_items_analyzed": 14,
  "at_risk_components_count": 1,
  "critical_shortage": {
    "material": "RAW-TITANIUM-BEARING-09",
    "required_quantity": 100,
    "available_stock": 20,
    "inbound_po": "4500010992",
    "po_promised_date": "2026-11-08",
    "days_delayed": 7,
    "risk_score": 92,
    "primary_supplier": "100045 - Precision Metalworks",
    "risk_reason": "Inbound delivery delayed past production start date."
  },
  "proactive_mitigation": {
    "alternate_vendor_identified": true,
    "alternate_supplier_id": "100088 - Schnell Alloys GmbH",
    "expedited_transit_days": 3,
    "projected_delivery_date": "2026-10-30",
    "additional_cost_eur": 650.0,
    "recommendation": "Reroute purchase order 4500010992 to secondary vendor 100088 to safeguard production start."
  },
  "formatted_markdown": "### \u26a0\ufe0f S/4HANA Component Availability Alert: Order #10004920\n* **Assembly:** FG-TURBINE-G4 (25 units) | **Start Date:** Nov 01, 2026\n* **Critical Shortage:** RAW-TITANIUM-BEARING-09 (Deficit: 80 units)\n* **Primary Supplier Delay:** +7 days past scheduled assembly start\n* **Autonomous Mitigation:** Secondary Supplier *Schnell Alloys GmbH* can deliver by Oct 30 (+\u20ac650.00).\n* **Action:** Approval card routed to Plant Manager."
}
```
