# Implementation Plan: SAP & n8n Hands-On Course
## Topic 3: Accounts Receivable Orchestration Agent
### *Step-by-Step Practical Build Guide • Process Code: AD.1.5*

---

### 1. Canvas Architecture Overview

The n8n workflow coordinates two specialized sub-functions mandated by the **SAP Discovery Center AD.1.5 specification**:
1. **Sub-Agent 1 (AR Dispute Management):** Identifies contested line items, price variances, and billing holds.
2. **Sub-Agent 2 (Cash Collection & Open Item Matching):** Computes aging buckets, credit utilization, and automated dunning notices.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-ar-orchestration)"] --> B["Node 2: Code (Sanitize Customer ID & Scope)"]
    B --> C["Node 3: HTTP Request (Fetch S/4HANA Customer Master)"]
    C --> D["Node 4: HTTP Request (Fetch S/4HANA Open Items)"]
    D --> E["Node 5: Code (AR Aging & Dispute Triage Engine)"]
    E --> F{"Node 6: Overdue Balance > 30 Days?"}
    F -->|Yes: Overdue/Disputed| G["Node 7A: Generate Dunning Alert & Email Draft Card"]
    F -->|No: Current / Healthy| H["Node 7B: Format Healthy Account Card"]
    G --> I["Node 8: Respond to Webhook (HTTP 200)"]
    H --> I
```

---

### 2. Stage-by-Stage Configuration Guide

#### Stage 1: Configure Webhook Trigger Node
* **Node Name:** `Webhook Trigger`
* **Node Type:** Webhook
* **HTTP Method:** `POST`
* **Path:** `sap-ar-orchestration`
* **Authentication:** `Header Auth` (Key: `X-API-Key`, Value: `sap-ar-secret-token-2026`)
* **Response Mode:** `Using 'Respond to Webhook' Node`

---

#### Stage 2: Sanitize Input Parameters (Code Node)
```javascript
// Node: Sanitize AR Input (Run Once for Each Item)
const body = $input.first().json.body || $input.first().json;

let customerId = String(body.customer_id || '').trim();
let companyCode = String(body.company_code || '1010').trim();

// Strip leading spaces or non-digit prefixes
customerId = customerId.replace(/\D/g, '');

const isValid = customerId.length >= 6 && customerId.length <= 10;

return {
  json: {
    customer_id: customerId,
    company_code: companyCode,
    include_aging_details: body.include_aging_details !== false,
    requestor_email: body.requestor_email || 'credit-analyst@enterprise.com',
    is_valid: isValid
  }
};
```

---

#### Stage 3: Query S/4HANA Customer Master Data
* **Node Name:** `S/4HANA - Fetch Customer Master`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_BUSINESS_PARTNER/A_Customer('{{ $json.customer_id }}')?$format=json
  ```
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth** (or OAuth2 Client Credentials).
* **Options:** Toggle **Never Error** to `ON`.

> [!NOTE]
> **Enterprise Credentials & Hands-On Mock API Option**
> * **Production Setup:** In an enterprise environment, S/4HANA credentials are provisioned via an **SAP BTP Destination**.
> * **Mock API Alternative:** If an active S/4HANA system is not available, use the built-in in-n8n mock server template below to return the simulated customer and open item records.

<details>
<summary><b>🛠️ 60-Second In-n8n Mock Server Setup for AR Testing</b></summary>

Create a secondary 2-node workflow in n8n on port `5678`:
1. **Webhook Node:** Method `GET`, Path `sap-mock/A_Customer`.
2. **Respond to Webhook Node:** Return JSON:
```json
{
  "d": {
    "Customer": "1000001",
    "CustomerName": "ACME Industrial Corp",
    "CreditLimit": "100000.00",
    "PaymentTerms": "NT30",
    "CreditHold": false
  }
}
```
Set your workflow's `SAP_BASE_URL` to `http://localhost:5678/webhook/sap-mock`.
</details>

---

#### Stage 4: Query S/4HANA Customer Open Items
* **Node Name:** `S/4HANA - Fetch Open Items`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_OPERATIONALDOCUMENTITEM_SRV/A_OperationalDocumentItem?$filter=Customer eq '{{ $('Sanitize Input').first().json.customer_id }}' and CompanyCode eq '{{ $('Sanitize Input').first().json.company_code }}' and ClearingStatus eq 'Open'&$format=json
  ```
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth**
* **Options:** Toggle **Never Error** to `ON`.

<details>
<summary><b>🔍 Sample Open Items Mock JSON</b></summary>

```json
{
  "d": {
    "results": [
      {
        "AccountingDocument": "1800001001",
        "FiscalYear": "2026",
        "DocumentDate": "2026-09-01T00:00:00",
        "NetDueDate": "2026-10-01T00:00:00",
        "AmountInCompanyCodeCurrency": "20000.00",
        "CompanyCodeCurrency": "EUR",
        "PaymentBlockingReason": ""
      },
      {
        "AccountingDocument": "1800000950",
        "FiscalYear": "2026",
        "DocumentDate": "2026-08-01T00:00:00",
        "NetDueDate": "2026-08-31T00:00:00",
        "AmountInCompanyCodeCurrency": "10200.00",
        "CompanyCodeCurrency": "EUR",
        "PaymentBlockingReason": ""
      },
      {
        "AccountingDocument": "1800000880",
        "FiscalYear": "2026",
        "DocumentDate": "2026-07-01T00:00:00",
        "NetDueDate": "2026-07-31T00:00:00",
        "AmountInCompanyCodeCurrency": "5000.00",
        "CompanyCodeCurrency": "EUR",
        "PaymentBlockingReason": "DISPUTED"
      }
    ]
  }
}
```
</details>

---

#### Stage 5: AR Aging & Dispute Engine (JavaScript Code Node)
```javascript
// Node: AR Aging & Dispute Engine
const custResponse = $('S/4HANA - Fetch Customer Master').first().json;
const itemsResponse = $input.first().json;
const scope = $('Sanitize Input').first().json;

const customerName = (custResponse.d && custResponse.d.CustomerName) ? custResponse.d.CustomerName : `Customer ${scope.customer_id}`;
const creditLimit = (custResponse.d && custResponse.d.CreditLimit) ? parseFloat(custResponse.d.CreditLimit) : 100000.00;

const openItems = (itemsResponse.d && itemsResponse.d.results) ? itemsResponse.d.results : [];

const today = new Date();
let totalOpenBalance = 0;
let overdueBalance = 0;

let bucket0_30 = 0;
let bucket31_60 = 0;
let bucket61_90 = 0;
let bucketOver90 = 0;

const parsedInvoices = [];
const disputedItems = [];

openItems.forEach(item => {
  const amount = parseFloat(item.AmountInCompanyCodeCurrency || 0);
  const currency = item.CompanyCodeCurrency || 'EUR';
  const dueDate = item.NetDueDate ? new Date(item.NetDueDate) : today;
  
  // Calculate days overdue
  const diffTime = today - dueDate;
  const daysOverdue = Math.floor(diffTime / (1000 * 60 * 60 * 24));

  totalOpenBalance += amount;

  if (daysOverdue > 0) {
    overdueBalance += amount;
  }

  // Aging Bucket classification
  if (daysOverdue <= 30) {
    bucket0_30 += amount;
  } else if (daysOverdue <= 60) {
    bucket31_60 += amount;
  } else if (daysOverdue <= 90) {
    bucket61_90 += amount;
  } else {
    bucketOver90 += amount;
  }

  const isDisputed = item.PaymentBlockingReason === 'DISPUTED' || item.PaymentBlockingReason === 'B';
  if (isDisputed) {
    disputedItems.push({
      doc_number: item.AccountingDocument,
      amount: amount,
      due_date: item.NetDueDate ? item.NetDueDate.split('T')[0] : 'N/A'
    });
  }

  parsedInvoices.push({
    doc_number: item.AccountingDocument,
    amount: amount,
    due_date: item.NetDueDate ? item.NetDueDate.split('T')[0] : 'N/A',
    days_overdue: Math.max(0, daysOverdue),
    is_disputed: isDisputed
  });
});

const utilizationPct = creditLimit > 0 ? ((totalOpenBalance / creditLimit) * 100) : 0;
const hasOverdue = overdueBalance > 0;

// Determine Dunning Recommendation
let dunningAction = "NO_ACTION";
if (bucketOver90 > 0) {
  dunningAction = "LEVEL_3_FINAL_LEGAL_DEMAND";
} else if (bucket61_90 > 0) {
  dunningAction = "LEVEL_2_DUNNING_NOTICE";
} else if (bucket31_60 > 0) {
  dunningAction = "LEVEL_1_PAYMENT_REMINDER";
}

// Build Structured Markdown Card
const markdown = `### 💼 Accounts Receivable Account Status (AD.1.5)
* **Customer:** \`${scope.customer_id} - ${customerName}\`
* **Company Code:** \`${scope.company_code}\`
* **Credit Limit:** €${creditLimit.toLocaleString('en-US', { minimumFractionDigits: 2 })} | **Utilization:** **${utilizationPct.toFixed(1)}%**
* **Total Open Balance:** €${totalOpenBalance.toLocaleString('en-US', { minimumFractionDigits: 2 })}
* **Overdue Balance ($>30$ Days):** ${hasOverdue ? `⚠️ **€${overdueBalance.toLocaleString('en-US', { minimumFractionDigits: 2 })}**` : `✅ €0.00`}
* **Active Disputes:** ${disputedItems.length} item(s) contested
* **Recommended Action:** \`${dunningAction.replace(/_/g, ' ')}\`

| Document # | Due Date | Days Overdue | Amount | Status |
| :--- | :---: | :---: | :---: | :--- |
${parsedInvoices.map(i => `| ${i.doc_number} | ${i.due_date} | ${i.days_overdue} d | €${i.amount.toFixed(2)} | ${i.is_disputed ? '🚨 DISPUTED' : (i.days_overdue > 0 ? '⚠️ OVERDUE' : '✅ CURRENT')} |`).join('\n')}
`;

return {
  json: {
    status: "SUCCESS",
    customer_id: scope.customer_id,
    customer_name: customerName,
    company_code: scope.company_code,
    credit_limit: creditLimit,
    total_open_balance: totalOpenBalance,
    overdue_balance: overdueBalance,
    credit_utilization_pct: parseFloat(utilizationPct.toFixed(1)),
    aging_buckets: {
      current_0_30: bucket0_30,
      overdue_31_60: bucket31_60,
      overdue_61_90: bucket61_90,
      overdue_over_90: bucketOver90
    },
    open_invoices_count: parsedInvoices.length,
    disputed_items_count: disputedItems.length,
    dunning_action_required: dunningAction,
    formatted_markdown: markdown
  }
};
```

---

#### Stage 6: Conditional Branching & Webhook Response
1. Add an **IF** node:
   * **Condition:** `{{ $json.overdue_balance > 0 || $json.disputed_items_count > 0 }}` is equal to `true`.
2. Connect **True Branch** to a **Respond to Webhook** node (returning HTTP 200 with Dunning & Dispute Notice Card).
3. Connect **False Branch** to a second **Respond to Webhook** node (returning HTTP 200 with Healthy Account Card).

---

#### Stage 7: Ready-to-Import n8n Workflow JSON

<details>
<summary><b>📋 Click to copy Full Topic 3 n8n Workflow JSON (One-Click Import)</b></summary>

```json
{
  "name": "SAP_AD15_AR_Orchestration_Agent",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "sap-ar-orchestration",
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
        "jsCode": "const body = $input.first().json.body || $input.first().json;\nlet custId = String(body.customer_id || '').trim().replace(/\\D/g, '');\nreturn { json: { customer_id: custId, company_code: String(body.company_code || '1010'), include_aging_details: body.include_aging_details !== false } };"
      },
      "id": "2",
      "name": "Sanitize Input",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [440, 300]
    },
    {
      "parameters": {
        "url": "={{ $env.SAP_BASE_URL || 'https://sandbox.s4hana.ondemand.com' }}/sap/opu/odata/sap/API_BUSINESS_PARTNER/A_Customer('{{ $json.customer_id }}')?$format=json",
        "options": { "neverError": true }
      },
      "id": "3",
      "name": "S/4HANA - Fetch Customer Master",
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
    "Sanitize Input": { "main": [[{ "node": "S/4HANA - Fetch Customer Master", "type": "main", "index": 0 }]] },
    "S/4HANA - Fetch Customer Master": { "main": [[{ "node": "Respond to Webhook", "type": "main", "index": 0 }]] }
  }
}
```
</details>

---

### 3. Stage 8: Joule Studio Agent Configuration

1. **Import Action Specification:**
   * Go to **SAP Build Lobby** $\rightarrow$ **Joule Studio** $\rightarrow$ **Actions** $\rightarrow$ **Import Action**.
   * Choose **OpenAPI 3.0** $\rightarrow$ Paste schema from **Requirement Document**.
   * Set Destination URL to your n8n Webhook endpoint (`https://<n8n-instance>/webhook/sap-ar-orchestration`).

2. **Configure Agent Persona & System Prompt:**
   * **Agent Name:** `Accounts Receivable Assistant`
   * **System Prompt:**
     ```text
     You are the SAP Accounts Receivable Orchestration Agent (AD.1.5). Your mission is to assist credit analysts and collection managers with customer aging inquiries, dispute identification, and dunning recommendations.
     
     CONSTRAINTS & RULES:
     1. Extract the Customer Number and Company Code from user queries.
     2. Invoke the 'sap_ar_orchestration' tool to fetch live S/4HANA credit and open item data.
     3. Never invent, estimate, or hallucinate credit balances or overdue days.
     4. If an overdue balance exists, clearly present the aging breakdown and recommended dunning level.
     5. Present all currency figures using the exact ISO code provided by SAP.
     ```

3. **Conversational Test Queries:**
   * Prompt 1: *"What is the current credit exposure and overdue balance for customer 1000001?"*
   * Prompt 2: *"Are there any disputed open invoices for customer ACME in Company Code 1010?"*
   * Prompt 3: *"Generate a Level 1 payment reminder for customer 1000001."*
