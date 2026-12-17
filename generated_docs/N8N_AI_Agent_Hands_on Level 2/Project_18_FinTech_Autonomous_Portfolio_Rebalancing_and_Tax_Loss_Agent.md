# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 18: WealthTech Portfolio Rebalancing & Tax-Loss Harvesting Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 17: Procurement PO](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_17_Autonomous_Supply_Chain_Procurement_and_PO_Negotiation_Agent.md) | **Project 18: Portfolio Rebalancing Agent** | [Project 19: EdTech Learning](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_19_EdTech_Autonomous_Curriculum_and_Adaptive_Learning_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 18: WealthTech Portfolio Rebalancing & Tax-Loss Harvesting Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-18** |
| **Industry Domain** | Wealth Management, FinTech, Algorithmic Advisory & Tax Optimization |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), Daily Portfolio Drift Schedule Trigger, Investment Policy Vector RAG, JS Asset Allocation & Wash-Sale Engine, Brokerage REST API (Alpaca / IBKR), Rebalancing ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Registered Investment Advisors (RIAs) and wealth managers oversee thousands of client portfolios:
1. **Asset Allocation Drift**: As equity sectors diverge, portfolios drift away from target allocations, exposing conservative retirees to unintended market drawdowns.
2. **Missed Tax-Loss Harvesting Windows**: Capturing temporary unrealized capital losses to offset ordinary income requires daily monitoring that human portfolio managers cannot perform at scale.
3. **IRS Wash-Sale Rule Violations**: Re-buying substantially identical securities within 30 days disallows tax deductions and triggers regulatory penalties.
4. **Execution Latency in High-Volatilty Markets**: Generating and balancing block trade tickets across custodians takes days of manual spreadsheet reconciliation.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Portfolio Rebalancing & Tax-Loss Harvesting Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Scheduled Cron trigger firing daily at market close (`Schedule Trigger 16:15 EST`), payload validation filter verifying portfolio holdings data (`account_id`, `risk_profile`, `cash_balance`, `holdings_array`), Switch node routing by account risk tier (Aggressive Growth vs. Balanced vs. Capital Preservation), and advisor Slack notifications.
* **n8n Level 2 Architecture**: Custom JavaScript Code node calculating target allocation deltas, identifying unrealized losses $> \$1,000$, validating IRS 30-day wash-sale exclusion windows, sub-workflow fiduciary compliance escalation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Custodian Brokerage APIs (e.g., Alpaca / Interactive Brokers `POST /v2/orders`) with Bearer OAuth2 authentication, dynamic headers, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **Client Investment Policy Statement (IPS) & IRS Tax Harvesting Rules**, a **Sub-Workflow Order Dispatch tool**, and a strict typed JSON Output Parser emitting rebalancing execution orders and tax harvesting reports.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        Cron["Schedule Trigger<br>Daily Market Close 16:15 EST"] --> FetchHoldings["HTTP Request Node<br>Fetch Account Holdings"]
        FetchHoldings --> FilterVal{"Filter Node<br>Validate Holdings Schema"}
        FilterVal -- "Invalid" --> Err400["Log Ingestion Error"]
        FilterVal -- "Valid" --> SwitchRisk{"Switch Node<br>Risk Profile Routing"}
        SwitchRisk -- "Aggressive / Drift > 5%" --> SlackAlert["Slack Advisor Card<br>#wealth-rebalance"]
        SwitchRisk -- "Balanced / Low Drift" --> JSRebalance
        SlackAlert --> JSRebalance
    end

    subgraph PreProc ["Phase 2: Allocation Drift & Wash-Sale Engine (n8n Level 2)"]
        JSRebalance["JavaScript Code Node<br>- Calculate Target Weight Variance<br>- Identify Tax Loss Harvest Candidates<br>- Filter 30-Day Wash-Sale Conflicts"]
    end

    subgraph AgentCore ["Phase 3: Fiduciary Portfolio AI Agent (AI Agent Container)"]
        JSRebalance --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>Investment Policy Statements & IRS Tax Rules<br>(Similarity >= 0.78)"]
        AIAgent <--> OrderTool["Sub-Workflow Tool<br>Execute Trade Batch Sub-Workflow"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Rebalancing Orders JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Custodian Brokerage REST API (API Integration)"]
        JSONParser --> BrokerAPI["HTTP Request Node<br>Alpaca / IBKR Orders API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#trading-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Schedule Trigger**: Configure Schedule Trigger running Monday-Friday at `16:15 EST`.
* **Task 1.2: Payload Validation Filter**: Verify presence of `account_id`, `risk_profile`, `cash_balance`, and non-empty `holdings`.
* **Task 1.3: Multi-Branch Switch Routing**: Route by drift threshold: Output 0 (`CRITICAL_DRIFT_GT_5_PCT`), Output 1 (`MODERATE_DRIFT_2_TO_5_PCT`), Output 2 (`WITHIN_TOLERANCE`).
* **Task 1.4: Notification**: Post portfolio summary card to Slack `#wealth-rebalance` for accounts exceeding 5% allocation drift.

#### Phase 2: Allocation Drift & Wash-Sale Engine (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Compute variance against target weights and detect tax loss opportunities without violating wash-sale rules:

```javascript
// n8n Level 2 Code Node: Portfolio Drift & Tax Loss Harvester
const item = $input.first().json;

// Target asset model (e.g., Balanced 60/40)
const targets = {
  US_EQUITY: 0.40,
  INTL_EQUITY: 0.20,
  BONDS: 0.30,
  CASH: 0.10
};

const holdings = item.holdings || [];
let totalPortfolioValue = parseFloat(item.cash_balance) || 0;

holdings.forEach(h => {
  totalPortfolioValue += (parseFloat(h.shares) * parseFloat(h.current_price));
});

const rebalanceOrders = [];
const taxHarvestCandidates = [];

holdings.forEach(h => {
  const currentVal = parseFloat(h.shares) * parseFloat(h.current_price);
  const costBasis = parseFloat(h.cost_basis_total) || currentVal;
  const currentWeight = totalPortfolioValue > 0 ? (currentVal / totalPortfolioValue) : 0;
  const targetWeight = targets[h.asset_class] || 0.25;
  const drift = currentWeight - targetWeight;
  const unrealizedGainLoss = currentVal - costBasis;

  // Tax loss harvesting criteria: Loss > $1,000 and last traded > 31 days ago (wash sale protection)
  const daysSinceLastTrade = parseInt(h.days_since_last_trade) || 45;
  if (unrealizedGainLoss < -1000 && daysSinceLastTrade > 30) {
    taxHarvestCandidates.push({
      symbol: h.symbol,
      unrealized_loss: unrealizedGainLoss,
      suggested_replacement_etf: h.tax_swap_proxy || 'VTI'
    });
  }

  if (Math.abs(drift) > 0.03) { // 3% drift threshold
    rebalanceOrders.push({
      symbol: h.symbol,
      asset_class: h.asset_class,
      current_weight_pct: (currentWeight * 100).toFixed(2),
      target_weight_pct: (targetWeight * 100).toFixed(2),
      drift_pct: (drift * 100).toFixed(2),
      recommended_action: drift > 0 ? 'SELL' : 'BUY'
    });
  }
});

return [{
  json: {
    account_id: item.account_id,
    risk_profile: item.risk_profile,
    total_portfolio_value: Math.round(totalPortfolioValue),
    rebalance_needed: rebalanceOrders.length > 0,
    rebalance_orders: rebalanceOrders,
    tax_harvest_candidates: taxHarvestCandidates
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_Execute_Trade_Block.json` to stage orders with the custodian.

#### Phase 3: Brokerage Custodian REST API Integration (API Integration)
* **Task 3.1: RESTful Trade Staging**: Call Alpaca / Interactive Brokers API (`POST /v2/orders`) with Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff).

#### Phase 4: Autonomous Fiduciary Rebalancing AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.1$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.account_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **Client Investment Policy Statements, Custodian Fee Schedules & IRS Wash-Sale Directives** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "account_id": { "type": "string" },
    "fiduciary_verdict": {
      "type": "string",
      "enum": ["EXECUTE_FULL_REBALANCE", "EXECUTE_TAX_HARVEST_ONLY", "HOLD_PORTFOLIO_BALANCED"]
    },
    "total_capital_loss_harvested": { "type": "number" },
    "trades_to_execute": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "action": { "type": "string", "enum": ["BUY", "SELL"] },
          "symbol": { "type": "string" },
          "notional_value": { "type": "number" },
          "order_type": { "type": "string", "enum": ["MARKET", "LIMIT"] }
        },
        "required": ["action", "symbol", "notional_value", "order_type"]
      }
    },
    "wash_sale_compliance_verified": { "type": "boolean" },
    "fiduciary_advisor_rationale": { "type": "string" }
  },
  "required": [
    "account_id",
    "fiduciary_verdict",
    "total_capital_loss_harvested",
    "trades_to_execute",
    "wash_sale_compliance_verified",
    "fiduciary_advisor_rationale"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Over-Allocated Tech Stock with Tax Loss Harvesting
```bash
curl -X POST "http://localhost:5678/webhook/portfolio-audit" \
  -H "Content-Type: application/json" \
  -d '{
    "account_id": "ACC-WM-90214",
    "risk_profile": "BALANCED_GROWTH",
    "cash_balance": 15000,
    "holdings": [
      {
        "symbol": "QQQ",
        "asset_class": "US_EQUITY",
        "shares": 120,
        "current_price": 480.00,
        "cost_basis_total": 52000,
        "days_since_last_trade": 42,
        "tax_swap_proxy": "VTI"
      },
      {
        "symbol": "BND",
        "asset_class": "BONDS",
        "shares": 250,
        "current_price": 72.00,
        "cost_basis_total": 21000,
        "days_since_last_trade": 60,
        "tax_swap_proxy": "AGG"
      }
    ]
  }'
```
* **Expected Outcome**: Filter passes; JavaScript calculates US Equity weight at 76% (target 40%); identifies QQQ loss; wash-sale verified (>30 days); AI Agent trims QQQ, initiates tax loss swap into VTI, and buys BND to restore 60/40 target.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 18: WEALTHTECH REBALANCING AGENT - GRADED RUBRIC                                          |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Schedule Trigger / Webhook configured properly                         | [5 pts]             |
|    - Schema filter node rejecting malformed accounts with HTTP 400          | [5 pts]             |
|    - Switch node routing by drift tier + Slack advisor notification         | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node calculating drift & unrealized losses      | [8 pts]             |
|    - 30-day IRS wash-sale exclusion verification logic                      | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (Trade Block Dispatch)  | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific Fiduciary Advisor system prompt | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.1)                  | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - Investment Policy Statements & IRS Tax Rules Vector RAG (threshold>=0.7| [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling trade execution           | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling Brokerage API with Bearer Auth       | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #trading-dlq                  | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: Brokerage API tokens must use n8n Credentials or `$env.ALPACA_SECRET_KEY`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Wash-Sale Violations)**: The agent must never execute a tax-loss sale if the security was purchased within the trailing 30 days.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

