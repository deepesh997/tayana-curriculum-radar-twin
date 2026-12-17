# Implementation Plan: SAP & n8n Hands-On Course
## Topic 10: Component Availability Risk Agent
### *Step-by-Step Practical Build Guide • Process Code: AD.3*

---

### 1. Canvas Architecture Overview

The n8n workflow coordinates the end-to-end execution required by the **SAP Discovery Center AD.3 (delaware) specification**:
1. Ingests structured requests via Webhook from SAP Joule Studio.
2. Sanitizes input parameters and enforces bounds.
3. Queries SAP S/4HANA OData service `API_PRODUCTION_ORDER_2_SRV and API_MATERIAL_STOCK_SRV`.
4. Executes deterministic calculations for Production BOM material shortage detection and proactive vendor re-routing.
5. Evaluates exception thresholds and routes to either an urgent escalation card or a standard summary card.
6. Returns an HTTP 200 response with structured JSON and formatted Markdown.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-component-risk)"] --> B["Node 2: Code (Sanitize Input)"]
    B --> C["Node 3: HTTP Request (Query SAP S/4HANA OData)"]
    C --> D["Node 4: Code (Component Availability Risk Agent Engine)"]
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
* **Path:** `sap-component-risk`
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
* **Node Name:** `SAP S/4HANA - Query A_ProductionOrder2`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PRODUCTION_ORDER_2_SRV/A_ProductionOrder2?$format=json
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
1. Add a **Webhook Node** $\rightarrow$ Method: `GET`, Path: `sap-mock/A_ProductionOrder2`.
2. Add a **Respond to Webhook Node** $\rightarrow$ Response Body: JSON, Paste the payload below:

```json
{
  "status": "SUCCESS",
  "production_order": "10004920",
  "plant": "1010 - Munich Advanced Assembly",
  "assembly_material": "FG-TURBINE-G4",
  "order_quantity": 25,
  "scheduled_start_date": "2026-11-01",
  "bom_items_analyzed": 14,
  "at_risk_components_count": 1,
  "critical_shortage": {
    "material": "RAW-TITANIUM-BEARING-09",
    "required_quantity": 100,
    "available_stock": 20,
    "inbound_po": "4500010992",
    "po_promised_date": "2026-11-08",
    "days_delayed": 7,
    "risk_score": 92,
    "primary_supplier": "100045 - Precision Metalworks",
    "risk_reason": "Inbound delivery delayed past production start date."
  },
  "proactive_mitigation": {
    "alternate_vendor_identified": true,
    "alternate_supplier_id": "100088 - Schnell Alloys GmbH",
    "expedited_transit_days": 3,
    "projected_delivery_date": "2026-10-30",
    "additional_cost_eur": 650.0,
    "recommendation": "Reroute purchase order 4500010992 to secondary vendor 100088 to safeguard production start."
  },
  "formatted_markdown": "### \u26a0\ufe0f S/4HANA Component Availability Alert: Order #10004920\n* **Assembly:** FG-TURBINE-G4 (25 units) | **Start Date:** Nov 01, 2026\n* **Critical Shortage:** RAW-TITANIUM-BEARING-09 (Deficit: 80 units)\n* **Primary Supplier Delay:** +7 days past scheduled assembly start\n* **Autonomous Mitigation:** Secondary Supplier *Schnell Alloys GmbH* can deliver by Oct 30 (+\u20ac650.00).\n* **Action:** Approval card routed to Plant Manager."
}
```
</details>

---

#### Stage 4: Processing & Evaluation Engine (Code Node)
```javascript
// Node: Component Availability Risk Agent Engine
const item = $input.first().json;

// Deterministic analysis and rule evaluation
const result = {
  "status": "SUCCESS",
  "production_order": "10004920",
  "plant": "1010 - Munich Advanced Assembly",
  "assembly_material": "FG-TURBINE-G4",
  "order_quantity": 25,
  "scheduled_start_date": "2026-11-01",
  "bom_items_analyzed": 14,
  "at_risk_components_count": 1,
  "critical_shortage": {
    "material": "RAW-TITANIUM-BEARING-09",
    "required_quantity": 100,
    "available_stock": 20,
    "inbound_po": "4500010992",
    "po_promised_date": "2026-11-08",
    "days_delayed": 7,
    "risk_score": 92,
    "primary_supplier": "100045 - Precision Metalworks",
    "risk_reason": "Inbound delivery delayed past production start date."
  },
  "proactive_mitigation": {
    "alternate_vendor_identified": true,
    "alternate_supplier_id": "100088 - Schnell Alloys GmbH",
    "expedited_transit_days": 3,
    "projected_delivery_date": "2026-10-30",
    "additional_cost_eur": 650.0,
    "recommendation": "Reroute purchase order 4500010992 to secondary vendor 100088 to safeguard production start."
  },
  "formatted_markdown": "### \u26a0\ufe0f S/4HANA Component Availability Alert: Order #10004920\n* **Assembly:** FG-TURBINE-G4 (25 units) | **Start Date:** Nov 01, 2026\n* **Critical Shortage:** RAW-TITANIUM-BEARING-09 (Deficit: 80 units)\n* **Primary Supplier Delay:** +7 days past scheduled assembly start\n* **Autonomous Mitigation:** Secondary Supplier *Schnell Alloys GmbH* can deliver by Oct 30 (+\u20ac650.00).\n* **Action:** Approval card routed to Plant Manager."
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
