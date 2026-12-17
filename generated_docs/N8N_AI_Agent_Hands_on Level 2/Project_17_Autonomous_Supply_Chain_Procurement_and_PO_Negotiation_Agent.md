# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 17: Autonomous Supply Chain Procurement & PO Negotiation Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 16: Clinical Trials](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_16_Clinical_Trial_Patient_Recruitment_and_Protocol_Matching_Agent.md) | **Project 17: Procurement PO Agent** | [Project 18: Portfolio Rebalancing](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_18_FinTech_Autonomous_Portfolio_Rebalancing_and_Tax_Loss_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 17: Autonomous Supply Chain Procurement & PO Negotiation Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-17** |
| **Industry Domain** | Manufacturing Procurement, Strategic Sourcing, Supply Chain ERP & Vendor Management |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), Inventory ERP Webhooks, Master Vendor SLA Vector Store RAG, JS EOQ & Lead-Time Calculator, SAP S/4HANA / Coupa REST API, Procurement ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Global discrete manufacturers manage thousands of direct and indirect bills of materials (BOMs):
1. **Critical Assembly Line Stoppages**: Stock-outs of single electronic components or specialized fasteners halt factory assembly lines, causing over $250,000 per hour in idle labor and lost production capacity.
2. **Maverick Off-Contract Spend**: Procurement buyers routinely bypass negotiated volume discounts under delivery time pressure, paying 15% to 30% spot premiums.
3. **Manual Purchase Order (PO) Processing Latency**: Converting material replenishment requisitions into approved SAP purchase orders takes an average of 4 business days.
4. **Weak Supplier Penalty Enforcement**: When vendors violate delivery Service Level Agreements (SLAs), contractual late-delivery penalties and liquidated damages are almost never reclaimed.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Supply Chain Procurement & Purchase Order Negotiation Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of factory reorder events (`POST /webhook/procurement/reorder-alert`), schema filter verifying required keys (`sku_id`, `plant_id`, `current_stock`, `reorder_point`, `lead_time_days`, `target_vendor_id`), Switch node routing by spend tier ($< \$5,000$ auto-issue vs. $\$5,000 - \$50,000$ vs. $> \$50,000$ director sign-off), and Slack procurement notifications.
* **n8n Level 2 Architecture**: Custom JavaScript Code node computing Economic Order Quantity (EOQ), safety stock variance, historical vendor on-time delivery (OTD) scores, sub-workflow VP procurement escalation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Enterprise ERP APIs (e.g., SAP S/4HANA / Coupa Procurement `POST /api/v1/purchase_orders`) with OAuth2 Bearer authentication, XML/JSON body payloads, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.15$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **Master Vendor Service Level Agreements & Volume Discount Tables**, an **Automated PO Generation Sub-Workflow tool**, and a strict typed JSON Output Parser emitting purchase order authorizations and vendor negotiation drafts.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/procurement/reorder-alert"] --> FilterVal{"Filter Node<br>Validate Reorder Payload"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchSpend{"Switch Node<br>Estimated Spend Routing"}
        SwitchSpend -- "Spend > $50,000" --> SlackEscalate["Slack Procurement Alert<br>#procurement-approvals"]
        SwitchSpend -- "Spend <= $50,000" --> JSEOQ
        SlackEscalate --> JSEOQ
    end

    subgraph PreProc ["Phase 2: EOQ & Safety Stock Engine (n8n Level 2)"]
        JSEOQ["JavaScript Code Node<br>- Calculate Economic Order Quantity (EOQ)<br>- Compute Safety Stock Deficit<br>- Evaluate Historical OTD Vendor Rating"]
    end

    subgraph AgentCore ["Phase 3: Sourcing Negotiation AI Agent (AI Agent Container)"]
        JSEOQ --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.15 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>Vendor Master Contracts & Pricing Schedules<br>(Similarity >= 0.78)"]
        AIAgent <--> POTool["Sub-Workflow Tool<br>Execute PO Approval Sub-Workflow"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Procurement PO JSON Schema"]
    end

    subgraph PostAction ["Phase 4: SAP ERP REST API Sync (API Integration)"]
        JSONParser --> RouteERP{"PO Approval Status"}
        RouteERP -- "Authorized PO" --> SAPAPI["HTTP Request Node<br>SAP S/4HANA / Coupa REST API<br>- Auth: OAuth2 Bearer<br>- HTTP 429 Exponential Backoff"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#procurement-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/procurement/reorder-alert` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `sku_id`, `plant_id`, `current_stock`, `reorder_point`, and `target_vendor_id`. Reject malformed inventory alerts with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by calculated spend tier: Output 0 (`UNDER_5K_AUTO`), Output 1 (`TIER_1_STANDARD`), Output 2 (`TIER_2_EXECUTIVE_APPROVAL`).
* **Task 1.4: Notification**: Post summary card to Slack `#procurement-approvals` for orders $> \$50,000$.

#### Phase 2: Economic Order Quantity & Safety Stock (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Compute classical Economic Order Quantity (EOQ) and evaluate supplier delivery reliability:

```javascript
// n8n Level 2 Code Node: EOQ & Sourcing Optimization Engine
const item = $input.first().json;

const annualDemand = parseFloat(item.annual_demand_units) || 12000;
const orderCost = parseFloat(item.order_setup_cost) || 75; // S
const holdingCostPerUnit = parseFloat(item.unit_holding_cost_annual) || 4.5; // H
const unitPrice = parseFloat(item.standard_unit_price) || 25.0;

// EOQ formula: sqrt((2 * D * S) / H)
const eoq = Math.round(Math.sqrt((2 * annualDemand * orderCost) / holdingCostPerUnit));

// Reorder quantity selection
const currentStock = parseFloat(item.current_stock) || 0;
const reorderPoint = parseFloat(item.reorder_point) || 500;
const deficit = Math.max(0, reorderPoint - currentStock);
const recommendedOrderUnits = Math.max(eoq, deficit);
const estimatedTotalSpend = recommendedOrderUnits * unitPrice;

return [{
  json: {
    sku_id: item.sku_id,
    plant_id: item.plant_id,
    target_vendor_id: item.target_vendor_id,
    unit_price: unitPrice,
    calculated_eoq: eoq,
    recommended_order_units: recommendedOrderUnits,
    estimated_total_spend: estimatedTotalSpend,
    vendor_otd_score: parseFloat(item.historical_on_time_delivery_pct || '96.5'),
    requires_executive_approval: estimatedTotalSpend > 50000
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_VP_Procurement_Approval.json` when `requires_executive_approval` is true.

#### Phase 3: SAP ERP REST API Integration (API Integration)
* **Task 3.1: RESTful PO Creation**: Call SAP S/4HANA / Coupa API (`POST /api/v1/purchase_orders`) with OAuth2 Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff) to handle ERP rate limits.

#### Phase 4: Autonomous Sourcing Negotiation AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.15$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.sku_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **Master Vendor Service Level Agreements, Tiered Volume Discounts & Incoterms** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "sku_id": { "type": "string" },
    "vendor_id": { "type": "string" },
    "authorized_po_number": { "type": "string" },
    "final_order_quantity": { "type": "number" },
    "negotiated_unit_price": { "type": "number" },
    "volume_discount_applied_pct": { "type": "number" },
    "sla_terms_enforced": {
      "type": "array",
      "items": { "type": "string" }
    },
    "vendor_negotiation_email_draft": { "type": "string" },
    "sourcing_executive_summary": { "type": "string" }
  },
  "required": [
    "sku_id",
    "vendor_id",
    "authorized_po_number",
    "final_order_quantity",
    "negotiated_unit_price",
    "volume_discount_applied_pct",
    "vendor_negotiation_email_draft",
    "sourcing_executive_summary"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Automated Low-Stock Reorder with Volume Tier Discount
```bash
curl -X POST "http://localhost:5678/webhook/procurement/reorder-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "sku_id": "SKU-ELEC-9021",
    "plant_id": "PLANT-DETROIT-01",
    "target_vendor_id": "VEND-MICRO-TECH",
    "current_stock": 120,
    "reorder_point": 600,
    "annual_demand_units": 15000,
    "order_setup_cost": 85,
    "unit_holding_cost_annual": 3.8,
    "standard_unit_price": 22.50,
    "historical_on_time_delivery_pct": 98.2
  }'
```
* **Expected Outcome**: Filter passes; JavaScript calculates EOQ = 820 units; AI Agent consults Master Vendor Agreement, secures 5% tier discount ($21.37/unit); creates PO in SAP; returns JSON authorization.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 17: SUPPLY CHAIN PROCUREMENT AGENT - GRADED RUBRIC                                        |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed alerts with HTTP 400            | [5 pts]             |
|    - Switch node routing by spend tier + Slack notification                 | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node calculating EOQ & safety stock variance    | [8 pts]             |
|    - Spend threshold gating & vendor OTD evaluation logic                   | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (VP Escalation)         | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific Procurement Lead system prompt  | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.15)                 | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - Master Vendor Agreements & Discount Tables Vector RAG (threshold>=0.78| [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling PO approval               | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling SAP/Coupa API with OAuth2 Bearer     | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #procurement-dlq              | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: SAP S/4HANA credentials must use n8n Credentials or `$env.SAP_OAUTH_TOKEN`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Maverick PO Issuance)**: Orders exceeding $50,000 must never be transmitted to SAP without recorded VP approval.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

