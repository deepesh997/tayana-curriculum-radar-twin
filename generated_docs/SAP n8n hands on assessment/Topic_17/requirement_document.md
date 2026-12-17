# Requirement Document: SAP & n8n Hands-On Course
## Topic 17: ALM Alert Resolution Agent
### *Official SAP Discovery Center Specification • Process Code: AD.6.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 17 - ALM Alert Resolution Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.6.2 (Business AI Platform)** |
| **Catalog Reference** | [ALM Alert Resolution Agent](https://discovery-center.cloud.sap/ai-agent/AD.6.2) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Analyze and solve the root cause of alerts in SAP Cloud ALM. Ingests integration error events, matches exception traces against diagnostic knowledge graphs, and triggers remediation workflows.

Enterprise organizations using SAP Cloud ALM frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Business AI Platform. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-17-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query CloudALMAlert and IntegrationMessage in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-17-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Automated root-cause diagnostics and remediation workflows for integration message failures) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-17-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-17-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (SAP Cloud ALM Alert API and Integration Monitoring API) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-17-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "alert_id": "ALM-ERR-88910",
  "service_name": "SAP Integration Suite / Cloud Integration (CPI)",
  "integration_flow": "IFlow_S4HANA_to_Salesforce_CustomerSync",
  "error_code": "HTTP_500_MAPPING_EXCEPTION",
  "raw_stack_trace": "com.sap.it.rt.adapter.http.api.exception.HttpAdapterException: XML parse failure on tag <PostalCode>: Length exceeds 10 chars",
  "requestor_email": "alm.admin@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `SAP Cloud ALM Alert API and Integration Monitoring API`
* **Primary Entity:** `CloudALMAlert and IntegrationMessage`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/SAP/CloudALMAlert?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "alert_id": "ALM-ERR-88910",
  "cloud_alm_event": "INTEGRATION_MESSAGE_PROCESSING_FAILED",
  "impacted_flow": "IFlow_S4HANA_to_Salesforce_CustomerSync",
  "runtime_environment": "SAP BTP Cloud Foundry (Frankfurt)",
  "root_cause_analysis": {
    "classification": "PAYLOAD_SCHEMA_VALIDATION_ERROR",
    "culprit_field": "PostalCode",
    "error_detail": "Salesforce ZIP code field allows max 10 chars, S/4HANA sent '12345-67890' (11 chars).",
    "confidence_score": 98.5
  },
  "remediation_strategy": {
    "action_type": "AUTOMATED_PAYLOAD_TRANSFORMATION_RETRY",
    "action_description": "Trimming postal code to standard 10 characters and resubmitting message to SAP CPI queue.",
    "remediation_status": "AUTO_REPROCESSED_SUCCESSFULLY",
    "retry_message_guid": "MSG-GUID-990182-CPI"
  },
  "alm_alert_resolved": true,
  "formatted_markdown": "### \ud83d\udee0\ufe0f SAP Cloud ALM Alert Auto-Remediated (#ALM-ERR-88910)\n* **IFlow:** `IFlow_S4HANA_to_Salesforce_CustomerSync`\n* **Root Cause:** Schema Length Validation Failure (`<PostalCode>`: 11 chars > 10 max)\n* **Diagnostic Confidence:** 98.5%\n* **Remediation Action:** \u2705 Auto-trimmed and re-injected into CPI queue (`MSG-GUID-990182-CPI`)\n* **Status:** Resolved with zero downtime."
}
```
