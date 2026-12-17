# Requirement Document: SAP & n8n Hands-On Course
## Topic 16: Case Management Orchestration Agent
### *Official SAP Discovery Center Specification • Process Code: AD.5.3*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 16 - Case Management Orchestration Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.5.3 (Autonomous CX)** |
| **Catalog Reference** | [Case Management Orchestration Agent](https://discovery-center.cloud.sap/ai-agent/AD.5.3) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Coordinates the specialized agents within the Case Management Assistant. Automatically ingests omnichannel customer support tickets, classifies intent and urgency, looks up customer equipment in S/4HANA, and routes cases to resolve SLAs.

Enterprise organizations using SAP Service Cloud Version 2 frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous CX. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-16-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query ServiceCase and A_Equipment in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-16-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Omnichannel support ticket classification, ERP customer lookup, and SLA escalation) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-16-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-16-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (SAP Service Cloud ServiceCase API and API_EQUIPMENT_SRV) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-16-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "ticket_channel": "PORTAL_FORM",
  "customer_id": "1000109",
  "equipment_serial_number": "SN-TURBO-2024-88",
  "issue_subject": "Critical overheating alarm on Turbine Unit 4",
  "issue_description": "Turbine 4 is reporting temperature spike over 92C; emergency shutoff triggered.",
  "requestor_email": "operations@client-plant.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `SAP Service Cloud ServiceCase API and API_EQUIPMENT_SRV`
* **Primary Entity:** `ServiceCase and A_Equipment`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/SAP/ServiceCase?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "case_id": "CASE-2026-99201",
  "service_cloud_url": "https://my300120.crm.ondemand.com/case/CASE-2026-99201",
  "customer_id": "1000109",
  "customer_name": "ACME Energy Solutions",
  "customer_sla_tier": "PLATINUM_24_7",
  "equipment_verified": true,
  "equipment_details": {
    "serial_number": "SN-TURBO-2024-88",
    "equipment_id": "10004928",
    "model": "Turbine Gen-4 High Pressure",
    "warranty_status": "ACTIVE_UNDER_WARRANTY",
    "last_maintenance_date": "2026-08-10"
  },
  "nlp_classification": {
    "category": "HARDWARE_CRITICAL_FAILURE",
    "urgency": "P1_CRITICAL",
    "sentiment": "URGENT",
    "first_response_sla_mins": 30
  },
  "routing_action": "ASSIGNED_FIELD_ENGINEERING_TIER3",
  "assigned_engineer": "juergen.becker@enterprise.com",
  "emergency_dispatch_triggered": true,
  "formatted_markdown": "### \ud83d\udea8 S/4HANA & Service Cloud Incident: P1 Critical (#CASE-2026-99201)\n* **Customer:** ACME Energy Solutions (Platinum SLA)\n* **Equipment:** Turbine Gen-4 (`SN-TURBO-2024-88` / Under Warranty)\n* **Alarm:** Temperature Spike > 92\u00b0C / Emergency Trip\n* **SLA Window:** 30-Minute Response Commitment\n* **Dispatch:** Tier 3 Field Specialist *J\u00fcrgen Becker* dispatched via SMS/Teams."
}
```
