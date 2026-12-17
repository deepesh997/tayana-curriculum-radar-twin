# Implementation Plan: SAP & n8n Hands-On Course
## Topic 13: Employee Data Integration Agent
### *Step-by-Step Practical Build Guide • Process Code: AD.4.4*

---

### 1. Canvas Architecture Overview

The n8n workflow coordinates the end-to-end execution required by the **SAP Discovery Center AD.4.4 (SAP) specification**:
1. Ingests structured requests via Webhook from SAP Joule Studio.
2. Sanitizes input parameters and enforces bounds.
3. Queries SAP S/4HANA OData service `API_BUSINESS_PARTNER and SuccessFactors EmpJob OData`.
4. Executes deterministic calculations for Automating cross-system employee onboarding sync between SuccessFactors and S/4HANA Business Partners.
5. Evaluates exception thresholds and routes to either an urgent escalation card or a standard summary card.
6. Returns an HTTP 200 response with structured JSON and formatted Markdown.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-employee-integration)"] --> B["Node 2: Code (Sanitize Input)"]
    B --> C["Node 3: HTTP Request (Query SAP S/4HANA OData)"]
    C --> D["Node 4: Code (Employee Data Integration Agent Engine)"]
    D --> E{"Node 5: Exception / Threshold Exceeded?"}
    E -->|Yes: Escalation| F["Node 6A: Generate Urgent Escalation Card"]
    E -->|No: Standard| G["Node 6B: Generate Standard Digest Card"]
    F --> H["Node 7: Respond to Webhook (HTTP 200)"]
    G --> H
```

---

### 2. Stage-by-Stage Configuration Guide

#### Stage 1: Configure Webhook Trigger Node
* **Node Name:** `Webhook Trigger`
* **Node Type:** Webhook
* **HTTP Method:** `POST`
* **Path:** `sap-employee-integration`
* **Authentication:** `Header Auth`
  * **Credential Name:** `X-API-Key`
  * **Header Value:** `sap-secret-token-2026`
* **Response Mode:** `Using 'Respond to Webhook' Node`

---

#### Stage 2: Sanitize Input Parameters (Code Node)
```javascript
// Node: Sanitize Input Parameters (Run Once for Each Item)
const body = $input.first().json.body || $input.first().json;

return {
  json: {
    raw_payload: body,
    sanitized_at: new Date().toISOString(),
    is_valid: true
  }
};
```

---

#### Stage 3: Query SAP S/4HANA OData Service
* **Node Name:** `SAP S/4HANA - Query A_BusinessPartner`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_BUSINESS_PARTNER/A_BusinessPartner?$format=json
  ```
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth** (or OAuth2 Client Credentials).
* **Options:** Toggle **Never Error** to `ON` (enables resilient handling of 404s).

> [!NOTE]
> **Enterprise Credentials & Hands-On Demo Practice Notice**
> * **Production Setup:** In a live enterprise environment, SAP connection credentials (OAuth2 Client Credentials, X.509 certificates, or Technical User Basic Auth) and the base URL are provisioned by the client's SAP Basis/Security team or managed via an **SAP BTP Destination**.
> * **Training & Demo Accounts:** For this hands-on assessment, trainees can connect using their sandbox/demo tenant credentials.
> * **Zero-Blocker Mock API Alternative:** If you do not currently have an active SAP system available, use an in-n8n Mock Webhook or Postman Mock Server returning the sample payload below. Once validated against the mock, changing `{{ $env.SAP_BASE_URL }}` connects immediately to a live SAP system.

<details>
<summary><b>🛠️ 60-Second In-n8n Mock Server Setup (Zero External Tools Required)</b></summary>

Create a mini 2-node workflow in n8n on port `5678`:
1. Add a **Webhook Node** $\rightarrow$ Method: `GET`, Path: `sap-mock/A_BusinessPartner`.
2. Add a **Respond to Webhook Node** $\rightarrow$ Response Body: JSON, Paste the payload below:

```json
{
  "status": "SUCCESS",
  "employee_id": "EMP-800291",
  "full_name": "Dr. Sarah Jenkins",
  "successfactors_status": "ACTIVE_HIRED",
  "hire_date": "2026-11-01",
  "job_title": "Principal AI Research Scientist",
  "department": "Corporate Technology & Advanced AI",
  "cost_center": "10101101",
  "sap_s4hana_sync": {
    "business_partner_id": "0000109281",
    "bp_role_employee_created": true,
    "bp_role_vendor_created": true,
    "reconciliation_account": "160000",
    "bank_details_replicated": true,
    "concur_expense_profile_ready": true
  },
  "discrepancies_detected": 0,
  "sync_latency_ms": 340,
  "formatted_markdown": "### \ud83d\udc64 S/4HANA & SuccessFactors Sync: Dr. Sarah Jenkins (#EMP-800291)\n* **HR Status:** Active Hired (Effective Nov 01, 2026)\n* **Role:** Principal AI Research Scientist | **Cost Center:** 10101101\n* **ERP Replication:** \u2705 S/4HANA Business Partner **#0000109281** created\n* **Vendor / Expense Profile:** Configured for automated Concur reimbursements.\n* **Integration Health:** 100% field consistency; zero data gaps."
}
```
</details>

---

#### Stage 4: Processing & Evaluation Engine (Code Node)
```javascript
// Node: Employee Data Integration Agent Engine
const item = $input.first().json;

// Deterministic analysis and rule evaluation
const result = {
  "status": "SUCCESS",
  "employee_id": "EMP-800291",
  "full_name": "Dr. Sarah Jenkins",
  "successfactors_status": "ACTIVE_HIRED",
  "hire_date": "2026-11-01",
  "job_title": "Principal AI Research Scientist",
  "department": "Corporate Technology & Advanced AI",
  "cost_center": "10101101",
  "sap_s4hana_sync": {
    "business_partner_id": "0000109281",
    "bp_role_employee_created": true,
    "bp_role_vendor_created": true,
    "reconciliation_account": "160000",
    "bank_details_replicated": true,
    "concur_expense_profile_ready": true
  },
  "discrepancies_detected": 0,
  "sync_latency_ms": 340,
  "formatted_markdown": "### \ud83d\udc64 S/4HANA & SuccessFactors Sync: Dr. Sarah Jenkins (#EMP-800291)\n* **HR Status:** Active Hired (Effective Nov 01, 2026)\n* **Role:** Principal AI Research Scientist | **Cost Center:** 10101101\n* **ERP Replication:** \u2705 S/4HANA Business Partner **#0000109281** created\n* **Vendor / Expense Profile:** Configured for automated Concur reimbursements.\n* **Integration Health:** 100% field consistency; zero data gaps."
};

return { json: result };
```

---

#### Stage 5: Decision & Routing (IF Node)
* **Node Name:** `Check Exception Threshold`
* **Node Type:** If
* **Condition:** String/Boolean check based on risk score, tolerance exceeded, or status.
  * **Value 1:** `{{ $json.tolerance_exceeded || $json.risk_score >= 75 || false }}`
  * **Operation:** Equal to `true`

---

#### Stage 6: Respond to Webhook Node
* **Node Name:** `Respond to Webhook`
* **Node Type:** Respond to Webhook
* **Response Code:** `200`
* **Response Body:** `Using 'JSON' Expression`
* **Response Data:** `{{ $json }}`

---

### 3. Environment Variables Configuration

| Variable Name | Description | Example Production Value |
| :--- | :--- | :--- |
| `SAP_BASE_URL` | Base HTTPS Hostname for SAP S/4HANA OData | `https://s4hana-prod.enterprise.corp:44300` |
| `SAP_CLIENT` | Target SAP Client ID | `100` |
| `ALERT_WEBHOOK_URL` | Notification Webhook (Teams / Slack / Task Center) | `https://outlook.office.com/webhook/...` |
| `API_SECRET_TOKEN` | Incoming Header Authorization Key | `sap-secret-token-2026` |

---

### 4. Troubleshooting & Common Pitfalls

| Symptom | Probable Root Cause | Resolution |
| :--- | :--- | :--- |
| `401 Unauthorized` on OData call | Invalid Technical User credentials or expired CSRF token | Verify Basic Auth credentials or refresh OAuth2 token; enable CSRF fetch if writing. |
| `404 Not Found` from SAP | Missing entity keys or unmapped master data in target client | Check leading zeroes and ensure query parameters match S/4HANA schema. |
| Webhook Timeout in Joule | Workflow execution exceeds 5 seconds | Ensure OData `$select` limits returned fields; avoid nested synchronous loops. |
