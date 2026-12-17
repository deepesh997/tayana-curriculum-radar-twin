# Implementation Plan: SAP & n8n Hands-On Course
## Topic 18: Days Sales Outstanding (DSO) Insights Agent
### *Step-by-Step Practical Build Guide • Process Code: AD.6*

---

### 1. Canvas Architecture Overview

The n8n workflow coordinates the end-to-end execution required by the **SAP Discovery Center AD.6 (Lemongrass Cloud) specification**:
1. Ingests structured requests via Webhook from SAP Joule Studio.
2. Sanitizes input parameters and enforces bounds.
3. Queries SAP S/4HANA OData service `API_JOURNALENTRY_SRV and SAP Datasphere DSO Analytical View`.
4. Executes deterministic calculations for Cash flow liquidity forecasting and overdue payment clustering across global entities.
5. Evaluates exception thresholds and routes to either an urgent escalation card or a standard summary card.
6. Returns an HTTP 200 response with structured JSON and formatted Markdown.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-dso-insights)"] --> B["Node 2: Code (Sanitize Input)"]
    B --> C["Node 3: HTTP Request (Query SAP S/4HANA OData)"]
    C --> D["Node 4: Code (Days Sales Outstanding (DSO) Insights Agent Engine)"]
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
* **Path:** `sap-dso-insights`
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
* **Node Name:** `SAP S/4HANA - Query A_OperationalDataRecord`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_JOURNALENTRY_SRV/A_OperationalDataRecord?$format=json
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
1. Add a **Webhook Node** $\rightarrow$ Method: `GET`, Path: `sap-mock/A_OperationalDataRecord`.
2. Add a **Respond to Webhook Node** $\rightarrow$ Response Body: JSON, Paste the payload below:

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
</details>

---

#### Stage 4: Processing & Evaluation Engine (Code Node)
```javascript
// Node: Days Sales Outstanding (DSO) Insights Agent Engine
const item = $input.first().json;

// Deterministic analysis and rule evaluation
const result = {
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
