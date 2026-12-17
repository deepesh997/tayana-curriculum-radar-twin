# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 04: Customer Churn Prevention & Autonomous Retention Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 03: Supply Chain](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_03_Supply_Chain_Logistics_Tracking_and_Customs_Exception_Agent.md) | **Project 04: Customer Churn Agent** | [Project 05: Competitor Price Intelligence](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_05_E_Commerce_Competitor_Price_Intelligence_and_Dynamic_Re_Pricing_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 04: Customer Churn Prevention & Autonomous Retention Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-04** |
| **Industry Domain** | B2B SaaS, Customer Success, Subscription Billing & FinTech REST APIs |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Stripe Billing REST API, SaaS Retention Playbook Vector RAG, Slack / CRM Webhooks |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
For subscription-based B2B software enterprises, acquiring a new customer costs 5 to 7 times more than retaining an existing one. Customer success operations suffer from major structural weaknesses:
1. **Lagging Churn Detection**: Account executives often discover churn risk only after an enterprise client clicks "Cancel Subscription" or disputes an invoice, leaving zero window for proactive intervention.
2. **Generic Retention Offers**: Standardized retention discounts (e.g. "Take 10% off for 3 months") fail to address the actual root cause of churn—such as lack of product adoption, executive sponsor turnover, or technical bugs.
3. **Billing API Disconnects**: Customer Success managers must manually log into payment gateways (Stripe / Recurly) to generate custom discount coupons and update subscription renewal terms.
4. **Data Privacy & Revenue Leakage**: Automated discounting without executive governance leads to uncontrolled margin erosion and unauthorized pricing concessions.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Customer Churn Prevention & Autonomous Retention Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of telemetry churn signals (`POST /webhook/user-churn-signal`), schema validation filter, churn-probability switch routing ($\ge 70\%$ High Risk vs $<70\%$ Low/Moderate Risk), and automated account manager alerting.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for Customer Lifetime Value (LTV) calculation, churn driver classification (Billing Friction vs Inactivity vs Feature Gaps), sub-workflow usage history querying (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with the Stripe Billing API (`POST /v1/coupons` and `POST /v1/subscriptions/:id`), Bearer token authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the Enterprise Retention Playbook and discounting rules, an **Account Engagement sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/user-churn-signal"] --> FilterVal{"Filter Node<br>Validate Required Telemetry"}
        FilterVal -- "Missing Attributes" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Signal" --> JSLtv
    end

    subgraph PreProc ["Phase 2: LTV & Driver Calculation (n8n Level 2)"]
        JSLtv["JavaScript Code Node<br>- Compute Net LTV & Run-Rate<br>- Classify Churn Driver<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 850"]
        Mem["Window Buffer Memory<br>Session Key: $json.account_id<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Retention Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolPlay["Tool 1: Retention Playbook Vector RAG<br>Discount Thresholds & Intervention Tiers"]
        ToolUsage["Tool 2: Usage Audit Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/telemetry/account"]
    end

    subgraph Billing_Sync ["Phase 5: Stripe Billing REST API Discounting (API Integration)"]
        StripeCoupon["HTTP Request Node (REST API)<br>POST /v1/coupons & PATCH /v1/subscriptions/:id<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)"]
        SwitchRisk{"Switch Node<br>Churn Probability Evaluation"}
        SlackUrgent["Slack Urgent Alert to #churn-war-room<br>High Churn Risk >= 70%"]
        RoutineLog["Customer Success Audit Queue<br>Low / Moderate Risk < 70%"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger FinOps Alert"]
    end

    JSLtv --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolPlay
    AIAgent <-->|Autonomous Tool Call| ToolUsage
    AIAgent --> SwitchRisk
    SwitchRisk -- "Churn Prob >= 70%" --> StripeCoupon
    StripeCoupon --> SlackUrgent
    SwitchRisk -- "Churn Prob < 70%" --> RoutineLog
    AIAgent -.->|On Failure| ErrTrigger
    StripeCoupon -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Churn Signal Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/user-churn-signal`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `account_id`, `company_name`, `subscription_id`, `current_mrr`, `tenure_months`, and `signal_type`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "INVALID_CHURN_SIGNAL", "missing_fields": [...] }`.

#### Phase 2: LTV & Churn Driver Pre-Processing (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Lifetime Value (LTV) Calculation**: Calculate `LTV = current_mrr * tenure_months`.
  * **Primary Driver Tagging**: Categorize signals:
    * `INACTIVITY_DROP`: Active daily users dropped $> 50\%$.
    * `PAYMENT_FAILURE`: Two or more consecutive dunning failures.
    * `EXECUTIVE_SPONSOR_DEPARTED`: Admin email change or explicit cancellation inquiry.
  * **Token Budget Estimation**: Calculate total character count and enforce budget limits.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous Enterprise Customer Retention Specialist. Your objective is to formulate an individualized, high-impact retention intervention for at-risk B2B accounts. Consult your Retention Playbook Vector tool to verify maximum allowable discount caps based on account LTV. Propose actionable, personalized solutions and output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `850`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.account_id}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: Retention Playbook Vector RAG Tool**:
  * Vector Store containing discounting rules:
    * Accounts with $LTV \ge \$50,000$: Eligible for up to 25% discount for 6 months + dedicated Solutions Architect review.
    * Accounts with $LTV < \$50,000$: Maximum 15% discount for 3 months.
    * Inactivity issues: Zero discount; recommend onboarding re-training.
* **Tool 2: Product Engagement Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_account_feature_usage`
  * Invokes sub-workflow `SUB_SaaS_Telemetry_Query` with `{ account_id: string }`.
  * Returns: Most-used feature modules, login frequency trends, and unaddressed support tickets.

#### Phase 5: Stripe Billing REST API Discount Creation (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `POST`
  * **URL**: `https://api.stripe.com/v1/coupons`
  * **Authentication**: Header Auth $\rightarrow$ `Authorization: Bearer {{ $secrets.STRIPE_SECRET_KEY }}`
  * **Headers**: `Content-Type: application/x-www-form-urlencoded`
  * **Body Parameters**:
    `percent_off={{ $json.recommended_discount_percent }}&duration=repeating&duration_in_months=3&id=RETENTION_{{ $json.account_id }}`
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.churn_probability >= 70` (High Churn Risk).
  * Output 1: `$json.churn_probability < 70` (Moderate/Low Churn Risk).
* **Slack Churn War Room Alert**:
  * Posts urgent alert to `#churn-war-room` with company name, MRN, LTV, root cause, tailored executive draft email, and applied Stripe coupon code.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Catches Stripe API authentication failures or LLM rate limits.
  * Writes unhandled retention events to `/data/churn_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Churn Signal Payload (Test Input)
```json
{
  "account_id": "ACC-CORP-4018",
  "company_name": "Apex Logistics Global",
  "subscription_id": "sub_1N8nLiveStripe88",
  "current_mrr": 4500,
  "tenure_months": 22,
  "signal_type": "EXECUTIVE_CANCELLATION_INQUIRY",
  "primary_contact_email": "vp-eng@apexlogistics.io",
  "signal_details": "VP of Engineering reached out stating they are considering migrating to an in-house open-source stack due to budget cuts and lack of advanced API throttling features."
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`Retention_Ltv_Engine`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. Calculate Net Lifetime Value (LTV)
const mrr = Number(inputData.current_mrr) || 0;
const tenure = Number(inputData.tenure_months) || 1;
const netLtv = mrr * tenure;

// 2. Churn Driver Classification
let driverCategory = "GENERAL_DISSATISFACTION";
const details = (inputData.signal_details || "").toLowerCase();

if (details.includes("budget") || details.includes("pricing") || details.includes("cost")) {
  driverCategory = "BUDGET_PRICING_PRESSURE";
} else if (details.includes("feature") || details.includes("missing") || details.includes("api")) {
  driverCategory = "FEATURE_GAP_LIMITATION";
} else if (details.includes("slow") || details.includes("bug") || details.includes("downtime")) {
  driverCategory = "PERFORMANCE_STABILITY";
}

// 3. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    account_id: inputData.account_id,
    company_name: inputData.company_name,
    subscription_id: inputData.subscription_id,
    current_mrr: mrr,
    tenure_months: tenure,
    net_ltv: netLtv,
    driver_category: driverCategory,
    signal_type: inputData.signal_type,
    primary_contact_email: inputData.primary_contact_email,
    signal_details: inputData.signal_details,
    estimated_tokens: estimatedTokens,
    analyzed_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "RetentionStrategyResult",
  "type": "object",
  "properties": {
    "account_id": { "type": "string" },
    "company_name": { "type": "string" },
    "churn_probability": { "type": "integer", "minimum": 0, "maximum": 100 },
    "retention_tier": {
      "type": "string",
      "enum": ["EXECUTIVE_ESCALATION", "STANDARD_DISCOUNT", "PRODUCT_ENABLEMENT"]
    },
    "recommended_discount_percent": { "type": "integer", "minimum": 0, "maximum": 25 },
    "root_cause_diagnosis": { "type": "string" },
    "retention_action_items": {
      "type": "array",
      "items": { "type": "string" }
    },
    "executive_outreach_email": { "type": "string" }
  },
  "required": [
    "account_id",
    "company_name",
    "churn_probability",
    "retention_tier",
    "recommended_discount_percent",
    "root_cause_diagnosis",
    "retention_action_items",
    "executive_outreach_email"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/user-churn-signal`. Validate mandatory attributes (`account_id`, `company_name`, `current_mrr`, `tenure_months`); return `400 Bad Request` if invalid.
2. **Implement LTV & Driver Engine**: Add JavaScript Code Node with the script from Section 5.2. Confirm LTV calculation ($4,500 \times 22 = \$99,000$) and driver classification (`BUDGET_PRICING_PRESSURE`).
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 850`), Window Buffer Memory (`Session Key: {{$json.account_id}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with Enterprise Retention Playbook and discounting guidelines.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_account_feature_usage` returning mock product usage telemetry.
5. **Configure Decision Switch**: Connect Switch node evaluating `$json.churn_probability`:
   - Route $\ge 70\%$ to Stripe Coupon Creation Node.
   - Route $< 70\%$ to Standard Audit Logger.
6. **Configure Stripe REST API Node**: Set HTTP Request node to `POST /v1/coupons` with Bearer auth and Retry on Fail enabled.
7. **Assemble Slack Alerting**: Connect Slack node on high-churn branch posting formatted executive intervention summary.
8. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/churn_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (High-LTV At-Risk Enterprise Account)**: Submit payload from Section 5.1. Verify `churn_probability >= 70%`, LTV $\ge \$50k$ eligible for 20% discount coupon, Stripe coupon created, and urgent Slack alert dispatched.
* **TC-002 (Low-Risk Minor Feature Inquiry)**: Submit minor bug report on stable account. Verify `churn_probability < 30%`, zero discount applied, and routed to routine product enablement queue.
* **TC-003 (Missing Data 400 Error)**: Submit payload missing `account_id` and `current_mrr`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (Stripe API 429 Retry)**: Simulate HTTP 429 on Stripe endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate Stripe API credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch risk routing (5).
* **n8n Level 2 (20 Pts)**: LTV calculation (10), Churn driver classification (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: Retention Playbook Vector RAG (10), Usage Audit Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: Stripe REST POST request with Bearer token (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Excessive Discount Concession**: Offering $> 25\%$ discount in violation of corporate FinOps guardrails.
2. **Gate 2: Hardcoded API Secrets**: Storing Stripe Secret Keys in plaintext on canvas nodes.
3. **Gate 3: Unhandled Pipeline Drop**: Churn signal silently dropped on Stripe API error without DLQ logging.
4. **Gate 4: Unverified Churn Probability**: Emitting arbitrary churn probabilities without referencing LTV or product usage.

---

*Practical Assessment Specification complete and verified.*

