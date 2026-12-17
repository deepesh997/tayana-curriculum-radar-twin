# Requirement Document: SAP & n8n Hands-On Course
## Topic 18: Days Sales Outstanding (DSO) Insights Agent
### *Official SAP Discovery Center Specification • Process Code: AD.6*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 18 - Days Sales Outstanding (DSO) Insights Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.6 (Business AI Platform)** |
| **Catalog Reference** | [Days Sales Outstanding (DSO) Insights Agent](https://discovery-center.cloud.sap/ai-agent/AD.6-DSO) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Helps finance teams understand why days sales outstanding and overdue receivables have changed. Users can explore balances by customer, company code, region, aging bucket, and simulate cash flow impacts.

Enterprise organizations using SAP S/4HANA, SAP Datasphere frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Business AI Platform. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-18-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_OperationalDataRecord and A_CustomerCompany in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-18-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Cash flow liquidity forecasting and overdue payment clustering across global entities) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-18-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-18-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_JOURNALENTRY_SRV and SAP Datasphere DSO Analytical View) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-18-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "company_code": "1010",
  "fiscal_year": "2026",
  "period": "09",
  "top_debtors_limit": 5,
  "requestor_email": "treasury.vp@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_JOURNALENTRY_SRV and SAP Datasphere DSO Analytical View`
* **Primary Entity:** `A_OperationalDataRecord and A_CustomerCompany`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_JOURNALENTRY_SRV/A_OperationalDataRecord?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "company_code": "1010 - Global Manufacturing Corp",
  "fiscal_period": "09 / 2026",
  "current_dso_days": 46.2,
  "previous_period_dso_days": 41.8,
  "dso_variance_days": 4.4,
  "dso_trend": "DETERIORATING",
  "total_receivables_balance": 18450000.0,
  "overdue_receivables_balance": 3920000.0,
  "overdue_percentage": 21.25,
  "aging_buckets": {
    "current_not_due": 14530000.0,
    "days_1_30": 2100000.0,
    "days_31_60": 1150000.0,
    "days_61_90": 450000.0,
    "days_over_90": 220000.0
  },
  "top_delinquent_debtors": [
    {
      "customer_id": "1000840",
      "name": "Global Retailers Consortium",
      "overdue_eur": 1250000.0,
      "oldest_invoice_days": 74,
      "risk_level": "HIGH"
    },
    {
      "customer_id": "1000210",
      "name": "Nordic Logistics AS",
      "overdue_eur": 890000.0,
      "oldest_invoice_days": 58,
      "risk_level": "MEDIUM"
    }
  ],
  "liquidity_impact_forecast": "Recovering top 2 debtors reduces DSO by 3.8 days and releases \u20ac2.14M working capital.",
  "formatted_markdown": "### \ud83d\udcca S/4HANA & Datasphere DSO Intelligence: Period 09/2026\n* **Current DSO:** **46.2 Days** (+4.4 days vs. prior month / \u26a0\ufe0f Deteriorating)\n* **Total AR Balance:** \u20ac18,450,000.00 | **Overdue:** \u20ac3,920,000.00 (21.2%)\n* **Top Bottleneck:** Global Retailers Consortium (\u20ac1.25M overdue, 74 days)\n* **Working Capital Optimization:** Automated collection campaign generated for \u20ac2.14M."
}
```
