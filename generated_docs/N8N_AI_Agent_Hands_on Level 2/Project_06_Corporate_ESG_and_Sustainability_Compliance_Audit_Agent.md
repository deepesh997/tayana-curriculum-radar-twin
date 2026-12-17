# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 06: Corporate ESG & Sustainability Compliance Audit Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 05: Competitor Pricing](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_05_E_Commerce_Competitor_Price_Intelligence_and_Dynamic_Re_Pricing_Agent.md) | **Project 06: ESG Compliance Agent** | [Project 07: IoT Anomaly Detection](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_07_Smart_IoT_Facility_Anomaly_Detection_and_Predictive_Maintenance_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 06: Corporate ESG & Sustainability Compliance Audit Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-06** |
| **Industry Domain** | Enterprise Sustainability, ESG Auditing, EU CSRD / SEC Disclosures & Carbon Accounting REST APIs |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Carbon Accounting REST API, GHG Protocol / CSRD Vector RAG, Slack ESG Dispatches |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Multinational enterprises are subject to stringent environmental disclosure regulations, including the European Union's **Corporate Sustainability Reporting Directive (CSRD)** and SEC climate mandates. Corporate sustainability teams face severe operational bottlenecks:
1. **Unstandardized Supplier Disclosures**: Tier-1 and Tier-2 suppliers submit carbon footprints, energy bills, and water usage in inconsistent metrics (kWh vs MWh, metric tons vs short tons, mixed gas conversions).
2. **Greenwashing & Reporting Fraud**: Self-reported emissions data frequently omit critical Scope 3 supply chain emissions, exposing enterprises to regulatory fines and public scrutiny.
3. **Complex Regulatory Standards**: Auditing disclosures against changing GHG Protocol standards, CBAM (Carbon Border Adjustment Mechanism), and local environmental laws requires deep legal analysis.
4. **Carbon Ledger Disconnect**: Audit results remain siloed in email attachments rather than syncing into enterprise carbon accounting platforms (Watershed / Persefoni / SAP Sustainability Control Tower).

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Corporate ESG & Sustainability Compliance Audit Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of supplier disclosures (`POST /webhook/supplier-esg-submission`), schema validation filter, audit compliance switch routing (Non-Compliant / High Emissions Alert vs Audit Passed), and automated stakeholder reporting.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for mathematical Scope 1, Scope 2, and Scope 3 greenhouse gas carbon equivalent ($\text{tCO}_2\text{e}$) conversion, carbon intensity calculation per dollar of revenue, sub-workflow supplier registry checks (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with the Enterprise Carbon Accounting Platform (`POST /api/v1/carbon/emissions`), Bearer token authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding GHG Protocol Corporate Standards and EU CSRD guidelines, a **Regional Grid Emission Factor sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/supplier-esg-submission"] --> FilterVal{"Filter Node<br>Validate Disclosure Schema"}
        FilterVal -- "Invalid Submission" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Disclosure" --> JSEmissions
    end

    subgraph PreProc ["Phase 2: Carbon Footprint Calculations (n8n Level 2)"]
        JSEmissions["JavaScript Code Node<br>- Convert MWh/Fuel to tCO2e (Scope 1/2)<br>- Compute Carbon Intensity Ratio<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 900"]
        Mem["Window Buffer Memory<br>Session Key: $json.supplier_id<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON ESG Audit Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolCSRD["Tool 1: GHG Protocol & CSRD Vector RAG<br>Standard Emission Factors & Legal Caps"]
        ToolGrid["Tool 2: Regional Grid Emissions Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/grid/intensity"]
    end

    subgraph Carbon_Sync ["Phase 5: Carbon Platform REST API Sync (API Integration)"]
        CarbonPost["HTTP Request Node (REST API)<br>POST /api/v1/carbon/emissions<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)"]
        SwitchStatus{"Switch Node<br>Compliance Status Evaluation"}
        SlackAudit["Slack Alert to #esg-compliance-watch<br>Status: NON_COMPLIANT / AUDIT_FAILED"]
        PassQueue["Compliance Approved Store<br>Status: COMPLIANT_PASSED"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger ESG Auditor Notification"]
    end

    JSEmissions --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolCSRD
    AIAgent <-->|Autonomous Tool Call| ToolGrid
    AIAgent --> CarbonPost
    CarbonPost --> SwitchStatus
    SwitchStatus -- "NON_COMPLIANT" --> SlackAudit
    SwitchStatus -- "COMPLIANT_PASSED" --> PassQueue
    AIAgent -.->|On Failure| ErrTrigger
    CarbonPost -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Disclosure Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/supplier-esg-submission`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `supplier_id`, `company_name`, `reporting_year`, `annual_revenue_usd`, `facility_country`, `fuel_consumed_liters`, and `electricity_mwh`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "INVALID_ESG_SUBMISSION", "missing_fields": [...] }`.

#### Phase 2: Carbon Footprint & Intensity Mathematics (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Scope 1 Calculation**: `Scope 1 (tCO2e) = fuel_consumed_liters * 0.00268` (Standard diesel/petrol emission factor).
  * **Scope 2 Calculation**: `Scope 2 (tCO2e) = electricity_mwh * regional_grid_factor` (Default: 0.42 tCO2e/MWh if unverified).
  * **Carbon Intensity Ratio**: Compute `Intensity = (Scope 1 + Scope 2) / (annual_revenue_usd / 1,000,000)` ($\text{tCO}_2\text{e}\text{ per million USD revenue}$).
  * **Token Budgeting**: Estimate prompt payload length.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous Corporate ESG and Sustainability Auditor. Your mission is to evaluate supplier carbon disclosures against GHG Protocol standards and EU CSRD guidelines retrieved via your Vector RAG tool. Verify local grid emission factors using your Grid Sub-Workflow tool. Detect anomalies, flag greenwashing omissions, and output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `900`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.supplier_id}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: GHG Protocol & CSRD Vector RAG Tool**:
  * Vector Store containing:
    * CSRD Scope 1 & 2 reporting thresholds and mandatory Scope 3 supply chain disclosure triggers.
    * Industry carbon intensity benchmarks (e.g. Heavy Manufacturing: $< 150 \text{ tCO}_2\text{e}/\text{M\$}$, Tech/Software: $< 10 \text{ tCO}_2\text{e}/\text{M\$}$).
* **Tool 2: Regional Grid Emission Factor Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_regional_grid_intensity`
  * Invokes sub-workflow `SUB_Grid_Emission_Lookup` with `{ country_code: string }`.
  * Returns: Official national grid carbon intensity factor (e.g., Germany: `0.38 tCO2e/MWh`, France: `0.06 tCO2e/MWh`).

#### Phase 5: Carbon Platform REST API Synchronization (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `POST`
  * **URL**: `https://api.carbon-ledger.internal/api/v1/carbon/emissions`
  * **Authentication**: Header Auth $\rightarrow$ `Authorization: Bearer {{ $secrets.CARBON_LEDGER_TOKEN }}`
  * **Body**:
    ```json
    {
      "supplier_id": "{{ $json.supplier_id }}",
      "reporting_year": "{{ $json.reporting_year }}",
      "scope_1_tco2e": "{{ $json.scope_1_tco2e }}",
      "scope_2_tco2e": "{{ $json.scope_2_tco2e }}",
      "total_emissions_tco2e": "{{ $json.total_emissions_tco2e }}",
      "compliance_status": "{{ $json.compliance_status }}",
      "audit_notes": "{{ $json.audit_summary }}"
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.compliance_status === 'NON_COMPLIANT' || $json.compliance_status === 'AUDIT_FAILED'`
  * Output 1: `$json.compliance_status === 'COMPLIANT_PASSED'`
* **Slack ESG Alert Node**:
  * Posts alert to `#esg-compliance-watch` with supplier ID, company name, excessive carbon intensity, identified omissions, and mandated remediation actions.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Traps Carbon Ledger API timeouts or LLM rate limits.
  * Writes unhandled audit records to `/data/esg_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound ESG Disclosure Payload (Test Input)
```json
{
  "supplier_id": "SUP-CORP-9921",
  "company_name": "Valence Heavy Foundry Ltd",
  "reporting_year": 2026,
  "annual_revenue_usd": 12000000,
  "facility_country": "DE",
  "fuel_consumed_liters": 850000,
  "electricity_mwh": 14200,
  "self_reported_scope_3_tco2e": 0,
  "primary_contact_email": "sustainability@valence-foundry.de"
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`Carbon_Footprint_Calculator`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. Calculate Scope 1 (Diesel / Gas fuel liters to tCO2e)
const fuelLiters = Number(inputData.fuel_consumed_liters) || 0;
const scope1_tco2e = Number((fuelLiters * 0.00268).toFixed(2));

// 2. Default Scope 2 (Pending exact grid factor lookup in Agent)
const electricityMwh = Number(inputData.electricity_mwh) || 0;
const defaultScope2 = Number((electricityMwh * 0.42).toFixed(2));

// 3. Carbon Intensity Ratio per Million USD Revenue
const revenueMillions = (Number(inputData.annual_revenue_usd) || 1000000) / 1000000;
const estimatedTotal = scope1_tco2e + defaultScope2;
const intensityRatio = Number((estimatedTotal / revenueMillions).toFixed(1));

// 4. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    supplier_id: inputData.supplier_id,
    company_name: inputData.company_name,
    reporting_year: inputData.reporting_year,
    facility_country: inputData.facility_country || "GLOBAL",
    annual_revenue_usd: inputData.annual_revenue_usd,
    calculated_scope_1_tco2e: scope1_tco2e,
    estimated_scope_2_tco2e: defaultScope2,
    carbon_intensity_ratio: intensityRatio,
    self_reported_scope_3: inputData.self_reported_scope_3_tco2e,
    estimated_tokens: estimatedTokens,
    calculated_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "ESGAuditResult",
  "type": "object",
  "properties": {
    "supplier_id": { "type": "string" },
    "company_name": { "type": "string" },
    "compliance_status": {
      "type": "string",
      "enum": ["COMPLIANT_PASSED", "NON_COMPLIANT", "AUDIT_FAILED"]
    },
    "verified_scope_1_tco2e": { "type": "number" },
    "verified_scope_2_tco2e": { "type": "number" },
    "total_emissions_tco2e": { "type": "number" },
    "carbon_intensity_ratio": { "type": "number" },
    "greenwashing_risk_flags": {
      "type": "array",
      "items": { "type": "string" }
    },
    "audit_findings": { "type": "string" },
    "mandated_corrective_actions": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": [
    "supplier_id",
    "company_name",
    "compliance_status",
    "verified_scope_1_tco2e",
    "verified_scope_2_tco2e",
    "total_emissions_tco2e",
    "carbon_intensity_ratio",
    "greenwashing_risk_flags",
    "audit_findings",
    "mandated_corrective_actions"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/supplier-esg-submission`. Filter ensure `supplier_id`, `reporting_year`, `fuel_consumed_liters`, and `electricity_mwh` exist; reject with `400 Bad Request` if missing.
2. **Implement Carbon Footprint Code Node**: Insert JavaScript Code Node with Section 5.2 logic. Confirm Scope 1 ($850,000 \times 0.00268 = 2,278\text{ tCO}_2\text{e}$) and intensity ratio calculations.
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 900`), Window Buffer Memory (`Session Key: {{$json.supplier_id}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with GHG Protocol standards and CSRD disclosure mandates.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_regional_grid_intensity` returning verified country grid factors.
5. **Configure Carbon Ledger REST API Node**: Set HTTP Request node to `POST /api/v1/carbon/emissions` with Bearer auth and Retry on Fail enabled.
6. **Assemble Decision Switch & Alerting**: Connect Switch node evaluating `$json.compliance_status`. Route `NON_COMPLIANT` or `AUDIT_FAILED` to Slack `#esg-compliance-watch`.
7. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/esg_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (Heavy Industrial Non-Compliant Scope 3 Omission)**: Submit payload from Section 5.1. Agent identifies missing Scope 3 in heavy foundry operations; sets `compliance_status: "NON_COMPLIANT"`, logs to Carbon Ledger, and dispatches Slack alert.
* **TC-002 (Clean Energy Compliant Supplier)**: Submit low-emissions supplier with renewable certificates. Agent sets `compliance_status: "COMPLIANT_PASSED"`; routes to approved ledger.
* **TC-003 (Missing Data 400 Error)**: Submit disclosure missing `electricity_mwh` and `supplier_id`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (Carbon Ledger 429 Retry)**: Simulate HTTP 429 on Carbon Ledger API; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate LLM credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch compliance routing (5).
* **n8n Level 2 (20 Pts)**: Scope 1/2 conversion math (10), Carbon intensity ratio logic (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: GHG Protocol Vector RAG (10), Regional Grid Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: Carbon Ledger REST POST request with Bearer token (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Greenwashing Failure**: Approving a heavy industrial supplier reporting zero Scope 3 emissions.
2. **Gate 2: Hardcoded API Secrets**: Plaintext storage of Carbon Ledger tokens on canvas nodes.
3. **Gate 3: Mathematical Unit Inversion**: Multiplying fuel liters by wrong metric conversion factors.
4. **Gate 4: Unhandled Pipeline Drop**: Disclosure dropped silently on API failure without DLQ logging.

---

*Practical Assessment Specification complete and verified.*

