# Requirement Document: SAP & n8n Hands-On Course
## Topic 19: Spare Parts Request Processing Agent
### *Official SAP Discovery Center Specification • Process Code: AD.7*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 19 - Spare Parts Request Processing Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.7 (Industry AI)** |
| **Catalog Reference** | [Spare Parts Request Processing Agent](https://discovery-center.cloud.sap/ai-agent/AD.7-Parts) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Process spare part requests and trigger creation of sales quotations or maintenance reservations. Ingests maintenance technician requests, matches part numbers and equipment specs, and reserves stock.

Enterprise organizations using SAP S/4HANA Cloud Private Edition frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Industry AI. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-19-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_MaintenanceOrder and A_ReservationDocumentHeader in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-19-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Plant Maintenance work order spare parts matching, availability check, and reservation) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-19-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-19-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_MAINTENANCEORDER_SRV and API_RESERVATION_DOCUMENT_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-19-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "maintenance_order": "40001928",
  "plant": "1010",
  "part_description_query": "High pressure hydraulic seal ring 45mm",
  "required_quantity": 2,
  "unit": "PC",
  "requestor_email": "technician.braun@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_MAINTENANCEORDER_SRV and API_RESERVATION_DOCUMENT_SRV`
* **Primary Entity:** `A_MaintenanceOrder and A_ReservationDocumentHeader`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_MAINTENANCEORDER_SRV/A_MaintenanceOrder?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "maintenance_order": "40001928",
  "equipment_context": "Hydraulic Stamping Press 400T",
  "catalog_matched_part": {
    "material_number": "PART-SEAL-HYDR-45",
    "oem_description": "Fluorocarbon Elastomer Hydraulic Seal 45x60x10",
    "similarity_score": 96.4,
    "unit_price_eur": 48.5
  },
  "inventory_check": {
    "plant": "1010",
    "storage_location": "SP01 - Central Maintenance Depot",
    "unrestricted_stock": 14,
    "stock_available": true
  },
  "sap_reservation_created": true,
  "reservation_number": "0000084910",
  "reservation_item": "1",
  "material_ready_for_pickup": true,
  "pickup_bin": "AISLE-04-SHELF-B",
  "formatted_markdown": "### \u2699\ufe0f S/4HANA Plant Maintenance Spare Part Reserved (#0000084910)\n* **Order:** #40001928 (Hydraulic Press 400T)\n* **Part Match:** `PART-SEAL-HYDR-45` (Fluorocarbon Seal 45x60x10 / 96.4% confidence)\n* **Stock Availability:** \u2705 14 units in stock at Plant 1010 (SP01)\n* **Reservation:** Created for 2 PC | Location: `AISLE-04-SHELF-B`\n* **Status:** Ready for immediate technician collection."
}
```
