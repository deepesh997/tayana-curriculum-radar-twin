# Requirement Document: SAP & n8n Hands-On Course
## Topic 14: Compensation Guidance Agent
### *Official SAP Discovery Center Specification • Process Code: AD.4.4*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 14 - Compensation Guidance Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.4.4 (Autonomous HCM)** |
| **Catalog Reference** | [Compensation Guidance Agent](https://discovery-center.cloud.sap/ai-agent/AD.4.4-Comp) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
AI-powered, fair, consistent, and policy-aligned compensation recommendations. Evaluates employee merit salary increases against pay grade ranges, compa-ratio benchmarks, and organizational budget pools.

Enterprise organizations using SAP SuccessFactors Employee Central frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous HCM. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-14-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query EmpCompInfo and CompSalaryRange in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-14-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Evaluating employee merit compensation against market benchmarks and budget limits) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-14-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-14-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (SuccessFactors EmpCompInfo and CompSalaryRange OData) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-14-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "employee_id": "EMP-410292",
  "proposed_increase_pct": 6.5,
  "performance_rating": "EXCEEDS_EXPECTATIONS",
  "department_budget_remaining": 45000.0,
  "currency": "EUR",
  "requestor_email": "manager.meyer@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `SuccessFactors EmpCompInfo and CompSalaryRange OData`
* **Primary Entity:** `EmpCompInfo and CompSalaryRange`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/SuccessFactors/EmpCompInfo?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "employee_id": "EMP-410292",
  "employee_name": "Marcus Vance",
  "job_title": "Senior Solutions Architect",
  "pay_grade": "GRADE-12",
  "salary_range": {
    "minimum": 95000.0,
    "midpoint": 120000.0,
    "maximum": 145000.0
  },
  "current_base_salary": 112000.0,
  "current_compa_ratio": 93.33,
  "proposed_increase_pct": 6.5,
  "proposed_new_salary": 119280.0,
  "projected_compa_ratio": 99.4,
  "merit_guideline_benchmark_pct": 5.5,
  "policy_compliance_status": "COMPLIANT_WITHIN_GUIDELINES",
  "variance_from_benchmark_pct": 1.0,
  "departmental_budget_impact": 7280.0,
  "budget_approved": true,
  "manager_approval_card_dispatched": true,
  "formatted_markdown": "### \ud83d\udca1 S/4HANA & SuccessFactors Compensation Guidance: Marcus Vance\n* **Current Base:** \u20ac112,000.00 (Compa-Ratio: 93.3% / Grade 12)\n* **Performance:** Exceeds Expectations | **Proposed Increase:** 6.5%\n* **Projected Base:** **\u20ac119,280.00** (New Compa-Ratio: 99.4%)\n* **Policy Check:** \u2705 **COMPLIANT** (+1.0% justified by top-tier performance)\n* **Budget Impact:** \u20ac7,280.00 deducted from \u20ac45,000.00 department pool."
}
```
