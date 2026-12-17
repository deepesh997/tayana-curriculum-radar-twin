# SAP & n8n Hands-On Assessment: Agentic Enterprise Automation
## Topic 5: Central Purchase Contract Agent
### *Concept Guide • Official SAP Discovery Center Specification (Process Code: AD.2.2)*

---

### 🏛️ Official SAP Reference & Discovery Center Attribution

> [!NOTE]
> **Official SAP Discovery Center Specification**
> * **Catalog Reference:** [SAP Discovery Center AI Agents & Assistants](https://discovery-center.cloud.sap/ai-assistants/)
> * **Official Agent Name:** **Central Purchase Contract Agent**
> * **Domain:** **Autonomous Spend**
> * **Process Code:** **AD.2.2**
> * **Type / Publisher:** Partner agent / **Infosys & SAP**
> * **Detail ID:** **6233** (`https://discovery-center.cloud.sap/ai-agent/6233/`)
> * **Works with / SAP Products:** Sourcing and Contracts, Spend Management, SAP S/4HANA
> * **Official Catalog Purpose:** "AI-powered Joule Agent to automate, manage, and optimize Central Purchase Contract lifecycle to the connected SAP systems." Tracks contract target values, monitors release order consumption, alerts on contract expiry risks, and automates call-off purchase order creation against negotiated master agreements.

---

### 1. Executive Summary & Architecture Context

Global procurement organizations negotiate **Central Purchase Contracts** (value contracts or quantity contracts in SAP S/4HANA) to aggregate purchasing power across multiple company codes, plants, and subsidiaries. However, enterprises routinely suffer from:
1. **Contract Under-Utilization (Volume Penalties):** Failure to reach negotiated target spend before the contract validity date expires, forfeiting volume rebates.
2. **Contract Over-Consumption (Pricing Drift):** Exhausting the contract target amount early, causing subsequent purchases to revert to higher spot market rates.
3. **Contract Expiration Blindspots:** Long-term contracts expiring unnoticed, causing operational disruptions and uncoordinated emergency renewals.

The **Central Purchase Contract Agent (AD.2.2)** solves this by coupling an AI conversational persona with a deterministic n8n execution pipeline:
* **The Brain (Joule Studio / AI Agent):** Responds to buyer inquiries (*"What is the remaining balance on our IT hardware contract with Dell?"* or *"Show contracts expiring within 60 days"*), interprets procurement intent, and verifies authorization.
* **The Hands (n8n Execution Engine):** Queries S/4HANA OData service `API_PURCHASECONTRACT_PROCESS_SRV`, computes consumption percentages ($\text{Released Value} / \text{Target Value}$), checks validity end dates, and triggers renewal workflows or automated call-off order creation.

```mermaid
graph TD
    Buyer["Category Manager / Strategic Buyer"] -->|Prompt: Contract Utilization & Expiry Status| Joule["Joule Studio / Contract Agent (Brain)"]
    Joule -->|Contract #, Purchasing Org, Expiry Days| Schema["OpenAPI 3.0 Webhook Contract"]
    Schema -->|POST /webhook/sap-contract-agent| n8n["n8n Workflow Execution Pipeline (Hands)"]

    subgraph n8n Pipeline ["n8n Contract Lifecycle Engine"]
        n8n --> Validate["Sanitize Contract Number & Purchasing Org"]
        Validate --> ODataContract["S/4HANA OData: Query A_PurchaseContract"]
        ODataContract --> ODataItems["S/4HANA OData: Fetch Contract Items & Release Data"]
        ODataItems --> CodeNode["Code Node: Compute Spend Utilization % & Expiry Days"]
        CodeNode --> StatusGate{"Utilization > 90% OR Expiry < 60 Days?"}
        StatusGate -->|Yes: Renewal Risk| RenewalAlert["Trigger Teams/Slack Category Manager Alert"]
        StatusGate -->|No: Healthy Status| FormatCard["Format Contract Status Card"]
        RenewalAlert --> FormatCard
    end

    FormatCard -->|Return JSON Payload + Formatted Card| Joule
    Joule -->|Natural Language Summary + Actionable Contract Card| Buyer
```

---

### 2. Learning Objectives

By completing this hands-on assessment, trainees will be able to:
1. **Understand** the business lifecycle of SAP Central Purchase Contracts (Value Contracts `WK` vs. Quantity Contracts `MK`, Target Commitments, and Release Orders).
2. **Design** an n8n webhook workflow exposing an OpenAPI 3.0 contract for central contract lifecycle monitoring.
3. **Query** SAP S/4HANA OData service `API_PURCHASECONTRACT_PROCESS_SRV` (`A_PurchaseContract` and `A_PurchaseContractItem`).
4. **Implement** deterministic spend calculation algorithms (computing released value vs. target value, days remaining until validity end) in JavaScript.
5. **Construct** automated contract renewal warnings and call-off release order proposal cards for Joule Studio.

---

### 3. SAP Data Model for Purchase Contracts

| Technical Object | OData Entity / Field | Description & Purpose |
| :--- | :--- | :--- |
| **Contract Header** | `API_PURCHASECONTRACT_PROCESS_SRV`<br>`A_PurchaseContract` | Contract Number (`4600000123`), Document Type (`WK`), Supplier, Purchasing Org, Target Amount, Currency, Validity Start & End Dates. |
| **Contract Item** | `API_PURCHASECONTRACT_PROCESS_SRV`<br>`A_PurchaseContractItem` | Material, Target Quantity, Net Price, Released Quantity, Released Amount, Plant. |
| **Call-Off Release Order** | `A_PurContractItemReleaseOrder` | Audit trail of purchase orders created against this contract. |

---

### 4. n8n Node Topology for Central Contract Agent

```text
[Node 1: Webhook Trigger] (POST /webhook/sap-contract-agent)
           │
           ▼
[Node 2: Sanitize Input] (Contract Number, Purchasing Org, Expiry Days Threshold)
           │
           ▼
[Node 3: Fetch Contract Header & Items] (HTTP Request to S/4HANA OData)
           │
           ▼
[Node 4: Code Node: Contract Utilization & Expiry Engine]
           │
           ▼
[Node 5: IF Node: Renewal Risk (< 60 Days OR > 90% Consumed)?]
     ├── True: Renewal Alert  ──> [Node 6A: Generate Contract Renewal Alert Card] ──┐
     └── False: Healthy State ──> [Node 6B: Generate Standard Contract Digest Card] ──┤
                                                                                      │
                                                                                      ▼
                                                                     [Node 7: Respond to Webhook]
```

---

### 5. Enterprise Governance & Zero-Hallucination Guardrails

1. **Exact Currency & Target Reconciliation:** All financial calculations strictly respect the contract currency and target commitment fields in SAP table `EKKO`.
2. **Deterministic Expiry Calculations:** Days remaining are calculated using UTC calendar arithmetic against the `ValidityEndDate` timestamp.
3. **Contract Call-Off Authority:** Creating release purchase orders against a contract enforces user role verification to prevent unauthorized purchasing.
