# Implementation Plan: SAP & n8n Hands-On Course
## Topic 5: Central Purchase Contract Agent
### *Step-by-Step Practical Build Guide • Process Code: AD.2.2*

---

### 1. Canvas Architecture Overview

The n8n workflow automates the end-to-end monitoring, spend tracking, and renewal alerting required by the **SAP Discovery Center AD.2.2 (Infosys / Detail ID 6233) specification**:
1. Ingests contract inquiries via Webhook from Joule Studio.
2. Queries S/4HANA OData service `API_PURCHASECONTRACT_PROCESS_SRV` for contract headers and item lines.
3. Computes cumulative spend consumption against target commitment values.
4. Calculates days remaining until validity end date.
5. Emits proactive renewal alert cards if consumption exceeds $90\%$ or expiry is within $60$ days.

```mermaid
graph TD
    A["Node 1: Webhook Trigger (POST /sap-contract-agent)"] --> B["Node 2: Code (Sanitize Contract & Scope)"]
    B --> C["Node 3: HTTP Request (Fetch S/4HANA Contract OData)"]
    C --> D["Node 4: Code (Contract Utilization & Expiry Engine)"]
    D --> E{"Node 5: Expiry < 60 Days OR Consumption > 90%?"}
    E -->|Yes: Renewal Risk| F["Node 6A: Generate Contract Renewal Alert Card (Teams/Slack)"]
    E -->|No: Healthy Status| G["Node 6B: Generate Standard Contract Digest Card"]
    F --> H["Node 7: Respond to Webhook (HTTP 200)"]
    G --> H
```

---

### 2. Stage-by-Stage Configuration Guide

#### Stage 1: Configure Webhook Trigger Node
* **Node Name:** `Webhook Trigger`
* **Node Type:** Webhook
* **HTTP Method:** `POST`
* **Path:** `sap-contract-agent`
* **Authentication:** `Header Auth` (Key: `X-API-Key`, Value: `sap-contract-token-2026`)
* **Response Mode:** `Using 'Respond to Webhook' Node`

---

#### Stage 2: Sanitize Input Parameters (Code Node)
```javascript
// Node: Sanitize Contract Input (Run Once for Each Item)
const body = $input.first().json.body || $input.first().json;

let contractNo = String(body.purchase_contract || '').trim().replace(/\D/g, '');
const purchOrg = String(body.purchasing_org || '1010').trim();
const expiryDaysThreshold = parseInt(body.expiry_alert_days || 60);

const isValid = contractNo.length >= 8 && contractNo.length <= 10;

return {
  json: {
    purchase_contract: contractNo,
    purchasing_org: purchOrg,
    expiry_alert_days: expiryDaysThreshold,
    requestor_email: body.requestor_email || 'buyer@enterprise.com',
    is_valid: isValid
  }
};
```

---

#### Stage 3: Query S/4HANA Contract Header & Items
* **Node Name:** `S/4HANA - Fetch Contract OData`
* **Node Type:** HTTP Request
* **Method:** `GET`
* **URL:** 
  ```text
  ={{ $env.SAP_BASE_URL }}/sap/opu/odata/sap/API_PURCHASECONTRACT_PROCESS_SRV/A_PurchaseContract('{{ $json.purchase_contract }}')?$expand=to_PurchaseContractItem&$format=json
  ```
* **Authentication:** Predefined Credential $\rightarrow$ **Basic Auth** (or OAuth2 Client Credentials).
* **Options:** Toggle **Never Error** to `ON`.

> [!NOTE]
> **Enterprise Credentials & Hands-On Mock API Option**
> * **Production Setup:** In a live enterprise environment, S/4HANA credentials are provisioned via an **SAP BTP Destination**.
> * **Mock API Alternative:** If an active S/4HANA system is not available, use the built-in in-n8n mock server template below to return the simulated contract records.

<details>
<summary><b>🛠️ 60-Second In-n8n Mock Server Setup for Contract Testing</b></summary>

Create a secondary 2-node workflow in n8n on port `5678`:
1. **Webhook Node:** Method `GET`, Path `sap-mock/A_PurchaseContract`.
2. **Respond to Webhook Node:** Return JSON:
```json
{
  "d": {
    "PurchaseContract": "4600000123",
    "Supplier": "100045",
    "PurchasingOrganization": "1010",
    "CompanyCode": "1010",
    "DocumentCurrency": "EUR",
    "TargetAmount": "500000.00",
    "ValidityStartDate": "2026-01-01T00:00:00",
    "ValidityEndDate": "2026-11-30T00:00:00",
    "to_PurchaseContractItem": {
      "results": [
        {
          "PurchaseContract": "4600000123",
          "PurchaseContractItem": "00010",
          "Material": "P-100",
          "PurchaseContractItemText": "Industrial Pump Unit 500kW",
          "TargetQuantity": "100.000",
          "OrderQuantityUnit": "EA",
          "NetPriceAmount": "4250.00",
          "ReleasedAmount": "425000.00",
          "Plant": "1010"
        }
      ]
    }
  }
}
```
Set your workflow's `SAP_BASE_URL` to `http://localhost:5678/webhook/sap-mock`.
</details>

---

#### Stage 4: Contract Utilization & Expiry Calculation Engine (Code Node)
```javascript
// Node: Contract Utilization & Expiry Engine
const contractResponse = $('S/4HANA - Fetch Contract OData').first().json;
const scope = $('Sanitize Input').first().json;

if (!contractResponse.d) {
  return {
    json: {
      found: false,
      contract_number: scope.purchase_contract,
      message: "Purchase contract not found in S/4HANA system."
    }
  };
}

const contract = contractResponse.d;
const itemsRaw = (contract.to_PurchaseContractItem && contract.to_PurchaseContractItem.results) ? contract.to_PurchaseContractItem.results : [];

const targetAmount = parseFloat(contract.TargetAmount || 0);
let totalReleasedAmount = 0;

const parsedItems = itemsRaw.map(item => {
  const released = parseFloat(item.ReleasedAmount || 0);
  totalReleasedAmount += released;

  return {
    item_no: item.PurchaseContractItem,
    material: item.Material,
    description: item.PurchaseContractItemText,
    target_qty: parseFloat(item.TargetQuantity || 0),
    net_price: parseFloat(item.NetPriceAmount || 0),
    released_amount: released,
    plant: item.Plant
  };
});

const remainingAmount = targetAmount - totalReleasedAmount;
const consumptionPct = targetAmount > 0 ? ((totalReleasedAmount / targetAmount) * 100) : 0;

// Calculate days remaining until validity end
const now = new Date();
const validityEnd = contract.ValidityEndDate ? new Date(contract.ValidityEndDate) : now;
const diffDays = Math.ceil((validityEnd - now) / (1000 * 60 * 60 * 24));

const isExpiringSoon = diffDays > 0 && diffDays <= scope.expiry_alert_days;
const isOverConsumed = consumptionPct >= 90.0;
const hasRenewalRisk = isExpiringSoon || isOverConsumed;

let lifecycleStatus = "ACTIVE_HEALTHY";
if (diffDays <= 0) {
  lifecycleStatus = "EXPIRED";
} else if (hasRenewalRisk) {
  lifecycleStatus = "RENEWAL_REQUIRED";
}

let recommendedAction = "Contract terms are healthy. No action required.";
if (diffDays <= 0) {
  recommendedAction = "Contract has expired! Block further PO creation and initiate renewal.";
} else if (isExpiringSoon && isOverConsumed) {
  recommendedAction = `Contract expires in ${diffDays} days and is ${consumptionPct.toFixed(1)}% consumed. Request target increase and extension immediately.`;
} else if (isExpiringSoon) {
  recommendedAction = `Contract expires in ${diffDays} days. Initiate supplier renewal negotiations.`;
} else if (isOverConsumed) {
  recommendedAction = `Contract is ${consumptionPct.toFixed(1)}% consumed. Amend target value to avoid spot purchase penalties.`;
}

// Build Structured Markdown Card
const markdown = `### 📜 SAP Central Purchase Contract Overview (AD.2.2)
* **Contract:** \`${contract.PurchaseContract}\` | **Supplier:** \`${contract.Supplier}\`
* **Purchasing Org:** \`${contract.PurchasingOrganization}\` | **Company Code:** \`${contract.CompanyCode}\`
* **Target Amount:** €${targetAmount.toLocaleString('en-US', { minimumFractionDigits: 2 })} ${contract.DocumentCurrency}
* **Spend Consumed:** **${consumptionPct.toFixed(1)}%** (€${totalReleasedAmount.toLocaleString('en-US', { minimumFractionDigits: 2 })})
* **Remaining Spend:** €${remainingAmount.toLocaleString('en-US', { minimumFractionDigits: 2 })}
* **Validity Period:** ${contract.ValidityStartDate.split('T')[0]} to **${contract.ValidityEndDate.split('T')[0]}** (${diffDays} days remaining)
* **Lifecycle Status:** ${hasRenewalRisk ? `⚠️ **${lifecycleStatus}**` : `✅ **${lifecycleStatus}**`}
* **Action Recommended:** ${recommendedAction}

| Item | Material | Description | Target Qty | Net Price | Released Spend |
| :--- | :--- | :--- | :---: | :---: | :--- |
${parsedItems.map(i => `| ${i.item_no} | ${i.material} | ${i.description} | ${i.target_qty} | €${i.net_price.toFixed(2)} | €${i.released_amount.toFixed(2)} |`).join('\n')}
`;

return {
  json: {
    status: "SUCCESS",
    contract_number: contract.PurchaseContract,
    supplier: contract.Supplier,
    purchasing_org: contract.PurchasingOrganization,
    company_code: contract.CompanyCode,
    currency: contract.DocumentCurrency,
    target_amount: targetAmount,
    released_amount: totalReleasedAmount,
    remaining_amount: remainingAmount,
    consumption_pct: parseFloat(consumptionPct.toFixed(1)),
    validity_start: contract.ValidityStartDate.split('T')[0],
    validity_end: contract.ValidityEndDate.split('T')[0],
    days_until_expiry: diffDays,
    lifecycle_status: lifecycleStatus,
    has_renewal_risk: hasRenewalRisk,
    recommended_action: recommendedAction,
    items_count: parsedItems.length,
    items: parsedItems,
    formatted_markdown: markdown
  }
};
```

---

#### Stage 5: Conditional Branching & Webhook Response
1. Add an **IF** node:
   * **Condition:** `{{ $json.has_renewal_risk }}` is equal to `true`.
2. Connect **True Branch** to a **Respond to Webhook** node (returning HTTP 200 with Renewal Risk Alert Card).
3. Connect **False Branch** to a second **Respond to Webhook** node (returning HTTP 200 with Healthy Contract Digest Card).

---

#### Stage 6: Ready-to-Import n8n Workflow JSON

<details>
<summary><b>📋 Click to copy Full Topic 5 n8n Workflow JSON (One-Click Import)</b></summary>

```json
{
  "name": "SAP_AD22_Central_Contract_Agent",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "sap-contract-agent",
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
        "jsCode": "const body = $input.first().json.body || $input.first().json;\nlet contractNo = String(body.purchase_contract || '').trim().replace(/\\D/g, '');\nreturn { json: { purchase_contract: contractNo, purchasing_org: String(body.purchasing_org || '1010'), expiry_alert_days: parseInt(body.expiry_alert_days || 60) } };"
      },
      "id": "2",
      "name": "Sanitize Input",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [440, 300]
    },
    {
      "parameters": {
        "url": "={{ $env.SAP_BASE_URL || 'https://sandbox.s4hana.ondemand.com' }}/sap/opu/odata/sap/API_PURCHASECONTRACT_PROCESS_SRV/A_PurchaseContract('{{ $json.purchase_contract }}')?$expand=to_PurchaseContractItem&$format=json",
        "options": { "neverError": true }
      },
      "id": "3",
      "name": "S/4HANA - Fetch Contract OData",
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
    "Sanitize Input": { "main": [[{ "node": "S/4HANA - Fetch Contract OData", "type": "main", "index": 0 }]] },
    "S/4HANA - Fetch Contract OData": { "main": [[{ "node": "Respond to Webhook", "type": "main", "index": 0 }]] }
  }
}
```
</details>

---

### 3. Stage 7: Joule Studio Agent Configuration

1. **Import Action Specification:**
   * Go to **SAP Build Lobby** $\rightarrow$ **Joule Studio** $\rightarrow$ **Actions** $\rightarrow$ **Import Action**.
   * Choose **OpenAPI 3.0** $\rightarrow$ Paste schema from **Requirement Document**.
   * Set Destination URL to your n8n Webhook endpoint (`https://<n8n-instance>/webhook/sap-contract-agent`).

2. **Configure Agent Persona & System Prompt:**
   * **Agent Name:** `Central Contract Intelligence Assistant`
   * **System Prompt:**
     ```text
     You are the SAP Central Purchase Contract Agent (AD.2.2). Your mission is to assist category managers and buyers with contract spend tracking, expiration monitoring, and renewal recommendations.
     
     CONSTRAINTS & RULES:
     1. Extract the Purchase Contract Number and Purchasing Org from user queries.
     2. Invoke the 'sap_contract_agent' tool to retrieve live S/4HANA contract header and item data.
     3. Never invent, estimate, or hallucinate target amounts or validity dates.
     4. If a contract is expiring within 60 days or consumed over 90%, present an urgent renewal recommendation.
     5. Present all currency figures using the exact ISO code provided by SAP.
     ```

3. **Conversational Test Queries:**
   * Prompt 1: *"What is the current spend consumption on central contract 4600000123?"*
   * Prompt 2: *"When does our master agreement 4600000123 with Siemens expire?"*
   * Prompt 3: *"Show me the remaining commitment balance for purchasing contract 4600000123."*
