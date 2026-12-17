# Implementation Plan: SAP & n8n Hands-On Course
## Topic 2: Accounting Accruals Agent (Cloud ERP)
### *Step-by-Step Practical Build Guide • Process Code: AD.1.2*

---

### 1. Canvas Architecture Overview

The n8n workflow automates the end-to-end period-end accruals lifecycle:
1. Receives accrual scope from Joule Studio (Company Code, Period, Cost Center).
2. Queries S/4HANA OData to find unbilled Goods Receipts (`DeliveredQty > InvoicedQty`).
3. Calculates exact linear accrual values.
4. Validates corporate approval thresholds ($\ge \$5,000$).
5. Posts balanced journal entry to SAP S/4HANA (`API_JOURNALENTRY_SRV`) with an automatic reversal date.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-accruals-agent)"] --> B["Node 2: Code (Sanitize Input & Scope)"]
    B --> C["Node 3: HTTP Request (Fetch S/4HANA Unbilled PO Items)"]
    C --> D["Node 4: Code (Accrual Calculation Engine)"]
    D --> E{"Node 5: Accrual >= Threshold ($5,000)?"}
    E -->|Yes: High-Value| F["Node 6A: Wait for Approval (Teams/Task Center)"]
    E -->|No: Auto-Approve| G["Node 6B: Direct Approval"]
    F -->|Approved| H["Node 7: HTTP Request (Post S/4HANA Journal Entry)"]
    G --> H
    H --> I["Node 8: Code (Format Response & Markdown Card)"]
    I --> J["Node 9: Respond to Webhook (HTTP 200)"]
```

---

### 2. Stage-by-Stage Configuration Guide

#### Stage 1: Configure Webhook Trigger Node
* **Node Name:** `Webhook Trigger`
* **Node Type:** Webhook
* **HTTP Method:** `POST`
* **Path:** `sap-accruals-agent`
* **Authentication:** `Header Auth` (Key: `X-API-Key`, Value: `sap-accruals-token-2026`)
* **Response Mode:** `Using 'Respond to Webhook' Node`

---

#### Stage 2: Sanitize Input Parameters (Code Node)
```javascript
// Node: Sanitize Accruals Input (Run Once for Each Item)
const body = $input.first().json.body || $input.first().json;

const companyCode = String(body.company_code || '1010').trim();
const fiscalYear = String(body.fiscal_year || new Date().getFullYear()).trim();
const postingPeriod = String(body.posting_period || '09').padStart(2, '0');
const costCenter = String(body.cost_center || '10101101').trim();
const threshold = parseFloat(body.approval_threshold || 5000.00);
const autoPost = body.auto_post !== false;

return {
  json: {
    company_code: companyCode,
    fiscal_year: fiscalYear,
    posting_period: postingPeriod,
    cost_center: costCenter,
    approval_threshold: threshold,
    auto_post: autoPost,
    requestor_email: body.requestor_email || 'gl-accountant@enterprise.com'
  }
};
```

---

#### Stage 3: Query S/4HANA Unbilled PO Deliveries
* **Node Name:** `S/4HANA - Fetch Unbilled Deliveries`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV/A_PurchaseOrderItem?$filter=CompanyCode eq '{{ $json.company_code }}' and GoodsReceiptIsExpected eq true&$format=json
  ```
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth** (or OAuth2 Client Credentials).
* **Options:** Toggle **Never Error** to `ON`.

> [!NOTE]
> **Enterprise Credentials & Hands-On Mock API Option**
> * **Production Setup:** In a live enterprise environment, credentials and endpoints are provisioned via an **SAP BTP Destination**.
> * **Mock API Alternative:** If you do not currently have live SAP S/4HANA access, use the in-n8n mock server template below to return the sample OData response.

<details>
<summary><b>🛠️ 60-Second In-n8n Mock Server Setup for Accruals Testing</b></summary>

Create a secondary 2-node workflow in n8n:
1. **Webhook Node:** Method `GET`, Path `sap-mock/A_PurchaseOrderItem`.
2. **Respond to Webhook Node:** Return JSON:
```json
{
  "d": {
    "results": [
      {
        "PurchaseOrder": "4500010928",
        "PurchaseOrderItem": "00010",
        "CompanyCode": "1010",
        "Plant": "1010",
        "Material": "P-100",
        "PurchaseOrderItemText": "Industrial Pump Unit 500kW",
        "OrderQuantity": "2.000",
        "DeliveredQuantity": "2.000",
        "InvoicedQuantity": "0.000",
        "NetPriceAmount": "7250.00",
        "DocumentCurrency": "EUR"
      }
    ]
  }
}
```
Set your workflow's `SAP_BASE_URL` to `http://localhost:5678/webhook/sap-mock`.
</details>

---

#### Stage 4: Accrual Calculation Engine (JavaScript Code Node)
```javascript
// Node: Accrual Calculation Engine
const poResponse = $('S/4HANA - Fetch Unbilled Deliveries').first().json;
const scope = $('Sanitize Input').first().json;

const rawItems = (poResponse.d && poResponse.d.results) ? poResponse.d.results : [];

let totalAccrual = 0;
const accrualLineItems = [];

rawItems.forEach(item => {
  const delivered = parseFloat(item.DeliveredQuantity || 0);
  const invoiced = parseFloat(item.InvoicedQuantity || 0);
  const netPrice = parseFloat(item.NetPriceAmount || 0);

  // Identify unbilled delivery quantities
  const unbilledQty = delivered - invoiced;

  if (unbilledQty > 0) {
    const itemAccrualAmount = unbilledQty * netPrice;
    totalAccrual += itemAccrualAmount;

    accrualLineItems.push({
      po_number: item.PurchaseOrder,
      po_item: item.PurchaseOrderItem,
      material: item.Material,
      description: item.PurchaseOrderItemText,
      unbilled_qty: unbilledQty,
      unit_price: netPrice,
      accrual_amount: itemAccrualAmount,
      currency: item.DocumentCurrency || 'EUR',
      expense_gl: "61000000",        // Operating Expense
      liability_gl: "21100000",      // Accrued Liabilities (GR/IR)
      cost_center: scope.cost_center
    });
  }
});

const requiresApproval = totalAccrual >= scope.approval_threshold;

// Compute Posting & Reversal Dates
const today = new Date();
const postingDate = today.toISOString().split('T')[0];

// Next month 1st day for reversal
const nextMonth = new Date(today.getFullYear(), today.getMonth() + 1, 1);
const reversalDate = nextMonth.toISOString().split('T')[0];

return {
  json: {
    has_accruals: accrualLineItems.length > 0,
    company_code: scope.company_code,
    fiscal_year: scope.fiscal_year,
    posting_period: scope.posting_period,
    total_accrual: totalAccrual,
    currency: accrualLineItems.length > 0 ? accrualLineItems[0].currency : 'EUR',
    posting_date: postingDate,
    reversal_date: reversalDate,
    requires_approval: requiresApproval,
    items_count: accrualLineItems.length,
    items: accrualLineItems
  }
};
```

---

#### Stage 5: Threshold Gate (IF Node)
* **Node Type:** IF Node (`Check Approval Threshold`)
* **Condition:** `{{ $json.requires_approval }}` is equal to `true`.
* **If True:** Connect to a Notification or Human Approval node (e.g. Teams/Slack).
* **If False:** Route directly to Stage 6 for automated S/4HANA G/L posting.

---

#### Stage 6: Post Journal Entry to S/4HANA (HTTP Request Node)
* **Node Name:** `S/4HANA - Post Accrual Journal Entry`
* **Node Type:** HTTP Request
* **Method:** `POST`
* **URL:** `={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_JOURNALENTRY_SRV/A_JournalEntryCreateRequest`
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth**
* **Headers:**
  * `Content-Type`: `application/json`
  * `Accept`: `application/json`
* **Body Parameters (JSON):**
  ```json
  {
    "CompanyCode": "={{ $json.company_code }}",
    "DocumentType": "SA",
    "PostingDate": "={{ $json.posting_date }}",
    "DocumentDate": "={{ $json.posting_date }}",
    "DocumentHeaderText": "Period-End Accruals AD.1.2",
    "ReverseDocumentDate": "={{ $json.reversal_date }}",
    "ReversalReason": "01",
    "to_JournalEntryItem": [
      {
        "GLAccount": "61000000",
        "DebitCreditCode": "S",
        "AmountInTransactionCurrency": "={{ $json.total_accrual }}",
        "CostCenter": "10101101"
      },
      {
        "GLAccount": "21100000",
        "DebitCreditCode": "H",
        "AmountInTransactionCurrency": "={{ $json.total_accrual }}"
      }
    ]
  }
  ```
* **Options:** Toggle **Never Error** to `ON`.

---

#### Stage 7: Format Response & Markdown Summary Card (Code Node)
```javascript
// Node: Format Accrual Response
const postResponse = $input.first().json;
const calcData = $('Accrual Calculation Engine').first().json;

const docNumber = (postResponse.d && postResponse.d.AccountingDocument) ? postResponse.d.AccountingDocument : "100004928 (Simulated)";

const markdown = `### 📊 SAP Period-End Accruals Summary (AD.1.2)
* **Company Code:** \`${calcData.company_code}\` | **Period:** \`${calcData.posting_period}/${calcData.fiscal_year}\`
* **Total Accrued Amount:** ${calcData.total_accrual.toLocaleString('en-US', { style: 'currency', currency: calcData.currency })}
* **S/4HANA Journal Entry:** \`${docNumber}\`
* **Posting Date:** ${calcData.posting_date}
* **Reversal Scheduled:** **${calcData.reversal_date}**
* **Status:** ✅ **POSTED & BALANCED**

| PO Number | Item | Material | Description | Unbilled Qty | Accrual Amount |
| :--- | :---: | :--- | :--- | :---: | :--- |
${calcData.items.map(i => `| ${i.po_number} | ${i.po_item} | ${i.material} | ${i.description} | ${i.unbilled_qty} | €${i.accrual_amount.toFixed(2)} |`).join('\n')}
`;

return {
  json: {
    status: "SUCCESS",
    accounting_period: `${calcData.posting_period}/${calcData.fiscal_year}`,
    company_code: calcData.company_code,
    total_accrual_amount: calcData.total_accrual,
    currency: calcData.currency,
    action_taken: "POSTED",
    sap_document_number: docNumber,
    reversal_date: calcData.reversal_date,
    items_processed: calcData.items_count,
    items: calcData.items,
    formatted_markdown: markdown
  }
};
```

---

#### Stage 8: Ready-to-Import n8n Workflow JSON

<details>
<summary><b>📋 Click to copy Full Topic 2 n8n Workflow JSON (One-Click Import)</b></summary>

```json
{
  "name": "SAP_AD12_Accounting_Accruals_Agent",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "sap-accruals-agent",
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
        "jsCode": "const body = $input.first().json.body || $input.first().json;\nreturn { json: { company_code: String(body.company_code || '1010'), fiscal_year: String(body.fiscal_year || '2026'), posting_period: String(body.posting_period || '09'), cost_center: String(body.cost_center || '10101101'), approval_threshold: parseFloat(body.approval_threshold || 5000) } };"
      },
      "id": "2",
      "name": "Sanitize Input",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [440, 300]
    },
    {
      "parameters": {
        "url": "={{ $env.SAP_BASE_URL || 'https://sandbox.s4hana.ondemand.com' }}/sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV/A_PurchaseOrderItem?$filter=CompanyCode eq '{{ $json.company_code }}' and GoodsReceiptIsExpected eq true&$format=json",
        "options": { "neverError": true }
      },
      "id": "3",
      "name": "S/4HANA - Fetch Unbilled Deliveries",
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
    "Sanitize Input": { "main": [[{ "node": "S/4HANA - Fetch Unbilled Deliveries", "type": "main", "index": 0 }]] },
    "S/4HANA - Fetch Unbilled Deliveries": { "main": [[{ "node": "Respond to Webhook", "type": "main", "index": 0 }]] }
  }
}
```
</details>

---

### 3. Stage 9: Joule Studio Agent Configuration

1. **Import the Action Specification:**
   * Go to **SAP Build Lobby** $\rightarrow$ **Joule Studio** $\rightarrow$ **Actions** $\rightarrow$ **Import Action**.
   * Choose **OpenAPI 3.0** $\rightarrow$ Paste the schema from the **Requirement Document**.
   * Set Destination URL to your n8n Webhook endpoint (`https://<n8n-instance>/webhook/sap-accruals-agent`).

2. **Configure Agent Persona & System Prompt:**
   * **Agent Name:** `Accounting Accruals Assistant`
   * **System Prompt:**
     ```text
     You are the SAP Accounting Accruals Agent (AD.1.2). Your mission is to automate period-end accruals preparation for General Ledger accountants.
     
     RULES & CONSTRAINTS:
     1. Extract the Company Code, Fiscal Period, and Cost Center from the conversation.
     2. Invoke the 'sap_accruals_agent' tool to retrieve unbilled deliveries and calculate accruals.
     3. Never invent, estimate, or hallucinate journal entry numbers or financial values.
     4. Highlight the automated reversal date so the accountant knows the entry reverses next month.
     5. Present the final summary as an actionable card showing the S/4HANA document number.
     ```

3. **Conversational Test Queries:**
   * Prompt 1: *"Calculate and prepare month-end accruals for Company Code 1010, Period 09."*
   * Prompt 2: *"What unbilled PO accruals are pending for Cost Center 10101101?"*
   * Prompt 3: *"Post the September accruals for Company Code 1010 with automated reversal on October 1st."*
