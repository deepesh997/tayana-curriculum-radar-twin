# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 08: Banking Anti-Money Laundering (AML) & Fraud Investigation Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 07: IoT Anomaly](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_07_Smart_IoT_Facility_Anomaly_Detection_and_Predictive_Maintenance_Agent.md) | **Project 08: Banking AML Agent** | [Project 09: Brand Reputation](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_09_Multi_Channel_Brand_Reputation_and_Crisis_Escalation_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 08: Banking Anti-Money Laundering (AML) & Fraud Investigation Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-08** |
| **Industry Domain** | FinTech, Core Banking, Financial Crime Compliance, OFAC Sanctions & FinCEN SAR |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Core Banking & OFAC REST APIs, Bank Secrecy Act Vector RAG, Slack FIU Alerts |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Global financial institutions face billions in regulatory fines from regulatory bodies (FinCEN, FCA, BaFin) for failing to detect money laundering, illicit narcotics financing, and sanctions evasion. Bank Financial Intelligence Units (FIUs) suffer from critical vulnerabilities:
1. **Structuring & Smurfing Evasion**: Sophisticated criminal networks execute multiple rapid transactions just beneath regulatory reporting thresholds (e.g. $9,850 deposits spaced hours apart) to evade basic transaction rule engines.
2. **False Positive Paralysis**: Traditional rules-based banking software generates massive quantities of false positives, causing compliance backlogs where high-risk transactions remain uninvestigated for weeks.
3. **Complex Sanctions Screening**: Cross-referencing politically exposed persons (PEPs) and Specially Designated Nationals (SDNs) across changing OFAC lists requires high-precision semantic matching.
4. **Disjointed Core Banking Execution**: Freezing suspicious accounts and preparing mandated Suspicious Activity Reports (SAR) requires tedious manual data entry across multiple banking backends.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Banking Anti-Money Laundering (AML) & Fraud Investigation Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of high-value / high-velocity transaction alerts (`POST /webhook/banking-transaction-alert`), schema validation filter, AML risk-tier switch routing (SAR Escalation / Account Freeze vs Nominal Clearance), and urgent compliance alerting.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for structuring pattern detection ($<\$10,000$ cluster detection), velocity run-rate calculations, sub-workflow KYC customer profile lookup (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with the OFAC Sanctions Screening API and Core Banking Account Hold endpoint (`POST /api/v1/accounts/:id/hold`), Bearer token authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the Bank Secrecy Act (BSA) & FinCEN Red Flag Typologies, an **OFAC Screening sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/banking-transaction-alert"] --> FilterVal{"Filter Node<br>Validate Transaction Attributes"}
        FilterVal -- "Invalid Transaction" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Event" --> JSVelocity
    end

    subgraph PreProc ["Phase 2: Structuring & Velocity Calculations (n8n Level 2)"]
        JSVelocity["JavaScript Code Node<br>- Detect Sub-$10,000 Structuring Pattern<br>- Compute Rolling 24-Hour Velocity<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 900"]
        Mem["Window Buffer Memory<br>Session Key: $json.account_id<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON SAR Typology Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolBSA["Tool 1: FinCEN & BSA Typologies Vector RAG<br>Structuring, Layering & Terror Financing Codes"]
        ToolOFAC["Tool 2: OFAC Sanctions Screening Sub-Workflow<br>Execute Workflow Node<br>POST /api/v1/sanctions/check"]
    end

    subgraph Core_Banking ["Phase 5: Core Banking Freeze REST API (API Integration)"]
        BankHold["HTTP Request Node (REST API)<br>POST /api/v1/accounts/:id/hold<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)"]
        SwitchRisk{"Switch Node<br>Risk Score Evaluation"}
        SlackFIU["Slack Urgent Alert to #compliance-fiu-ops<br>Risk Score >= 80: SAR Required + Freeze"]
        AuditQueue["Standard Audit Store<br>Risk Score < 80: Routine Monitoring"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger Chief Compliance Officer Alert"]
    end

    JSVelocity --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolBSA
    AIAgent <-->|Autonomous Tool Call| ToolOFAC
    AIAgent --> SwitchRisk
    SwitchRisk -- "Risk >= 80" --> BankHold
    BankHold --> SlackFIU
    SwitchRisk -- "Risk < 80" --> AuditQueue
    AIAgent -.->|On Failure| ErrTrigger
    BankHold -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Transaction Alert Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/banking-transaction-alert`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `transaction_id`, `account_id`, `origin_country`, `destination_country`, `amount_usd`, `beneficiary_name`, and `timestamp`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "MALFORMED_TRANSACTION_PAYLOAD", "missing_fields": [...] }`.

#### Phase 2: Structuring & Velocity Calculations (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Structuring Detection Logic**: If `amount_usd` falls in the range `[$9,000, $9,999.99]`, flag as `STRUCTURING_SUSPICION`.
  * **Jurisdiction Risk Flagging**: If `origin_country` or `destination_country` belongs to the FATF high-risk grey/black list (e.g. `["IR", "KP", "MM", "SY"]`), set `high_risk_jurisdiction = true`.
  * **Token Budgeting**: Estimate prompt payload length.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous Senior Anti-Money Laundering (AML) Investigator. Your mission is to detect money laundering typologies (Structuring, Layering, Integration) using FinCEN Red Flags retrieved from your BSA Vector tool. Screen foreign beneficiaries against OFAC lists via your Sanctions Sub-Workflow tool. Recommend immediate account freezes and draft Suspicious Activity Report (SAR) narratives. Output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `900`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.account_id}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: BSA & FinCEN Red Flag Vector RAG Tool**:
  * Vector Store containing FinCEN Advisory advisories:
    * Structuring: Sequential deposits between $9,000 and $9,999 intended to evade Currency Transaction Reports (CTR).
    * Layering: Rapid wire transfers between disparate corporate entities with no apparent commercial nexus.
* **Tool 2: OFAC Sanctions Screening Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_ofac_sanctions_registry`
  * Invokes sub-workflow `SUB_OFAC_Sanctions_Checker` with `{ entity_name: string, country_code: string }`.
  * Returns: Match confidence percentage, matching SDN list ID, and sanctions enforcement authority.

#### Phase 5: Core Banking Freeze REST API Synchronization (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `POST`
  * **URL**: `https://core-banking.internal/api/v1/accounts/{{$json.account_id}}/hold`
  * **Authentication**: Header Auth $\rightarrow$ `Authorization: Bearer {{ $secrets.CORE_BANKING_TOKEN }}`
  * **Body**:
    ```json
    {
      "account_id": "{{ $json.account_id }}",
      "hold_type": "REGULATORY_AML_FREEZE",
      "sar_case_id": "SAR-{{ $json.transaction_id }}",
      "primary_typology": "{{ $json.primary_typology }}",
      "authorized_by": "AUTONOMOUS_AML_AGENT"
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.aml_risk_score >= 80` (Trigger Core Banking Hold + Urgent Slack Alert).
  * Output 1: `$json.aml_risk_score < 80` (Route to Standard Compliance Audit Ledger).
* **Slack FIU Alert**:
  * Posts alert to `#compliance-fiu-ops` detailing Account ID, Amount, Detected Typology, OFAC match results, and SAR narrative.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Catches Core Banking endpoint outages and LLM rate limits.
  * Writes unhandled transaction events to `/data/aml_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Banking Alert Payload (Test Input)
```json
{
  "transaction_id": "TXN-2026-991204",
  "account_id": "ACC-CORP-8109",
  "customer_name": "Helios Import Export LLC",
  "origin_country": "US",
  "destination_country": "AE",
  "amount_usd": 9850.00,
  "recent_24h_transaction_count": 5,
  "recent_24h_total_usd": 49250.00,
  "beneficiary_name": "Al-Miraj Commodity Trading",
  "payment_memo": "Consulting and expedited procurement fee for specialized valves",
  "timestamp": "2026-11-04T15:20:00Z"
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`AML_Pattern_Tokenizer`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. Structuring Detection: $9,000 to $9,999.99
const amount = Number(inputData.amount_usd) || 0;
const isStructuringSuspect = (amount >= 9000.00 && amount <= 9999.99);

// 2. High-Velocity Run-Rate Check
const velocityCount = Number(inputData.recent_24h_transaction_count) || 1;
const velocityTotal = Number(inputData.recent_24h_total_usd) || amount;
const isVelocitySpike = (velocityCount >= 3 && velocityTotal >= 30000);

// 3. High Risk Jurisdiction Screening
const highRiskCountries = ["IR", "KP", "MM", "SY", "RU", "CU"];
const isJurisdictionHighRisk = highRiskCountries.includes(inputData.origin_country) || highRiskCountries.includes(inputData.destination_country);

// 4. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    transaction_id: inputData.transaction_id,
    account_id: inputData.account_id,
    customer_name: inputData.customer_name,
    amount_usd: amount,
    beneficiary_name: inputData.beneficiary_name,
    origin_country: inputData.origin_country,
    destination_country: inputData.destination_country,
    is_structuring_suspect: isStructuringSuspect,
    is_velocity_spike: isVelocitySpike,
    is_jurisdiction_high_risk: isJurisdictionHighRisk,
    recent_velocity_summary: `${velocityCount} transactions totaling $${velocityTotal.toFixed(2)} in 24h`,
    payment_memo: inputData.payment_memo,
    estimated_tokens: estimatedTokens,
    tokenized_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "AMLInvestigationResult",
  "type": "object",
  "properties": {
    "account_id": { "type": "string" },
    "transaction_id": { "type": "string" },
    "aml_risk_score": { "type": "integer", "minimum": 0, "maximum": 100 },
    "primary_typology": {
      "type": "string",
      "enum": ["STRUCTURING_SMURFING", "SANCTIONS_EVASION", "SHELL_COMPANY_LAYERING", "NOMINAL_CLEARED"]
    },
    "sar_filing_required": { "type": "boolean" },
    "freeze_account": { "type": "boolean" },
    "identified_red_flags": {
      "type": "array",
      "items": { "type": "string" }
    },
    "investigator_narrative": { "type": "string" },
    "mandated_compliance_steps": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": [
    "account_id",
    "transaction_id",
    "aml_risk_score",
    "primary_typology",
    "sar_filing_required",
    "freeze_account",
    "identified_red_flags",
    "investigator_narrative",
    "mandated_compliance_steps"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/banking-transaction-alert`. Filter ensure `transaction_id`, `account_id`, `amount_usd`, and `beneficiary_name` exist; return `400 Bad Request` if missing.
2. **Implement AML Tokenizer Code Node**: Insert JavaScript Code Node with Section 5.2 logic. Confirm structuring flag (`amount: $9,850`) and velocity aggregation ($5\text{ txns} = \$49,250$).
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 900`), Window Buffer Memory (`Session Key: {{$json.account_id}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with BSA/FinCEN structuring advisories.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_ofac_sanctions_registry` returning mock OFAC SDN search results.
5. **Configure Decision Switch**: Connect Switch node evaluating `$json.aml_risk_score`:
   - Route $\ge 80$ to Core Banking Freeze Node.
   - Route $< 80$ to Compliance Audit Ledger.
6. **Configure Core Banking REST API Node**: Set HTTP Request node to `POST /api/v1/accounts/:id/hold` with Bearer auth and Retry on Fail enabled.
7. **Assemble Slack Alerting**: Post high-risk alert to `#compliance-fiu-ops` with transaction details, SAR narrative, and freeze confirmation.
8. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/aml_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (Classic Structuring Smurfing Pattern)**: Submit payload from Section 5.1 ($9,850, 5th txn in 24h). Agent classifies `STRUCTURING_SMURFING` ($Risk \ge 90$), mandates SAR, freezes account in Core Banking, and alerts FIU.
* **TC-002 (Nominal Payroll Clearance)**: Submit routine domestic $2,500 payroll transfer. Agent outputs `aml_risk_score < 20`, clears transaction, and routes to audit log.
* **TC-003 (Missing Data 400 Error)**: Submit alert missing `account_id` and `amount_usd`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (Core Banking API 429 Retry)**: Simulate HTTP 429 on Core Banking endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate Core Banking API credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch risk routing (5).
* **n8n Level 2 (20 Pts)**: Structuring pattern detection (10), Velocity calculation (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: BSA & FinCEN Vector RAG (10), OFAC Sanctions Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: Core Banking REST POST request with Bearer token (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Missed Deliberate Structuring**: Classifying a $9,850 velocity pattern as `NOMINAL_CLEARED`.
2. **Gate 2: Hardcoded API Secrets**: Plaintext storage of Core Banking authorization tokens on canvas nodes.
3. **Gate 3: Unhandled Pipeline Drop**: High-risk financial crime alert dropped silently on API failure without DLQ logging.
4. **Gate 4: Unverified SAR Narrative**: Submitting a SAR recommendation without citing explicit BSA red flags.

---

*Practical Assessment Specification complete and verified.*

