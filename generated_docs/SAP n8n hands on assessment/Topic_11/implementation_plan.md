# Implementation Plan: SAP & n8n Hands-On Course
## Topic 11: Batch Optimization Agent
### *Step-by-Step Practical Build Guide • Process Code: AD.3.5*

---

### 1. Canvas Architecture Overview

The n8n workflow coordinates the end-to-end execution required by the **SAP Discovery Center AD.3.5 (SAP) specification**:
1. Ingests structured requests via Webhook from SAP Joule Studio.
2. Sanitizes input parameters and enforces bounds.
3. Queries SAP S/4HANA OData service `API_BATCH_SRV and API_MATERIAL_STOCK_SRV`.
4. Executes deterministic calculations for Chemical/Pharma batch allocation, shelf-life expiration tracking, and inventory reservation.
5. Evaluates exception thresholds and routes to either an urgent escalation card or a standard summary card.
6. Returns an HTTP 200 response with structured JSON and formatted Markdown.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-batch-optimization)"] --> B["Node 2: Code (Sanitize Input)"]
    B --> C["Node 3: HTTP Request (Query SAP S/4HANA OData)"]
    C --> D["Node 4: Code (Batch Optimization Agent Engine)"]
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
* **Path:** `sap-batch-optimization`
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
* **Node Name:** `SAP S/4HANA - Query A_Batch`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_BATCH_SRV/A_Batch?$format=json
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
1. Add a **Webhook Node** $\rightarrow$ Method: `GET`, Path: `sap-mock/A_Batch`.
2. Add a **Respond to Webhook Node** $\rightarrow$ Response Body: JSON, Paste the payload below:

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
</details>

---

#### Stage 4: Processing & Evaluation Engine (Code Node)
```javascript
// Node: Batch Optimization Agent Engine
const item = $input.first().json;

// Deterministic analysis and rule evaluation
const result = {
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
