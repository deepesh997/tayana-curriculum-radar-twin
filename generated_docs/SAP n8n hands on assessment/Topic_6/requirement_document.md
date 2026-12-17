# Requirement Document: SAP & n8n Hands-On Course
## Topic 6: Contract Leakage and Price Compliance Agent
### *Official SAP Discovery Center Specification • Process Code: AD.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Contract Leakage and Price Compliance Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.2 (Autonomous Spend)** |
| **Catalog Reference** | [Contract Leakage and Price Compliance Agent](https://discovery-center.cloud.sap/ai-agent/6294/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Helps procurement teams identify where purchase-order and invoice prices differ from agreed contract terms. The agent compares transactions with applicable rates, explains potential causes of leakage, and suggests corrective actions.

Enterprise organizations using SAP S/4HANA Cloud Private Edition frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous Spend. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-6-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_PurchaseOrderItem and A_PurchaseContractItem in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-6-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Auditing off-contract purchases and price discrepancies against master purchasing agreements) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-6-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-6-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_PURCHASEORDER_PROCESS_SRV and API_PURCHASECONTRACT_PROCESS_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-6-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "purchase_order": "4500010950",
  "po_item": "10",
  "purchasing_org": "1010",
  "company_code": "1010",
  "tolerance_percentage": 2.0,
  "requestor_email": "procurement.audit@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_PURCHASEORDER_PROCESS_SRV and API_PURCHASECONTRACT_PROCESS_SRV`
* **Primary Entity:** `A_PurchaseOrderItem and A_PurchaseContractItem`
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
  "purchase_order": "4500010950",
  "po_item": "10",
  "material_id": "RAW-STEEL-440",
  "material_name": "Structural Steel Grade 440",
  "po_unit_price": 145.0,
  "po_quantity": 500,
  "contract_matched": "4600000892",
  "contract_item": "10",
  "contract_agreed_price": 128.5,
  "price_variance_per_unit": 16.5,
  "total_leakage_amount": 8250.0,
  "leakage_percentage": 12.84,
  "tolerance_exceeded": true,
  "root_cause": "Off-contract spot purchase; supplier invoiced at catalog list rate rather than negotiated framework rate.",
  "recommended_action": "Issue debit memo to vendor for EUR 8,250.00 and link PO 4500010950 to Master Contract 4600000892.",
  "formatted_markdown": "### \u26a0\ufe0f S/4HANA Contract Leakage Alert: PO #4500010950\n* **Material:** RAW-STEEL-440 (Structural Steel Grade 440)\n* **PO Price:** \u20ac145.00 / unit | **Agreed Contract Price:** \u20ac128.50 / unit\n* **Leakage Detected:** **\u20ac8,250.00** (+12.84% variance over tolerance)\n* **Active Framework Contract:** #4600000892 (Item 10)\n* **Action:** Automated debit memo workflow initiated."
}
```
