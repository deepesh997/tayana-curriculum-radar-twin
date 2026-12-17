# Requirement Document: SAP & n8n Hands-On Course
## Topic 12: Cycle Count Optimization Agent
### *Official SAP Discovery Center Specification • Process Code: AD.3*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 12 - Cycle Count Optimization Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.3 (Autonomous SCM)** |
| **Catalog Reference** | [Cycle Count Optimization Agent](https://discovery-center.cloud.sap/ai-agent/AD.3-Cycle) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Cycle counting in SAP is usually scheduled by value: A items often, C items rarely. This agent shifts to dynamic risk-based cycle counting, predicting stock discrepancies based on picking velocity, discrepancy history, and transaction adjustments.

Enterprise organizations using SAP S/4HANA Cloud Private Edition frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous SCM. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-12-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_PhysicalInventoryDocHeader and A_WarehouseStorageBin in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-12-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Warehouse physical inventory cycle counting and discrepancy reconciliation) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-12-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-12-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_PHYSICAL_INVENTORY_DOC_SRV and API_WAREHOUSE_STORAGE_BIN_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-12-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "plant": "1010",
  "storage_location": "WH01",
  "high_risk_threshold_score": 70,
  "max_bins_per_schedule": 15,
  "requestor_email": "inventory.lead@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_PHYSICAL_INVENTORY_DOC_SRV and API_WAREHOUSE_STORAGE_BIN_SRV`
* **Primary Entity:** `A_PhysicalInventoryDocHeader and A_WarehouseStorageBin`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_PHYSICAL_INVENTORY_DOC_SRV/A_PhysicalInventoryDocHeader?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "plant": "1010",
  "storage_location": "WH01 - High Velocity Distribution Center",
  "bins_evaluated": 420,
  "high_risk_discrepancy_bins": 3,
  "scheduled_physical_inventory_doc": "1000008412",
  "fiscal_year": "2026",
  "target_bins": [
    {
      "bin": "BIN-A-04-12",
      "material": "FASTENER-HEX-M8",
      "book_qty": 1420,
      "risk_score": 88,
      "reason": "High pick frequency + 3 inventory adjustments in last 30 days"
    },
    {
      "bin": "BIN-C-01-08",
      "material": "MICRO-RELAY-24V",
      "book_qty": 350,
      "risk_score": 79,
      "reason": "Partial pick discrepancy reported by warehouse operator"
    },
    {
      "bin": "BIN-B-12-04",
      "material": "SENSOR-PROX-O",
      "book_qty": 85,
      "risk_score": 74,
      "reason": "Zero-count reconciliation variance in previous period"
    }
  ],
  "estimated_stockout_prevention_value_eur": 14200.0,
  "physical_inventory_sheet_dispatched": true,
  "formatted_markdown": "### \ud83d\udce6 S/4HANA Dynamic Cycle Count: Document #1000008412\n* **Warehouse:** WH01 (Munich Distribution Center)\n* **Target Strategy:** Risk-Driven Dynamic Sampling (420 bins evaluated)\n* **High-Risk Bins Flagged:** 3 bins scheduled for immediate count\n* **Top Discrepancy Risk:** BIN-A-04-12 (`FASTENER-HEX-M8`, Risk: 88/100)\n* **Business Impact:** Mitigates \u20ac14,200.00 line-stoppage risk."
}
```
