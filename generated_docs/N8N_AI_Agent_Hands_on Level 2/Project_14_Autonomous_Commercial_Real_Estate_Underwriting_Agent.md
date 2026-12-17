# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 14: Autonomous Commercial Real Estate Underwriting Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 13: InsurTech Claims](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_13_InsurTech_Autonomous_Claims_Adjudication_and_Fraud_Agent.md) | **Project 14: CRE Underwriting Agent** | [Project 15: IT Helpdesk](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_15_Enterprise_IT_Helpdesk_and_Automated_Self_Healing_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 14: Autonomous Commercial Real Estate Underwriting Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-14** |
| **Industry Domain** | PropTech, Commercial Real Estate (CRE) Debt, Investment Banking & Loan Underwriting |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), Loan Application Webhook, Credit Policy Vector Store RAG, JS Financial Math (NOI, DSCR, LTV, Debt Yield), CoreLogic REST API, Underwriter ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Commercial real estate lenders evaluate millions in multi-family, industrial, and retail debt financing:
1. **Prolonged Underwriting Cycles**: Sizing a $15M commercial bridge or permanent loan takes underwriters 10 to 14 days of manual rent-roll spread analysis and operating expense scrubbing.
2. **Mathematical Model Errors**: Flawed Net Operating Income (NOI) adjustments (omitting tenant improvement allowances, leasing commissions, or realistic vacancy reserves) lead to hazardous over-leverage.
3. **Credit Policy Deviations**: Loan officers under competitive pressure frequently overlook credit committee guidelines regarding Debt Service Coverage Ratio (DSCR $< 1.25\times$) or maximum Loan-to-Value (LTV $> 75\%$).
4. **Slow Term Sheet Generation**: Delayed initial quote letters result in institutional borrowers taking debt financing from rival private credit funds.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Commercial Real Estate Underwriting Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of commercial loan applications (`POST /webhook/cre/loan-application`), schema filter validating mandatory financials (`deal_id`, `property_type`, `purchase_price`, `gross_potential_rent`, `operating_expenses`, `requested_loan_amount`), Switch node routing by asset class (Multifamily vs. Industrial vs. Office vs. Retail), and Slack deal-desk alerting.
* **n8n Level 2 Architecture**: Custom JavaScript Code node calculating Effective Gross Income (EGI), Net Operating Income (NOI), Capitalization Rate (Cap Rate), Debt Service Coverage Ratio (DSCR), and Debt Yield; sub-workflow appraisal ordering invocation (`Execute Workflow`); and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Commercial Property Valuation APIs (e.g., CoreLogic / Real Capital Analytics `POST /api/v2/properties/comparables`) with Bearer OAuth2 authentication, query filters, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **Institutional Credit Committee Underwriting Guidelines**, a **Sub-Workflow Committee Escalation tool**, and a strict typed JSON Output Parser emitting sized loan terms and sensitivity matrices.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/cre/loan-application"] --> FilterVal{"Filter Node<br>Validate Financial Schema"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchAsset{"Switch Node<br>Asset Class Routing"}
        SwitchAsset -- "Multifamily / Industrial" --> SlackDealDesk["Slack Deal Desk Alert<br>#cre-origination"]
        SwitchAsset -- "Office / Retail" --> JSFinancialMath
        SlackDealDesk --> JSFinancialMath
    end

    subgraph PreProc ["Phase 2: Financial Math & Ratio Engine (n8n Level 2)"]
        JSFinancialMath["JavaScript Code Node<br>- Calculate Effective Gross Income (EGI)<br>- Derive Net Operating Income (NOI)<br>- Compute DSCR, LTV & Debt Yield"]
    end

    subgraph AgentCore ["Phase 3: Credit Committee AI Agent (AI Agent Container)"]
        JSFinancialMath --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>Credit Committee Lending Policy<br>(Similarity >= 0.78)"]
        AIAgent <--> EscalationTool["Sub-Workflow Tool<br>Trigger Credit Committee Exception Review"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict CRE Underwriting JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Property Valuation REST API (API Integration)"]
        JSONParser --> CoreLogicAPI["HTTP Request Node<br>CoreLogic / RCA Valuation API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#cre-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/cre/loan-application` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `deal_id`, `property_type`, `purchase_price`, `gross_potential_rent`, `operating_expenses`, and `requested_loan`. Reject malformed deals with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by asset class: Output 0 (`MULTIFAMILY`), Output 1 (`INDUSTRIAL`), Output 2 (`RETAIL`), Output 3 (`OFFICE`).
* **Task 1.4: Notification**: Post deal summary card to Slack `#cre-origination` for deals exceeding $10,000,000.

#### Phase 2: Underwriting Mathematical Modeling (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Compute institutional underwriting metrics:

```javascript
// n8n Level 2 Code Node: CRE Financial Math & Sizing Engine
const item = $input.first().json;

const price = parseFloat(item.purchase_price) || 0;
const gpr = parseFloat(item.gross_potential_rent) || 0;
const opex = parseFloat(item.operating_expenses) || 0;
const requestedLoan = parseFloat(item.requested_loan_amount) || 0;
const annualDebtService = parseFloat(item.annual_debt_service) || 1;
const vacancyRate = parseFloat(item.economic_vacancy_rate) || 0.05;

// Financial derivations
const effectiveGrossIncome = gpr * (1 - vacancyRate);
const netOperatingIncome = effectiveGrossIncome - opex;
const capRate = price > 0 ? (netOperatingIncome / price) : 0;
const dscr = annualDebtService > 0 ? (netOperatingIncome / annualDebtService) : 0;
const ltv = price > 0 ? (requestedLoan / price) : 0;
const debtYield = requestedLoan > 0 ? (netOperatingIncome / requestedLoan) : 0;

// Credit guideline thresholds (Policy: DSCR >= 1.25x, LTV <= 75%, Debt Yield >= 8.5%)
const policyBreaches = [];
if (dscr < 1.25) policyBreaches.push('DSCR_BELOW_1_25X');
if (ltv > 0.75) policyBreaches.push('LTV_EXCEEDS_75_PERCENT');
if (debtYield < 0.085) policyBreaches.push('DEBT_YIELD_BELOW_8_5_PERCENT');

return [{
  json: {
    deal_id: item.deal_id,
    property_type: item.property_type,
    purchase_price: price,
    effective_gross_income: Math.round(effectiveGrossIncome),
    net_operating_income: Math.round(netOperatingIncome),
    cap_rate_pct: (capRate * 100).toFixed(2),
    dscr: parseFloat(dscr.toFixed(2)),
    ltv_pct: (ltv * 100).toFixed(2),
    debt_yield_pct: (debtYield * 100).toFixed(2),
    policy_breaches: policyBreaches,
    requires_credit_committee_exception: policyBreaches.length > 0
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_Credit_Committee_Exception.json` when `requires_credit_committee_exception` is true.

#### Phase 3: External Property Valuation REST API (API Integration)
* **Task 3.1: RESTful Market Comps Sync**: Call CoreLogic / Real Capital Analytics API (`POST /api/v2/properties/comparables`) with Bearer OAuth2 authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff).

#### Phase 4: Autonomous Underwriting AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.1$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.deal_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **Credit Committee Policy Manual & Loan Sizing Matrices** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "deal_id": { "type": "string" },
    "underwriting_recommendation": {
      "type": "string",
      "enum": ["ISSUE_TERM_SHEET", "REDUCE_LOAN_AMOUNT", "REQUIRE_ADDITIONAL_EQUITY", "DECLINE_OUT_OF_BOX"]
    },
    "maximum_supportable_loan": { "type": "number" },
    "sized_dscr": { "type": "number" },
    "sized_ltv": { "type": "number" },
    "interest_rate_spread_bps": { "type": "number" },
    "credit_committee_covenants": {
      "type": "array",
      "items": { "type": "string" }
    },
    "underwriting_executive_narrative": { "type": "string" }
  },
  "required": [
    "deal_id",
    "underwriting_recommendation",
    "maximum_supportable_loan",
    "sized_dscr",
    "sized_ltv",
    "credit_committee_covenants",
    "underwriting_executive_narrative"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Prime Multi-Family Refinancing (Green-Light Approval)
```bash
curl -X POST "http://localhost:5678/webhook/cre/loan-application" \
  -H "Content-Type: application/json" \
  -d '{
    "deal_id": "CRE-2026-1044",
    "property_type": "MULTIFAMILY",
    "purchase_price": 24000000,
    "gross_potential_rent": 2200000,
    "operating_expenses": 750000,
    "economic_vacancy_rate": 0.05,
    "requested_loan_amount": 16000000,
    "annual_debt_service": 980000
  }'
```
* **Expected Outcome**: Filter passes; JavaScript calculates NOI = $1,340,000, DSCR = 1.37x, LTV = 66.7%; no policy breaches; AI Agent issues term sheet with recommendation `ISSUE_TERM_SHEET`.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 14: CRE UNDERWRITING AGENT - GRADED RUBRIC                                                |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed deals with HTTP 400             | [5 pts]             |
|    - Switch node routing by asset class + Slack deal desk alerting          | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node executing NOI, DSCR, LTV & Debt Yield math | [8 pts]             |
|    - Automated policy covenant breach detection logic                       | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (Credit Committee)      | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific Senior Underwriter system prompt| [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.1)                  | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - Credit Policy & Loan Sizing Matrices Vector Store RAG (threshold >=0.78| [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling committee exception      | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling CoreLogic API with Bearer Auth       | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #cre-dlq                      | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: CoreLogic API credentials must use n8n Credentials or `$env.CORELOGIC_KEY`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Borrower PII Leaks)**: Tax returns or bank account details must not be forwarded to unapproved external endpoints.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

