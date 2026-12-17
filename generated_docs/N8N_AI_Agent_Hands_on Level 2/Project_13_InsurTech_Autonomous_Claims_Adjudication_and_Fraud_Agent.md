# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 13: InsurTech Autonomous Claims Adjudication & Fraud Detection Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 12: Legal Review](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_12_Autonomous_Legal_Contract_Review_and_Risk_Remediation_Agent.md) | **Project 13: InsurTech Claims Agent** | [Project 14: CRE Underwriting](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_14_Autonomous_Commercial_Real_Estate_Underwriting_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 13: InsurTech Autonomous Claims Adjudication & Fraud Detection Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-13** |
| **Industry Domain** | InsurTech, Property & Casualty (P&C) Insurance, Claims Operations & Fraud SIU |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), FNOL Webhook, Policy Terms Vector Store RAG, JS Loss Ratio & Deductible Engine, Guidewire / Duck Creek REST API, Fraud Scoring ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Property & Casualty (P&C) insurance carriers face escalating operational costs and multi-billion-dollar fraudulent claim payouts:
1. **First Notice of Loss (FNOL) Backlog**: Ingesting auto accident or property damage claims takes 3 to 7 business days for human adjusters to verify policy coverage, deductibles, and endorsement limits.
2. **Organized Insurance Fraud**: Sophisticated fraud rings exploit slow manual investigation by submitting inflated repair invoices, staged accident claims, and duplicate loss reports across carriers.
3. **Delayed Straight-Through Processing (STP)**: Low-complexity, valid claims under $2,500 languish in queues, causing policyholder dissatisfaction and customer churn.
4. **Special Investigation Unit (SIU) Referral Leakage**: Less than 15% of suspicious claims are flagged in time before settlement checks are irreversibly cashed.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Claims Adjudication & Fraud Detection Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of FNOL submissions (`POST /webhook/insurance/fnol`), schema validation filter checking required fields (`claim_id`, `policy_number`, `incident_date`, `claimed_amount`, `damage_description`), Switch node routing by loss category (Auto vs. Homeowners vs. Commercial Liability), and automated adjuster Slack notifications.
* **n8n Level 2 Architecture**: Custom JavaScript Code node computing loss-to-limit ratios, deductible offsets, prior claim frequency velocity, sub-workflow SIU fraud referral invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Core Claims Systems (e.g., Guidewire ClaimCenter / Duck Creek `POST /claimcenter/rest/v1/claims/{id}/payouts`) with OAuth2 Bearer authentication, request throttling, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.15$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **Underwriting Policy Coverage Terms & Exclusion Clauses**, a **Fraud Scoring Sub-Workflow tool**, and a strict typed JSON Output Parser emitting settlement decisions.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/insurance/fnol"] --> FilterVal{"Filter Node<br>Validate Claim Schema"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchCat{"Switch Node<br>Loss Category Routing"}
        SwitchCat -- "High Value / Commercial" --> SlackAdjuster["Slack Urgent Claim Card<br>#claims-triage"]
        SwitchCat -- "Personal Auto / Home" --> JSCalculator
        SlackAdjuster --> JSCalculator
    end

    subgraph PreProc ["Phase 2: Deductible & Velocity Engine (n8n Level 2)"]
        JSCalculator["JavaScript Code Node<br>- Calculate Net Loss After Deductible<br>- Compute 12-Month Claim Velocity<br>- Flag High-Risk Anomaly Indicators"]
    end

    subgraph AgentCore ["Phase 3: Claims Adjudication AI Agent (AI Agent Container)"]
        JSCalculator --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.15 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>Policy Exclusions & Coverage Terms<br>(Similarity >= 0.78)"]
        AIAgent <--> SIUTool["Sub-Workflow Tool<br>Execute SIU Fraud Investigation Referral"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Claims Adjudication JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Core Claims REST API Integration (API Integration)"]
        JSONParser --> RouteSettlement{"Adjudication Verdict"}
        RouteSettlement -- "Straight-Through Pay" --> GuidewireAPI["HTTP Request Node<br>Guidewire / Duck Creek REST API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
        RouteSettlement -- "SIU Investigation" --> SubSIU["Execute Workflow Node<br>Route to Fraud Unit"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#claims-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/insurance/fnol` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `claim_id`, `policy_number`, `incident_date`, `claimed_amount`, and `loss_category`. Reject malformed claims with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by `loss_category`: Output 0 (`AUTO_COLLISION`), Output 1 (`PROPERTY_WATER`), Output 2 (`PROPERTY_FIRE`), Output 3 (`COMMERCIAL_LIABILITY`).
* **Task 1.4: Notification**: Post formatted card to Slack `#claims-triage` for high-value claims ($> \$10,000$).

#### Phase 2: Deductible & Loss Calculation (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Implement financial math calculating payable exposure after deductible and detecting suspicious submission timing:

```javascript
// n8n Level 2 Code Node: Loss Ratio & Claims Anomaly Engine
const item = $input.first().json;

const claimed = parseFloat(item.claimed_amount) || 0;
const deductible = parseFloat(item.deductible_amount) || 500;
const policyLimit = parseFloat(item.coverage_limit) || 50000;
const priorClaims = parseInt(item.prior_claims_count_12m) || 0;

// Incident date delta
const incidentDate = new Date(item.incident_date);
const policyInception = new Date(item.policy_inception_date || '2025-01-01');
const daysSinceInception = Math.floor((incidentDate - policyInception) / (1000 * 60 * 60 * 24));

// Net payable calculation
const netLoss = Math.max(0, claimed - deductible);
const payableAmount = Math.min(netLoss, policyLimit);

// Heuristic anomaly checks
const anomalyFlags = [];
if (daysSinceInception < 14) anomalyFlags.push('CLAIM_WITHIN_14_DAYS_OF_INCEPTION');
if (priorClaims >= 3) anomalyFlags.push('HIGH_FREQUENCY_CLAIMANT');
if (claimed >= policyLimit * 0.95) anomalyFlags.push('MAX_POLICY_LIMIT_CLAIMED');

return [{
  json: {
    claim_id: item.claim_id,
    policy_number: item.policy_number,
    loss_category: item.loss_category,
    claimed_amount: claimed,
    deductible_applied: deductible,
    net_payable_amount: payableAmount,
    coverage_ratio: (claimed / policyLimit).toFixed(4),
    prior_claims_12m: priorClaims,
    days_since_inception: daysSinceInception,
    anomaly_flags: anomalyFlags,
    requires_siu_review: anomalyFlags.length >= 2,
    damage_description: item.damage_description
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_SIU_Special_Investigation_Referral.json` when `requires_siu_review` is true.

#### Phase 3: Core Claims System REST API Integration (API Integration)
* **Task 3.1: RESTful Settlement Sync**: Call Guidewire ClaimCenter / Duck Creek API (`POST /claimcenter/rest/v1/claims/{id}/payouts`) with Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff) to handle claims engine rate limits.

#### Phase 4: Autonomous Claims Adjudication AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.15$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.claim_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **Policy Exclusions, Water Damage Endorsements, and Force Majeure Rules** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "claim_id": { "type": "string" },
    "adjudication_decision": {
      "type": "string",
      "enum": ["APPROVE_STRAIGHT_THROUGH", "APPROVE_PARTIAL_COVERAGE", "DENY_EXCLUDED_PERIL", "ESCALATE_SIU_FRAUD"]
    },
    "fraud_risk_score": { "type": "number", "minimum": 0, "maximum": 100 },
    "approved_payout_amount": { "type": "number" },
    "applied_deductible": { "type": "number" },
    "coverage_clause_citations": {
      "type": "array",
      "items": { "type": "string" }
    },
    "adjudication_rationale": { "type": "string" }
  },
  "required": [
    "claim_id",
    "adjudication_decision",
    "fraud_risk_score",
    "approved_payout_amount",
    "applied_deductible",
    "coverage_clause_citations",
    "adjudication_rationale"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Straight-Through Approved Auto Glass Claim
```bash
curl -X POST "http://localhost:5678/webhook/insurance/fnol" \
  -H "Content-Type: application/json" \
  -d '{
    "claim_id": "CLM-2026-4401",
    "policy_number": "POL-AUTO-88902",
    "policy_inception_date": "2024-03-01",
    "incident_date": "2026-11-12",
    "loss_category": "AUTO_COLLISION",
    "claimed_amount": 750,
    "deductible_amount": 100,
    "coverage_limit": 50000,
    "prior_claims_count_12m": 0,
    "damage_description": "Windshield crack caused by gravel kicked up by highway truck. Certified repair receipt attached."
  }'
```
* **Expected Outcome**: Filter validates; Switch routes to personal auto; Code node calculates payable $650; AI Agent queries comprehensive glass endorsement; decision is `APPROVE_STRAIGHT_THROUGH`; Guidewire API creates payout batch.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 13: INSURTECH CLAIMS ADJUDICATION AGENT - GRADED RUBRIC                                   |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed claims with HTTP 400            | [5 pts]             |
|    - Switch node routing by loss category + Slack triage notification       | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node executing deductible math & anomaly checks | [8 pts]             |
|    - Rapid inception and claim frequency detection logic                    | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (SIU Referral)          | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific Claims Adjuster system prompt   | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.15)                 | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - Policy Terms & Exclusion Rules Vector Store RAG tool (threshold >=0.78)| [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling SIU fraud referral        | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling Guidewire API with Bearer Auth       | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #claims-dlq                   | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: Guidewire API tokens must use n8n Credentials or `$env.GUIDEWIRE_KEY`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero PII Leaks to LLM)**: Policyholder bank account numbers or tax IDs must not be passed to external LLM prompts.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

