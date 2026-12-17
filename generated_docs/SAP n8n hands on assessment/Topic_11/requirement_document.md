# Requirement Document: SAP & n8n Hands-On Course
## Topic 11: Batch Optimization Agent
### *Official SAP Discovery Center Specification • Process Code: AD.3.5*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 11 - Batch Optimization Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.3.5 (Autonomous SCM)** |
| **Catalog Reference** | [Batch Optimization Agent](https://discovery-center.cloud.sap/ai-agent/AD.3.5) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Optimize batch inventory to prevent value loss. The Batch Optimization Agent empowers inventory controllers to proactively identify at-risk chemical and pharmaceutical batches, evaluate shelf-life expiration dates (SLED), and allocate FEFO reservations.

Enterprise organizations using SAP S/4HANA Cloud Private Edition frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous SCM. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-11-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_Batch and A_MaterialStock in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-11-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Chemical/Pharma batch allocation, shelf-life expiration tracking, and inventory reservation) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-11-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-11-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_BATCH_SRV and API_MATERIAL_STOCK_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-11-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "material_number": "CHEM-SOLVENT-99",
  "plant": "1010",
  "storage_location": "101A",
  "expiry_horizon_days": 90,
  "requestor_email": "qm.lead@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_BATCH_SRV and API_MATERIAL_STOCK_SRV`
* **Primary Entity:** `A_Batch and A_MaterialStock`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_BATCH_SRV/A_Batch?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "material_number": "CHEM-SOLVENT-99",
  "material_description": "Industrial Solvent High Purity (Grade 99)",
  "plant": "1010 - Munich Chemical Operations",
  "total_unrestricted_stock": 4500.0,
  "base_unit": "L",
  "batches_analyzed": 4,
  "expired_batches_count": 0,
  "at_risk_batches_count": 1,
  "critical_batch": {
    "batch_id": "BATCH-2025-08A",
    "current_stock": 1200.0,
    "manufacture_date": "2025-08-15",
    "shelf_life_expiration_date": "2026-11-15",
    "days_to_expiration": 24,
    "risk_tier": "CRITICAL_EXPIRY_RISK",
    "quarantine_recommended": false,
    "retest_required": true,
    "fefo_priority_rank": 1
  },
  "fefo_allocation_recommendation": "Prioritize Batch BATCH-2025-08A for upcoming Production Order #10005120 before Nov 10, 2026 to prevent \u20ac18,400.00 write-off.",
  "formatted_markdown": "### \ud83e\uddea S/4HANA Batch Optimization Alert: CHEM-SOLVENT-99\n* **Material:** Industrial Solvent Grade 99 (Plant 1010 / Loc 101A)\n* **Active Stock:** 4,500 L across 4 batches\n* **At-Risk Batch:** **BATCH-2025-08A** (1,200 L) expires in **24 days** (Nov 15, 2026)\n* **FEFO Strategy:** Mandatory allocation to outbound order #10005120\n* **Financial Protection:** Avoids \u20ac18,400.00 obsolescence scrap."
}
```
