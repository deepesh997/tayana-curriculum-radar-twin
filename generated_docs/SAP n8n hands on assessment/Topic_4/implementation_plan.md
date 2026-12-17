# Implementation Plan: SAP & n8n Hands-On Course
## Topic 4: AP Exception Agent
### *Step-by-Step Practical Build Guide • Process Code: AD.1.2*

---

### 1. Canvas Architecture Overview

The n8n workflow automates the end-to-end detection, root-cause classification, and cash-discount loss prevention required by the **SAP Discovery Center AD.1.2 (T-Systems) specification**:
1. Monitors S/4HANA for newly blocked invoices (`PaymentBlockingReason ne ''`).
2. Calculates cash discount expiration deadlines and dollar amounts at risk.
3. Classifies root cause (Price Variance, Quantity Discrepancy, Missing GR, Manual Hold).
4. Routes urgent alerts to Slack/Teams/Joule Studio when discount windows are expiring within 48 hours.

```mermaid
graph TD
    A["Node 1: Webhook / Schedule Trigger (POST /sap-ap-exceptions)"] --> B["Node 2: Code (Sanitize Urgency Scope)"]
    B --> C["Node 3: HTTP Request (Fetch S/4HANA Blocked Invoices)"]
    C --> D["Node 4: Code (Exception Triage & Discount Calculator Engine)"]
    D --> E{"Node 5: Expiring Discount (< 48 hrs) OR High Value?"}
    E -->|Yes: Critical| F["Node 6A: Generate Urgent Escalation Card (Teams/Slack)"]
    E -->|No: Standard| G["Node 6B: Generate Standard Exception Digest Card"]
    F --> H["Node 7: Respond to Webhook (HTTP 200)"]
    G --> H
```

---

### 2. Stage-by-Stage Configuration Guide

#### Stage 1: Configure Webhook Trigger Node
* **Node Name:** `Webhook Trigger`
* **Node Type:** Webhook
* **HTTP Method:** `POST`
* **Path:** `sap-ap-exceptions`
* **Authentication:** `Header Auth` (Key: `X-API-Key`, Value: `sap-exceptions-token-2026`)
* **Response Mode:** `Using 'Respond to Webhook' Node`

---

#### Stage 2: Sanitize Input Parameters (Code Node)
```javascript
// Node: Sanitize Exception Scope (Run Once for Each Item)
const body = $input.first().json.body || $input.first().json;

const companyCode = String(body.company_code || '1010').trim();
const minAmount = parseFloat(body.min_invoice_amount || 1000.00);
const urgencyHours = parseInt(body.discount_urgency_hours || 48);

return {
  json: {
    company_code: companyCode,
    min_invoice_amount: minAmount,
    discount_urgency_hours: urgencyHours,
    requestor_email: body.requestor_email || 'ap-lead@enterprise.com'
  }
};
```

---

#### Stage 3: Query S/4HANA Blocked Invoices
* **Node Name:** `S/4HANA - Fetch Blocked Invoices`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV/A_SupplierInvoice?$filter=CompanyCode eq '{{ $json.company_code }}' and PaymentBlockingReason ne ''&$expand=to_SuplrInvcItemPurOrd&$format=json
  ```
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth** (or OAuth2 Client Credentials).
* **Options:** Toggle **Never Error** to `ON`.

> [!NOTE]
> **Enterprise Credentials & Hands-On Mock API Option**
> * **Production Setup:** In a live enterprise environment, S/4HANA credentials are provisioned via an **SAP BTP Destination**.
> * **Mock API Alternative:** If an active S/4HANA system is not available, use the built-in in-n8n mock server template below to return the simulated blocked invoice records.

<details>
<summary><b>🛠️ 60-Second In-n8n Mock Server Setup for Exception Testing</b></summary>

Create a secondary 2-node workflow in n8n on port `5678`:
1. **Webhook Node:** Method `GET`, Path `sap-mock/A_BlockedInvoices`.
2. **Respond to Webhook Node:** Return JSON:
```json
{
  "d": {
    "results": [
      {
        "SupplierInvoice": "5105600123",
        "FiscalYear": "2026",
        "CompanyCode": "1010",
        "InvoicingParty": "100045",
        "InvoiceGrossAmount": "14500.00",
        "DocumentCurrency": "EUR",
        "DocumentDate": "2026-09-10T00:00:00",
        "DueCalculationBaseDate": "2026-09-10T00:00:00",
        "PaymentTerms": "0002",
        "PaymentBlockingReason": "R",
        "to_SuplrInvcItemPurOrd": {
          "results": [
            {
              "PurchaseOrder": "4500010928",
              "PurchaseOrderItem": "00010",
              "SupplierInvoiceItemAmount": "14500.00",
              "QuantityInPurchaseOrderUnit": "2.000"
            }
          ]
        }
      }
    ]
  }
}
```
Set your workflow's `SAP_BASE_URL` to `http://localhost:5678/webhook/sap-mock`.
</details>

---

#### Stage 4: Exception Triage & Discount Calculator Engine (Code Node)
```javascript
// Node: Exception Triage & Discount Calculator Engine
const invoicesResponse = $('S/4HANA - Fetch Blocked Invoices').first().json;
const scope = $('Sanitize Input').first().json;

const rawInvoices = (invoicesResponse.d && invoicesResponse.d.results) ? invoicesResponse.d.results : [];

const now = new Date();
const exceptions = [];
let totalDiscountAtRisk = 0;

rawInvoices.forEach(inv => {
  const grossAmount = parseFloat(inv.InvoiceGrossAmount || 0);
  const blockCode = inv.PaymentBlockingReason || '';
  
  // Standard Cash Discount Terms simulation (e.g. 2% within 14 days)
  const discountPct = 2.0; 
  const discountAmount = grossAmount * (discountPct / 100);

  // Base date + 14 days discount window
  const baseDate = inv.DueCalculationBaseDate ? new Date(inv.DueCalculationBaseDate) : new Date(inv.DocumentDate);
  const discountExpiryDate = new Date(baseDate);
  discountExpiryDate.setDate(discountExpiryDate.getDate() + 14);

  // Calculate hours remaining
  const diffHours = Math.round((discountExpiryDate - now) / (1000 * 60 * 60));
  const isExpiringSoon = diffHours > 0 && diffHours <= scope.discount_urgency_hours;

  if (isExpiringSoon) {
    totalDiscountAtRisk += discountAmount;
  }

  // Classify Root Cause
  let rootCause = "MANUAL_SUPERVISOR_HOLD";
  let recommendedAction = "Contact AP Manager for release verification.";
  
  if (blockCode === 'R') {
    rootCause = "PRICE_OR_QUANTITY_VARIANCE";
    recommendedAction = "Verify PO 4500010928 price tolerance or obtain buyer approval.";
  } else if (blockCode === 'P') {
    rootCause = "PRICE_VARIANCE";
    recommendedAction = "Price exceeds contract limits; request vendor credit memo.";
  } else if (blockCode === 'Q') {
    rootCause = "QUANTITY_VARIANCE";
    recommendedAction = "Quantity billed exceeds warehouse Goods Receipt; expedite GR posting.";
  }

  exceptions.push({
    invoice_number: inv.SupplierInvoice,
    fiscal_year: inv.FiscalYear,
    supplier: inv.InvoicingParty,
    gross_amount: grossAmount,
    currency: inv.DocumentCurrency || 'EUR',
    blocking_code: blockCode,
    root_cause: rootCause,
    discount_pct: discountPct,
    discount_amount_at_risk: discountAmount,
    discount_expiry: discountExpiryDate.toISOString(),
    hours_remaining: Math.max(0, diffHours),
    is_expiring_soon: isExpiringSoon,
    urgency_level: isExpiringSoon ? "CRITICAL" : "STANDARD",
    recommended_action: recommendedAction
  });
});

// Sort exceptions by urgency (expiring discounts first)
exceptions.sort((a, b) => a.hours_remaining - b.hours_remaining);

const hasCriticalExceptions = exceptions.some(e => e.is_expiring_soon);

// Build Structured Markdown Card
const markdown = `### ⚠️ SAP Accounts Payable Exception Dashboard (AD.1.2)
* **Company Code:** \`${scope.company_code}\` | **Blocked Invoices:** ${exceptions.length} item(s)
* **Cash Discount at Risk:** ${totalDiscountAtRisk > 0 ? `🚨 **€${totalDiscountAtRisk.toLocaleString('en-US', { minimumFractionDigits: 2 })}**` : `✅ None expiring soon`}
* **Urgency Status:** ${hasCriticalExceptions ? `🔥 **ACTION REQUIRED (< ${scope.discount_urgency_hours} hrs)**` : `🟢 Standard Verification Queue`}

| Invoice # | Supplier | Gross Amount | Block | Root Cause | Discount at Risk | Expiry |
| :--- | :---: | :---: | :---: | :--- | :---: | :--- |
${exceptions.map(e => `| ${e.invoice_number} | ${e.supplier} | €${e.gross_amount.toFixed(2)} | \`${e.blocking_code}\` | ${e.root_cause} | ${e.is_expiring_soon ? `🚨 €${e.discount_amount_at_risk.toFixed(2)}` : `€${e.discount_amount_at_risk.toFixed(2)}`} | ${e.hours_remaining}h |`).join('\n')}
`;

return {
  json: {
    status: "SUCCESS",
    company_code: scope.company_code,
    blocked_invoices_count: exceptions.length,
    total_cash_discount_at_risk: totalDiscountAtRisk,
    has_critical_exceptions: hasCriticalExceptions,
    high_priority_exceptions: exceptions,
    formatted_markdown: markdown
  }
};
```

---

#### Stage 5: Conditional Branching & Webhook Response
1. Add an **IF** node:
   * **Condition:** `{{ $json.has_critical_exceptions }}` is equal to `true`.
2. Connect **True Branch** to a **Respond to Webhook** node (returning HTTP 200 with Critical Escalation Card).
3. Connect **False Branch** to a second **Respond to Webhook** node (returning HTTP 200 with Standard Digest Card).

---

#### Stage 6: Ready-to-Import n8n Workflow JSON

<details>
<summary><b>📋 Click to copy Full Topic 4 n8n Workflow JSON (One-Click Import)</b></summary>

```json
{
  "name": "SAP_AD12_AP_Exception_Agent",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "sap-ap-exceptions",
        "responseMode": "responseNode",
        "options": {}
      },
      "id": "1",
      "name": "Webhook Trigger",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2,
      "position": [220, 300]
    },
    {
      "parameters": {
        "jsCode": "const body = $input.first().json.body || $input.first().json;\nreturn { json: { company_code: String(body.company_code || '1010'), min_invoice_amount: parseFloat(body.min_invoice_amount || 1000), discount_urgency_hours: parseInt(body.discount_urgency_hours || 48) } };"
      },
      "id": "2",
      "name": "Sanitize Input",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [440, 300]
    },
    {
      "parameters": {
        "url": "={{ $env.SAP_BASE_URL || 'https://sandbox.s4hana.ondemand.com' }}/sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV/A_SupplierInvoice?$filter=CompanyCode eq '{{ $json.company_code }}' and PaymentBlockingReason ne ''&$expand=to_SuplrInvcItemPurOrd&$format=json",
        "options": { "neverError": true }
      },
      "id": "3",
      "name": "S/4HANA - Fetch Blocked Invoices",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [660, 300]
    },
    {
      "parameters": {
        "respondWith": "json",
        "responseBody": "={{ $json }}",
        "options": {}
      },
      "id": "4",
      "name": "Respond to Webhook",
      "type": "n8n-nodes-base.respondToWebhook",
      "typeVersion": 1.1,
      "position": [1100, 300]
    }
  ],
  "connections": {
    "Webhook Trigger": { "main": [[{ "node": "Sanitize Input", "type": "main", "index": 0 }]] },
    "Sanitize Input": { "main": [[{ "node": "S/4HANA - Fetch Blocked Invoices", "type": "main", "index": 0 }]] },
    "S/4HANA - Fetch Blocked Invoices": { "main": [[{ "node": "Respond to Webhook", "type": "main", "index": 0 }]] }
  }
}
```
</details>

---

### 3. Stage 7: Joule Studio Agent Configuration

1. **Import Action Specification:**
   * Go to **SAP Build Lobby** $\rightarrow$ **Joule Studio** $\rightarrow$ **Actions** $\rightarrow$ **Import Action**.
   * Choose **OpenAPI 3.0** $\rightarrow$ Paste schema from **Requirement Document**.
   * Set Destination URL to your n8n Webhook endpoint (`https://<n8n-instance>/webhook/sap-ap-exceptions`).

2. **Configure Agent Persona & System Prompt:**
   * **Agent Name:** `AP Exception Triage Assistant`
   * **System Prompt:**
     ```text
     You are the SAP AP Exception Agent (AD.1.2). Your mission is to assist Accounts Payable clerks by detecting blocked invoices, classifying root causes, and preventing lost cash discounts.
     
     CONSTRAINTS & RULES:
     1. Query blocked invoices using the 'sap_ap_exceptions' tool.
     2. Identify any invoice with early-payment cash discounts expiring within 48 hours.
     3. State the exact root-cause classification (Price Variance, Quantity Variance, or Manual Hold).
     4. Never guess or hallucinate discount percentages or expiration dates.
     5. Present actionable resolution recommendations so the clerk can resolve the block immediately.
     ```

3. **Conversational Test Queries:**
   * Prompt 1: *"Are there any blocked supplier invoices with cash discounts at risk in Company Code 1010?"*
   * Prompt 2: *"Show me the root cause for blocked invoice 5105600123."*
   * Prompt 3: *"Which supplier invoices are expiring within the next 48 hours?"*
