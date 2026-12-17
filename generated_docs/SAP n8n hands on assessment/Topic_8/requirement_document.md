# Requirement Document: SAP & n8n Hands-On Course
## Topic 8: Commercial Procurement Request Agent
### *Official SAP Discovery Center Specification • Process Code: AD.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Commercial Procurement Request Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.2 (Autonomous Spend)** |
| **Catalog Reference** | [Commercial Procurement Request Agent](https://discovery-center.cloud.sap/ai-agent/6285/) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Helps procurement teams prepare commercial requests for budget review. The agent brings together the stated business need, commercial context, and supporting justification, then identifies the appropriate approval route.

Enterprise organizations using BTP, Spend Management frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous Spend. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-8-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_PurchaseRequisitionHeader and A_PurchaseReqnItemText in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-8-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Automating Purchase Requisition intake, budget verification, and manager sign-off cards) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-8-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-8-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_PURCHASEREQUISITION_PROCESS_SRV and API_FINPLAN_DATA_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-8-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "request_title": "Enterprise Cloud Server Expansion Q4",
  "cost_center": "10101101",
  "company_code": "1010",
  "material_group": "SERV-CLOUD",
  "estimated_amount": 42000.0,
  "currency": "EUR",
  "business_justification": "Capacity scaling for global ERP migration peak traffic requirements.",
  "requestor_email": "infra.lead@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_PURCHASEREQUISITION_PROCESS_SRV and API_FINPLAN_DATA_SRV`
* **Primary Entity:** `A_PurchaseRequisitionHeader and A_PurchaseReqnItemText`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_PURCHASEREQUISITION_PROCESS_SRV/A_PurchaseRequisitionHeader?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "requisition_id": "PR-TEMP-99214",
  "sap_pr_created": true,
  "sap_pr_number": "1000042819",
  "cost_center": "10101101",
  "cost_center_name": "Core Enterprise IT Services",
  "cost_center_allocated_budget": 500000.0,
  "cost_center_consumed_budget": 385000.0,
  "cost_center_remaining_budget": 115000.0,
  "request_amount": 42000.0,
  "currency": "EUR",
  "budget_status": "APPROVED_WITHIN_BUDGET",
  "budget_utilization_after_request_pct": 85.4,
  "approval_tier": "TIER_2_DIRECTOR",
  "designated_approver": "claudia.schmidt@enterprise.com",
  "approval_card_dispatched": true,
  "formatted_markdown": "### \ud83d\udccb S/4HANA Commercial Requisition #1000042819\n* **Title:** Enterprise Cloud Server Expansion Q4\n* **Cost Center:** 10101101 (Core Enterprise IT Services)\n* **Request Amount:** \u20ac42,000.00 EUR\n* **Budget Check:** \u2705 **PASSED** (\u20ac115,000.00 available)\n* **Approval Route:** Tier 2 Director Sign-off sent to *claudia.schmidt@enterprise.com*."
}
```
