# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 05: E-Commerce Competitor Price Intelligence & Dynamic Re-Pricing Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 04: Customer Churn](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_04_Customer_Churn_Prevention_and_Autonomous_Retention_Agent.md) | **Project 05: Competitor Price Intelligence** | [Project 06: ESG Compliance](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_06_Corporate_ESG_and_Sustainability_Compliance_Audit_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 05: E-Commerce Competitor Price Intelligence & Dynamic Re-Pricing Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-05** |
| **Industry Domain** | Retail E-Commerce, Pricing Optimization, Shopify REST APIs & Margin Governance |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Shopify Admin REST API, E-Commerce Margin Vector RAG, Split-in-Batches Loops, Slack Pricing Alerts |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
E-commerce merchants operating in fiercely competitive multi-channel marketplaces face constant margin pressure:
1. **Predatory Undercutting**: Competing retailers deploy algorithmic bots that shave $0.50 off top-selling SKUs within minutes of market changes, draining sales volume.
2. **Margin Cannibalization**: Naive repricing scripts that automatically match the lowest market price trigger "race-to-the-bottom" price wars, selling goods below cost of goods sold (COGS).
3. **High-Volume Catalog Scale**: Catalog managers cannot manually evaluate thousands of SKUs daily across multiple competitor websites.
4. **Storefront API Synchronization**: Adjusting prices in store catalogs (Shopify, BigCommerce, Magento) requires handling API rate limits (`HTTP 429`) and transactional locking.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **E-Commerce Competitor Price Intelligence & Dynamic Re-Pricing Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Scheduled Cron / Webhook ingestion (`POST /webhook/sku-repricing-trigger`), schema validation filter, repricing action switch routing (Price Adjusted vs Price Retained), and executive summary dispatch.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for Minimum Advertised Price (MAP) & COGS margin floor enforcement, chunked batch processing (`Split In Batches` loop node), sub-workflow competitor price scraping (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with the Shopify Admin REST API (`PUT /admin/api/2026-01/variants/:id.json`), Bearer token authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding Brand Margin Rules & MAP agreements, a **Competitor Intelligence sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Schedule / Webhook Trigger<br>POST /webhook/sku-repricing-trigger"] --> FilterVal{"Filter Node<br>Validate SKU Attributes"}
        FilterVal -- "Invalid SKU Payload" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Catalog Batch" --> LoopBatch
    end

    subgraph Batching ["Phase 2: Chunked Batch Processing (n8n Level 2)"]
        LoopBatch["Split In Batches Node<br>Batch Size: 5 SKUs per iteration"] --> JSMargin
        JSMargin["JavaScript Code Node<br>- Compute Hard Margin Floor (COGS + 15%)<br>- Validate MAP Constraints<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 850"]
        Mem["Window Buffer Memory<br>Session Key: $json.sku<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Pricing Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolMAP["Tool 1: MAP Policy & Margin Vector RAG<br>Brand Agreements & Elasticity Tiers"]
        ToolScrape["Tool 2: Competitor Price Scraper Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/scraper/competitor-price"]
    end

    subgraph Shopify_Sync ["Phase 5: Shopify Admin REST API Sync (API Integration)"]
        ShopifyPut["HTTP Request Node (REST API)<br>PUT /admin/api/2026-01/variants/:id.json<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Decision Routing & Notifications (n8n Level 1)"]
        SwitchAction{"Switch Node<br>Price Changed vs Retained"}
        SlackAudit["Slack Pricing Alert to #pricing-intel<br>Price Updated: SKU, Old vs New, Margin"]
        LoopBatch -.->|Next Item| LoopBatch
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger Catalog Lead Notification"]
    end

    JSMargin --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolMAP
    AIAgent <-->|Autonomous Tool Call| ToolScrape
    AIAgent --> SwitchAction
    SwitchAction -- "PRICE_ADJUSTED" --> ShopifyPut
    ShopifyPut --> SlackAudit
    SwitchAction -- "PRICE_RETAINED" --> LoopBatch
    SlackAudit --> LoopBatch
    AIAgent -.->|On Failure| ErrTrigger
    ShopifyPut -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: SKU Catalog Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook / Schedule Trigger Node**:
  * **Path**: `/webhook/sku-repricing-trigger`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `sku`, `title`, `cogs`, `current_price`, `variant_id`, and `inventory_quantity`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "INVALID_CATALOG_ITEM", "missing_fields": [...] }`.

#### Phase 2: Batching & Hard Margin Guardrails (n8n Level 2)
* **Split In Batches Node**:
  * Chunks incoming arrays of SKUs into manageable subsets (`Batch Size: 5`) to prevent rate-limit exhaustion against competitor sites.
* **Custom Code Node (JavaScript)**:
  * **Hard Margin Floor Calculation**: Enforce that `minimum_allowable_price = cogs * 1.15` (15% net profit margin). Under no circumstances may an agent recommend a price below this floor.
  * **MAP Enforcement**: If a Minimum Advertised Price exists, set `hard_floor = Math.max(minimum_allowable_price, map_price)`.
  * **Token Budgeting**: Estimate prompt payload length before forwarding to the AI Agent.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous E-Commerce Strategic Repricing Agent. Your objective is to maximize revenue without ever violating the Hard Margin Floor or Brand MAP agreements. Query your Competitor Scraper tool to inspect live competitor pricing. Consult your Margin Vector tool to evaluate elasticity rules. Output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `850`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.sku}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: Brand Margin & MAP Vector RAG Tool**:
  * Vector Store containing vendor agreements:
    * Electronics: Strict MAP adherence; maximum allowable discount vs competitor: $2.00.
    * Apparel: Dynamic clearance discounting allowed down to COGS + 10%.
* **Tool 2: Competitor Price Scraper Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_competitor_marketplace_price`
  * Invokes sub-workflow `SUB_Competitor_Scraper` with `{ sku: string, asin: string }`.
  * Returns: Competitor merchant name, listed price, shipping cost, and stock availability status.

#### Phase 5: Shopify Admin REST API Synchronization (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `PUT`
  * **URL**: `https://enterprise-store.myshopify.com/admin/api/2026-01/variants/{{$json.variant_id}}.json`
  * **Authentication**: Header Auth $\rightarrow$ `X-Shopify-Access-Token: {{ $secrets.SHOPIFY_ADMIN_TOKEN }}`
  * **Body**:
    ```json
    {
      "variant": {
        "id": "{{ $json.variant_id }}",
        "price": "{{ $json.recommended_price.toFixed(2) }}",
        "compare_at_price": "{{ $json.current_price.toFixed(2) }}"
      }
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Decision Routing & Loop Cycling (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.price_action === 'PRICE_ADJUSTED'` (Trigger Shopify PUT + Slack alert).
  * Output 1: `$json.price_action === 'PRICE_RETAINED'` (Loop back to Split-In-Batches).
* **Slack Repricing Notification**:
  * Posts alert to `#pricing-intel` detailing SKU, old price, new price, margin impact, and reasoning.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Traps Shopify 429 throttling and scraper timeout exceptions.
  * Logs failed SKU updates to `/data/pricing_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Catalog Item Payload (Test Input)
```json
{
  "sku": "TECH-CAM-4K-01",
  "title": "UltraHD 4K Streaming Webcam with Ring Light",
  "variant_id": "449102910291",
  "cogs": 42.50,
  "current_price": 79.99,
  "map_price": 64.99,
  "inventory_quantity": 420,
  "target_margin_percent": 30
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`Margin_Guardrail_Engine`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. Compute Cost & Floor Constraints
const cogs = Number(inputData.cogs) || 0;
const currentPrice = Number(inputData.current_price) || 0;
const mapPrice = Number(inputData.map_price) || 0;

// Hard Floor: COGS + 15% minimum margin
const rawCostFloor = Number((cogs * 1.15).toFixed(2));
const hardMarginFloor = Math.max(rawCostFloor, mapPrice);

// 2. Current Margin Percentage
const currentMarginPercent = Number((((currentPrice - cogs) / currentPrice) * 100).toFixed(1));

// 3. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    sku: inputData.sku,
    title: inputData.title,
    variant_id: inputData.variant_id,
    cogs: cogs,
    current_price: currentPrice,
    map_price: mapPrice,
    hard_margin_floor: hardMarginFloor,
    current_margin_percent: currentMarginPercent,
    inventory_quantity: inputData.inventory_quantity || 0,
    estimated_tokens: estimatedTokens,
    evaluated_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "RepricingDecisionResult",
  "type": "object",
  "properties": {
    "sku": { "type": "string" },
    "price_action": {
      "type": "string",
      "enum": ["PRICE_ADJUSTED", "PRICE_RETAINED"]
    },
    "current_price": { "type": "number" },
    "competitor_price": { "type": "number" },
    "recommended_price": { "type": "number" },
    "projected_margin_percent": { "type": "number" },
    "floor_breach_prevented": { "type": "boolean" },
    "price_change_rationale": { "type": "string" }
  },
  "required": [
    "sku",
    "price_action",
    "current_price",
    "competitor_price",
    "recommended_price",
    "projected_margin_percent",
    "floor_breach_prevented",
    "price_change_rationale"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Trigger & Schema Filter**: Create Webhook on `POST /webhook/sku-repricing-trigger`. Filter ensure `sku`, `cogs`, `current_price`, and `variant_id` exist; reject invalid items with `400 Bad Request`.
2. **Add Split In Batches Loop**: Insert `Split In Batches` node (`Batch Size: 5`) to cycle through SKU catalog records.
3. **Implement Margin Guardrail Code Node**: Insert JavaScript Code Node with Section 5.2 logic. Confirm `hard_margin_floor` calculation ($\max(42.50 \times 1.15, 64.99) = \$64.99$).
4. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 850`), Window Buffer Memory (`Session Key: {{$json.sku}}`), and Structured Output Parser (Section 5.3).
5. **Attach Tools**:
   - Vector Store RAG tool loaded with MAP guidelines and category elasticity rules.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_competitor_marketplace_price` returning mock competitor prices.
6. **Configure Decision Switch**: Connect Switch node evaluating `$json.price_action`:
   - If `PRICE_ADJUSTED` $\rightarrow$ Route to Shopify HTTP Request Node.
   - If `PRICE_RETAINED` $\rightarrow$ Route directly back to Split In Batches node.
7. **Configure Shopify REST API Node**: Set HTTP Request node to `PUT /admin/api/2026-01/variants/:id.json` with token auth and Retry on Fail enabled.
8. **Assemble Slack Alerting & Loop Closure**: Post summary to `#pricing-intel` and connect output back to the Split In Batches node to process remaining items.
9. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/pricing_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (Competitor Undercut Above Floor)**: Competitor prices SKU at $68.99. Agent recommends $67.99 (above MAP $64.99); verify Shopify PUT executed and Slack alert emitted.
* **TC-002 (Predatory Price Below MAP Protected)**: Competitor dumps SKU at $55.00. Agent detects price is below Hard Floor ($64.99); retains price at $64.99 with `floor_breach_prevented: true`.
* **TC-003 (Missing Data 400 Error)**: Submit item missing `cogs` and `sku`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (Shopify API 429 Retry)**: Simulate HTTP 429 on Shopify endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate Shopify Admin token; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Trigger setup (5), Filter validation (5), Switch repricing routing (5).
* **n8n Level 2 (20 Pts)**: Hard margin floor logic (10), Split-In-Batches loop configuration (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: MAP & Brand Vector RAG (10), Competitor Scraper Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: Shopify REST PUT request with token auth (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Negative Gross Margin Breach**: Recommending a price below COGS + 15% or MAP.
2. **Gate 2: Hardcoded API Secrets**: Plaintext storage of Shopify Admin tokens on canvas nodes.
3. **Gate 3: Infinite Batch Loop**: Misconfiguring the Split-In-Batches node resulting in an infinite execution cycle.
4. **Gate 4: Unhandled Pipeline Drop**: SKU update dropped silently on Shopify failure without DLQ logging.

---

*Practical Assessment Specification complete and verified.*

