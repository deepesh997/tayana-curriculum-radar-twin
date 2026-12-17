# Requirement Document: SAP & n8n Hands-On Course
## Topic 9: Delivery Creation Agent
### *Official SAP Discovery Center Specification • Process Code: AD.3.4*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Delivery Creation Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.3.4 (Autonomous SCM)** |
| **Catalog Reference** | [Delivery Creation Agent](https://discovery-center.cloud.sap/ai-agent/AD.3.4) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Streamlines delivery creation by guiding users through required steps, validating shipping data, and handling exceptions - reducing manual errors and accelerating outbound fulfillment.

Enterprise organizations using Supply Chain Management, S/4HANA frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous SCM. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-9-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_OutboundDelivery and A_SalesOrderItemScheduleLine in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-9-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Automating outbound delivery generation from confirmed sales orders via API_OUTBOUND_DELIVERY_SRV) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-9-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-9-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_OUTBOUND_DELIVERY_SRV and API_SALES_ORDER_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-9-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "sales_order": "10000451",
  "shipping_point": "1010",
  "due_date": "2026-10-25",
  "auto_pick_pack": true,
  "requestor_email": "warehouse.supervisor@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_OUTBOUND_DELIVERY_SRV and API_SALES_ORDER_SRV`
* **Primary Entity:** `A_OutboundDelivery and A_SalesOrderItemScheduleLine`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_OUTBOUND_DELIVERY_SRV/A_OutboundDelivery?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "outbound_delivery": "8000019283",
  "sales_order": "10000451",
  "shipping_point": "1010 - Frankfurt Logistics Hub",
  "delivery_date": "2026-10-25",
  "total_items": 2,
  "line_items": [
    {
      "item": "10",
      "material": "FG-PUMP-80",
      "ordered_qty": 50,
      "delivered_qty": 50,
      "unit": "PC",
      "status": "CONFIRMED"
    },
    {
      "item": "20",
      "material": "ACC-VALVE-12",
      "ordered_qty": 100,
      "delivered_qty": 100,
      "unit": "PC",
      "status": "CONFIRMED"
    }
  ],
  "total_gross_weight": 1420.5,
  "weight_unit": "KGM",
  "picking_status": "READY_FOR_PICKING",
  "packing_status": "PACK_SLIP_GENERATED",
  "goods_issue_scheduled": "2026-10-26T06:00:00Z",
  "formatted_markdown": "### \ud83d\ude9a S/4HANA Outbound Delivery Created #8000019283\n* **Sales Order:** #10000451 | **Shipping Point:** 1010 (Frankfurt Hub)\n* **Delivery Date:** October 25, 2026\n* **Fulfillment:** 2 Line Items (150 total units / 1,420.5 kg)\n* **Warehouse Action:** Pick slip generated; Goods Issue scheduled."
}
```
