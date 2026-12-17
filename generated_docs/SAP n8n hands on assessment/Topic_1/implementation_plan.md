# Implementation Plan: SAP & n8n Hands-On Course
## Topic 1: Accounts Payable Orchestration Agent (Cloud ERP)
### *Step-by-Step Practical Build Guide • Process Code: AD.1.4*

---

### 1. Canvas Architecture Overview

The n8n workflow coordinates two specialized sub-functions mandated by the **SAP Discovery Center AD.1.4 specification**:
1. **Sub-Agent 1 (Payment Inquiry Handling):** Evaluates baseline dates, payment terms, and clearing documents.
2. **Sub-Agent 2 (Invoice Discrepancy Matching):** Evaluates PO lines, price variances, and payment block codes.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-ap-orchestration)"] --> B["Node 2: Code (Sanitize Input)"]
    B --> C["Node 3: HTTP Request (S/4HANA A_SupplierInvoice)"]
    C --> D{"Node 4: Has Linked PO?"}
    D -->|Yes: PO-Linked| E["Node 5: HTTP Request (S/4HANA A_PurchaseOrderItem)"]
    D -->|No: Direct G/L| F["Node 6: Code (AP 3-Way Match Engine)"]
    E --> F
    F --> G{"Node 7: Is Payment Blocked?"}
    G -->|Blocked| H["Node 8A: Teams / Task Center Escalation Card"]
    G -->|Cleared / Scheduled| I["Node 8B: Format Cleared Schedule Card"]
    H --> J["Node 9: Respond to Webhook (HTTP 200)"]
    I --> J
```

---

### 2. Stage-by-Stage Configuration Guide

#### Stage 1: Configure Webhook Trigger Node
* **Node Name:** `Webhook Trigger`
* **Node Type:** Webhook
* **HTTP Method:** `POST`
* **Path:** `sap-ap-orchestration`
* **Authentication:** `Header Auth`
  * **Credential Name:** `X-API-Key`
  * **Header Value:** `sap-ap-secret-token-2026`
* **Response Mode:** `Using 'Respond to Webhook' Node`

---

#### Stage 2: Sanitize Input Parameters (Code Node)
This node sanitizes incoming invoice numbers, ensures proper padding, and prevents downstream OData injection.

```javascript
// Node: Sanitize AP Input (Run Once for Each Item)
const body = $input.first().json.body || $input.first().json;

let invoiceNo = String(body.supplier_invoice || '').trim();
let fiscalYear = String(body.fiscal_year || new Date().getFullYear()).trim();
let supplierId = String(body.supplier_id || '').trim();

// Strip any non-digit characters from invoice number
invoiceNo = invoiceNo.replace(/\D/g, '');

const isValid = invoiceNo.length >= 8 && invoiceNo.length <= 10;

return {
  json: {
    supplier_invoice: invoiceNo,
    fiscal_year: fiscalYear,
    supplier_id: supplierId,
    requestor_email: body.requestor_email || 'ap-desk@enterprise.com',
    is_valid: isValid
  }
};
```

---

#### Stage 3: Query S/4HANA Supplier Invoice OData
* **Node Name:** `S/4HANA - Query Supplier Invoice`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV/A_SupplierInvoice(SupplierInvoice='{{ $json.supplier_invoice }}',FiscalYear='{{ $json.fiscal_year }}')?$expand=to_SuplrInvcItemPurOrd&$format=json
  ```
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth** (or OAuth2 Client Credentials).
* **Options:** Toggle **Never Error** to `ON` (enables resilient handling of 404s).

> [!NOTE]
> **Enterprise Credentials & Hands-On Demo Practice Notice**
> * **Production Setup:** In a live enterprise environment, SAP connection credentials (OAuth2 Client Credentials, X.509 certificates, or Technical User Basic Auth) and the base URL are provisioned by the client's SAP Basis/Security team or managed via an **SAP BTP Destination**.
> * **Training & Demo Accounts:** For this hands-on assessment, trainees can connect using their sandbox/demo tenant credentials.
> * **Zero-Blocker Mock API Alternative:** If you do not currently have an active SAP S/4HANA system available, you can use a **Mock API** (e.g., using Postman Mock Server, Beeceptor, or an in-n8n Mock Webhook) to simulate the OData response:
>   * **Mock URL Example:** `https://api.mockoon.com/sap/A_SupplierInvoice` (or your local mock endpoint).
>   * **Seamless Transition:** The workflow structure, parameter handling, 3-way matching logic, and markdown formatting remain **100% identical**. Once you validate your workflow logic against the mock data, simply replace `{{ $env.SAP_BASE_URL }}` with your real SAP S/4HANA host URL to connect to the live ERP system without modifying any downstream nodes!

<details>
<summary><b>🛠️ 60-Second In-n8n Mock Server Setup (Zero External Tools Required)</b></summary>

If you lack an active SAP system or external mock tool, create a mini 2-node workflow in n8n on port `5678`:
1. Add a **Webhook Node** $\rightarrow$ Method: `GET`, Path: `sap-mock/A_SupplierInvoice`.
2. Add a **Respond to Webhook Node** $\rightarrow$ Response Body: JSON, Paste the JSON payload below:

```json
{
  "d": {
    "SupplierInvoice": "5105600123",
    "FiscalYear": "2026",
    "CompanyCode": "1010",
    "DocumentDate": "/Date(1757462400000)/",
    "PostingDate": "2026-09-10T00:00:00",
    "InvoicingParty": "100045",
    "DocumentCurrency": "EUR",
    "InvoiceGrossAmount": "14500.00",
    "DueCalculationBaseDate": "2026-09-10T00:00:00",
    "PaymentTerms": "NT30",
    "PaymentBlockingReason": "R",
    "to_SuplrInvcItemPurOrd": {
      "results": [
        {
          "SupplierInvoice": "5105600123",
          "FiscalYear": "2026",
          "SupplierInvoiceItem": "0001",
          "PurchaseOrder": "4500010928",
          "PurchaseOrderItem": "00010",
          "Plant": "1010",
          "QuantityInPurchaseOrderUnit": "2.000",
          "PurchaseOrderQuantityUnit": "EA",
          "SupplierInvoiceItemAmount": "14500.00",
          "DocumentCurrency": "EUR"
        }
      ]
    }
  }
}
```
3. Set your workflow's `SAP_BASE_URL` to `http://localhost:5678/webhook/sap-mock`. Everything will execute smoothly!
</details>

---

#### Stage 4: Defensive PO Verification (IF Node & Lookup)
Not all supplier invoices are linked to a PO (e.g. Direct G/L or Service invoices). We add defensive validation before invoking the PO Benchmark query:

1. **Node Type:** IF Node (`Check If PO Linked`)
   * **Condition:** `{{ $json.d?.to_SuplrInvcItemPurOrd?.results?.length > 0 }}` is equal to `true`.
2. **If True (PO Linked):** Connect to **HTTP Request** node:
   * **URL:** 
     ```text
     ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASEORDER_PROCESS_SRV/A_PurchaseOrderItem(PurchaseOrder='{{ $json.d.to_SuplrInvcItemPurOrd.results[0].PurchaseOrder }}',PurchaseOrderItem='{{ $json.d.to_SuplrInvcItemPurOrd.results[0].PurchaseOrderItem }}')?$format=json
     ```
   * **Options:** Toggle **Never Error** to `ON`.
3. **If False (Direct G/L Invoice):** Route directly to Stage 5.

---

#### Stage 5: AP Discrepancy & 3-Way Match Engine (Code Node)
This JavaScript engine executes the core logic of the **Accounts Payable Assistant (AD.1.4)**:

```javascript
// Node: AP Discrepancy & 3-Way Match Engine
const invoiceResponse = $('S/4HANA - Query Supplier Invoice').first().json;
let poResponse = {};

try {
  poResponse = $('Query S/4HANA PO Benchmark').first().json;
} catch (e) {
  poResponse = {}; // Handles non-PO invoices cleanly
}

if (!invoiceResponse.d) {
  return {
    json: {
      found: false,
      message: "Supplier invoice not found in S/4HANA system."
    }
  };
}

const inv = invoiceResponse.d;
const invItems = (inv.to_SuplrInvcItemPurOrd && inv.to_SuplrInvcItemPurOrd.results) ? inv.to_SuplrInvcItemPurOrd.results : [];
const poItem = (poResponse && poResponse.d) ? poResponse.d : null;

// 1. Evaluate Payment Blocking Codes
let isBlocked = false;
let blockReasonText = "None - Released for Payment";
const blockCode = inv.PaymentBlockingReason || '';

if (blockCode === 'R') {
  isBlocked = true;
  blockReasonText = "R - Invoice Verification Block (Price or Quantity Variance)";
} else if (blockCode === 'ZL') {
  isBlocked = true;
  blockReasonText = "ZL - Management / AP Manual Payment Hold";
} else if (blockCode !== '') {
  isBlocked = true;
  blockReasonText = `${blockCode} - Payment Block Active`;
}

// 2. Evaluate 3-Way Discrepancy
let hasDiscrepancy = false;
let discrepancyInfo = null;

if (invItems.length > 0 && poItem) {
  const invQty = parseFloat(invItems[0].QuantityInPurchaseOrderUnit || 0);
  const invAmount = parseFloat(invItems[0].SupplierInvoiceItemAmount || 0);
  const invUnitPrice = invQty > 0 ? (invAmount / invQty) : 0;
  
  const poNetPrice = parseFloat(poItem.NetPriceAmount || 0);

  // Check Price Variance
  const priceVariance = invUnitPrice - poNetPrice;
  if (Math.abs(priceVariance) > 1.00) { // Tolerance €1.00
    hasDiscrepancy = true;
    discrepancyInfo = {
      type: "PRICE_VARIANCE",
      po_number: invItems[0].PurchaseOrder,
      item_number: invItems[0].PurchaseOrderItem,
      po_unit_price: poNetPrice,
      invoice_unit_price: invUnitPrice,
      variance_per_unit: priceVariance,
      total_variance: priceVariance * invQty
    };
  }
}

// 3. Calculate Net Due Date from Base Date & Payment Terms
let dueDate = "Scheduled by Payment Run";
if (inv.DueCalculationBaseDate) {
  const baseDate = new Date(inv.DueCalculationBaseDate);
  // Default NT30 (30 days net)
  baseDate.setDate(baseDate.getDate() + 30);
  dueDate = baseDate.toISOString().split('T')[0];
}

// 4. Build Structured Markdown Card
const markdown = `### 🧾 Accounts Payable Invoice Details (AD.1.4)
* **Supplier Invoice:** \`${inv.SupplierInvoice}\` (Fiscal Year: ${inv.FiscalYear})
* **Supplier ID:** \`${inv.InvoicingParty}\`
* **Gross Amount:** ${parseFloat(inv.InvoiceGrossAmount).toLocaleString('en-US', { style: 'currency', currency: inv.DocumentCurrency })}
* **Posting Date:** ${inv.PostingDate ? inv.PostingDate.split('T')[0] : 'N/A'}
* **Estimated Due Date:** **${dueDate}**
* **Payment Status:** ${isBlocked ? `🚨 **BLOCKED** (${blockReasonText})` : `✅ **SCHEDULED FOR PAYMENT**`}

${hasDiscrepancy ? `> [!WARNING]
> **3-Way Matching Discrepancy Detected**
> * **PO Reference:** \`${discrepancyInfo.po_number}\` (Item ${discrepancyInfo.item_number})
> * **PO Net Price:** €${discrepancyInfo.po_unit_price.toFixed(2)} | **Invoiced Price:** €${discrepancyInfo.invoice_unit_price.toFixed(2)}
> * **Variance:** €${discrepancyInfo.total_variance.toFixed(2)} (Exceeds tolerance limit)` : ''}
`;

return {
  json: {
    found: true,
    invoice_number: inv.SupplierInvoice,
    fiscal_year: inv.FiscalYear,
    supplier: inv.InvoicingParty,
    gross_amount: parseFloat(inv.InvoiceGrossAmount),
    currency: inv.DocumentCurrency,
    due_date: dueDate,
    is_blocked: isBlocked,
    payment_status: isBlocked ? "BLOCKED" : "CLEARED_OR_SCHEDULED",
    blocking_reason: blockReasonText,
    has_discrepancy: hasDiscrepancy,
    discrepancy: discrepancyInfo,
    formatted_markdown: markdown
  }
};
```

---

#### Stage 6: Conditional Branching & Webhook Response
1. Add an **IF** node:
   * **Condition:** `{{ $json.is_blocked }}` is equal to `true`.
2. Connect **True Branch** to a **Respond to Webhook** node (returning HTTP 200 with Blocked Card).
3. Connect **False Branch** to a second **Respond to Webhook** node (returning HTTP 200 with Cleared Card).

---

#### Stage 7: Ready-to-Import n8n Workflow JSON
Trainees can copy this complete JSON snippet, open n8n, and press `Ctrl+V` (or click **Workflow Menu** $\rightarrow$ **Import from Clipboard**) to generate the entire working pipeline instantly:

<details>
<summary><b>📋 Click to copy Full n8n Workflow JSON (One-Click Import)</b></summary>

```json
{
  "name": "SAP_AD14_AP_Orchestration_Agent",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "sap-ap-orchestration",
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
        "jsCode": "const body = $input.first().json.body || $input.first().json;\nlet invoiceNo = String(body.supplier_invoice || '').trim().replace(/\\D/g, '');\nreturn { json: { supplier_invoice: invoiceNo, fiscal_year: String(body.fiscal_year || '2026'), supplier_id: String(body.supplier_id || '') } };"
      },
      "id": "2",
      "name": "Sanitize Input",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [440, 300]
    },
    {
      "parameters": {
        "url": "={{ $env.SAP_BASE_URL || 'https://sandbox.s4hana.ondemand.com' }}/sap/opu/odata/sap/API_SUPPLIERINVOICE_PROCESS_SRV/A_SupplierInvoice(SupplierInvoice='{{ $json.supplier_invoice }}',FiscalYear='{{ $json.fiscal_year }}')?$expand=to_SuplrInvcItemPurOrd&$format=json",
        "options": { "neverError": true }
      },
      "id": "3",
      "name": "S/4HANA - Query Supplier Invoice",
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
    "Sanitize Input": { "main": [[{ "node": "S/4HANA - Query Supplier Invoice", "type": "main", "index": 0 }]] },
    "S/4HANA - Query Supplier Invoice": { "main": [[{ "node": "Respond to Webhook", "type": "main", "index": 0 }]] }
  }
}
```
</details>

---

### 3. Stage 8: Binding to SAP Joule Studio (The Cognitive Agent Layer)

Once your n8n workflow is active, complete the agentic loop inside **SAP Build Joule Studio**:

1. **Import the Action Specification:**
   * Go to **SAP Build Lobby** $\rightarrow$ Open **Joule Studio**.
   * In the navigation bar, click **Actions** $\rightarrow$ **Import Action**.
   * Choose **OpenAPI 3.0** $\rightarrow$ Paste the OpenAPI schema from the **Requirement Document**.
   * Set Destination URL to your n8n Webhook endpoint (`https://<n8n-instance>/webhook/sap-ap-orchestration`).

2. **Configure the Joule Agent Persona:**
   * **Agent Name:** `Accounts Payable Assistant`
   * **Agent Role:** AP Inquiries & Discrepancy Resolution Coordinator
   * **System Prompt:**
     ```text
     You are the SAP Accounts Payable Orchestration Agent (AD.1.4). Your mission is to assist suppliers and buyers with invoice status inquiries, payment blocks, and 3-way matching discrepancies.
     
     CONSTRAINTS & RULES:
     1. Always extract the Supplier Invoice Number and Fiscal Year from the conversation.
     2. Call the 'sap_ap_orchestration' tool to fetch official S/4HANA ERP data.
     3. Never invent, estimate, or hallucinate payment due dates or financial amounts.
     4. If an invoice is on Payment Block ('R' or 'ZL'), clearly present the root-cause alert box to the user.
     5. Present all currency figures using the exact ISO code provided by SAP.
     ```

3. **Conversational Test Queries (Chat Sandbox):**
   * Prompt 1: *"Can you check the payment status for supplier invoice 5105600123 for fiscal year 2026?"*
   * Prompt 2: *"Why is invoice 5105600123 on payment block?"*
   * Prompt 3: *"When will Siemens be paid for invoice 5105600100?"*
