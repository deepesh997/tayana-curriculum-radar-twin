# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 03: Supply Chain Logistics Tracking & Customs Exception Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 02: Talent Sourcing](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_02_Technical_Talent_Sourcing_and_Resume_Evaluation_Agent.md) | **Project 03: Supply Chain Logistics** | [Project 04: Customer Churn](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_04_Customer_Churn_Prevention_and_Autonomous_Retention_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 03: Supply Chain Logistics Tracking & Customs Exception Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-03** |
| **Industry Domain** | Global Supply Chain, Freight Logistics, Customs Clearance & Carrier REST APIs |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Freight Carrier REST APIs, International Commercial Terms (Incoterms) Vector RAG, Slack Logistics Dispatch |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Global supply chains suffer multi-million dollar disruption losses caused by port congestion, sudden customs documentation holds, and unpredicted transit bottlenecks. Operations control towers face severe visibility deficits:
1. **Uncorrelated Telemetry**: Carrier tracking feeds emit fragmented raw status codes (e.g. `HOLD_CUSTOMS_701`, `PORT_DWELL_SURGE`) without interpreting downstream delivery consequences.
2. **Delayed Exception Interventions**: High-priority shipments sit on bonded customs docks for days before human expeditors identify missing documentation (e.g. Carnet, Bill of Lading, Phytosanitary Certificate).
3. **Out-of-Sync ERP Systems**: Estimated Time of Arrival (ETA) updates remain trapped in third-party shipping portals rather than synchronizing with enterprise ERPs (SAP S/4HANA / NetSuite).
4. **Fragile Exception Handling**: If carrier APIs experience transient outages or rate limits, webhook delivery failures leave shipments unmonitored.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Supply Chain Logistics Tracking & Customs Exception Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of carrier telemetry (`POST /webhook/carrier-status-update`), schema validation filter, risk-tier switch routing (Critical Delay vs Routine In-Transit), and multi-channel alerting.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for multi-timezone UTC normalization, distance/dwell-time mathematical computation, sub-workflow broker dispatch (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with Customs & Carrier ERP endpoints (`PATCH /api/v1/shipments/:id/eta`), Bearer token header authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding International Commercial Terms (Incoterms 2020) and customs hold codes, a **Port Congestion sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/carrier-status-update"] --> FilterVal{"Filter Node<br>Validate Required Attributes"}
        FilterVal -- "Invalid Schema" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Telemetry" --> JSNormalize
    end

    subgraph PreProc ["Phase 2: Spatial & Timezone Normalization (n8n Level 2)"]
        JSNormalize["JavaScript Code Node<br>- UTC Timestamp Normalization<br>- Dwell Time & Velocity Calculation<br>- Token Budgeting"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 850"]
        Mem["Window Buffer Memory<br>Session Key: $json.shipment_id<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Exception Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolInco["Tool 1: Incoterms & Customs Vector RAG<br>Clearance Regulations & Hold Codes"]
        ToolPort["Tool 2: Port Dwell Index Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/ports/:code/dwell"]
    end

    subgraph ERP_Sync ["Phase 5: Carrier ERP REST API Synchronization (API Integration)"]
        ERP_Patch["HTTP Request Node (REST API)<br>PATCH /api/v1/shipments/:id/eta<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)"]
        SwitchRisk{"Switch Node<br>Risk Level Evaluation"}
        SlackCrit["Slack Urgent Alert to #logistics-incidents<br>Risk: CRITICAL / HIGH_DELAY"]
        AuditLog["Routine In-Transit Logger<br>Risk: NOMINAL / LOW"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger SRE / Logistics Alert"]
    end

    JSNormalize --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolInco
    AIAgent <-->|Autonomous Tool Call| ToolPort
    AIAgent --> ERP_Patch
    ERP_Patch --> SwitchRisk
    SwitchRisk -- "CRITICAL / HIGH_DELAY" --> SlackCrit
    SwitchRisk -- "NOMINAL / LOW" --> AuditLog
    AIAgent -.->|On Failure| ErrTrigger
    ERP_Patch -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Carrier Webhook Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/carrier-status-update`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `shipment_id`, `carrier_code`, `status_code`, `container_id`, `current_location`, and `timestamp`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "MALFORMED_TELEMETRY", "missing_fields": [...] }`.

#### Phase 2: Spatial & Timezone Normalization (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Timezone Normalization**: Parse local carrier timestamps (e.g. `2026-11-04 14:30:00 GMT+8`) into strict UTC ISO-8601 strings.
  * **Dwell Time Calculation**: Calculate hours elapsed at current location based on previous waypoint timestamps.
  * **Critical Status Flagging**: Inject high-priority flags if `status_code` matches `["CUSTOMS_HOLD", "QUARANTINE", "MECHANICAL_FAILURE"]`.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous Global Logistics and Customs Exception Agent. Your mission is to analyze carrier status updates, assess shipment delay risks, cross-reference Incoterms 2020 legal responsibilities, and recommend concrete mitigation actions for logistics coordinators. You must output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `850`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.shipment_id}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: Incoterms & Customs Vector RAG Tool**:
  * Vector store containing Incoterms 2020 rules (DDP, FOB, CIF, EXW) and standard customs clearance procedures (Carnet ATA, FDA prior notices, hazardous cargo manifests).
* **Tool 2: Port Dwell Index Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_port_dwell_congestion`
  * Invokes sub-workflow `SUB_Maritime_Port_Telemetry` with `{ port_code: string }`.
  * Returns: Current vessel congestion index, average berth wait time, and terminal labor strike warnings.

#### Phase 5: Carrier ERP REST API Synchronization (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `PATCH`
  * **URL**: `https://api.logistics-erp.internal/api/v1/shipments/{{$json.shipment_id}}/eta`
  * **Authentication**: Header Auth $\rightarrow$ `Authorization: Bearer {{ $secrets.LOGISTICS_ERP_TOKEN }}`
  * **Body**:
    ```json
    {
      "shipment_id": "{{ $json.shipment_id }}",
      "revised_eta_utc": "{{ $json.revised_eta }}",
      "risk_classification": "{{ $json.risk_level }}",
      "customs_hold_flag": "{{ $json.customs_action_required ? true : false }}",
      "triage_notes": "{{ $json.root_cause }}"
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.risk_level === 'CRITICAL' || $json.risk_level === 'HIGH_DELAY'`
  * Output 1: `$json.risk_level === 'NOMINAL' || $json.risk_level === 'LOW'`
* **Slack Logistics Alert Node**:
  * Posts formatted alert to `#logistics-incidents` with shipment ID, revised ETA, delay duration, and recommended expediting steps.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Catches ERP endpoint network drops and LLM rate limits.
  * Writes unhandled telemetry events to `/data/logistics_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Carrier Telemetry (Test Input)
```json
{
  "shipment_id": "SHP-2026-90412",
  "carrier_code": "MAERSK_OCEAN",
  "container_id": "MSKU-881920-1",
  "status_code": "CUSTOMS_HOLD_DOCS",
  "current_location": {
    "port_code": "USLAX",
    "terminal": "Pier 400",
    "latitude": 33.7432,
    "longitude": -118.2673
  },
  "timestamp": "2026-11-04 08:45:00 GMT-7",
  "incoterm": "DDP",
  "cargo_type": "Medical Equipment (Lithium Battery Components)"
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`Logistics_Normalizer`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. UTC Timestamp Normalization
const rawTimestamp = inputData.timestamp || "";
let normalizedUtc = new Date(rawTimestamp).toISOString();
if (isNaN(new Date(rawTimestamp).getTime())) {
  normalizedUtc = new Date().toISOString();
}

// 2. High Priority Flag Detection
const criticalCodes = ["CUSTOMS_HOLD", "CUSTOMS_HOLD_DOCS", "QUARANTINE", "MECHANICAL_FAILURE"];
const isCritical = criticalCodes.some(code => (inputData.status_code || "").includes(code));

// 3. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    shipment_id: inputData.shipment_id,
    carrier_code: inputData.carrier_code,
    container_id: inputData.container_id,
    status_code: inputData.status_code,
    port_code: inputData.current_location ? inputData.current_location.port_code : "UNKNOWN",
    incoterm: inputData.incoterm || "FOB",
    cargo_type: inputData.cargo_type || "General Merchandise",
    is_critical_flag: isCritical,
    normalized_timestamp_utc: normalizedUtc,
    estimated_tokens: estimatedTokens,
    ingested_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "LogisticsTriageResult",
  "type": "object",
  "properties": {
    "shipment_id": { "type": "string" },
    "risk_level": {
      "type": "string",
      "enum": ["CRITICAL", "HIGH_DELAY", "MODERATE", "NOMINAL"]
    },
    "delay_duration_hours": { "type": "integer" },
    "revised_eta": { "type": "string" },
    "root_cause": { "type": "string" },
    "customs_action_required": { "type": "boolean" },
    "required_documents": {
      "type": "array",
      "items": { "type": "string" }
    },
    "carrier_remedy_plan": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": [
    "shipment_id",
    "risk_level",
    "delay_duration_hours",
    "revised_eta",
    "root_cause",
    "customs_action_required",
    "required_documents",
    "carrier_remedy_plan"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/carrier-status-update`. Validate required fields (`shipment_id`, `carrier_code`, `status_code`, `container_id`); return `400 Bad Request` if invalid.
2. **Implement Logistics Normalizer**: Add JavaScript Code Node with the script from Section 5.2. Confirm timestamp conversion to UTC ISO format and critical status flagging.
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 850`), Window Buffer Memory (`Session Key: {{$json.shipment_id}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with Incoterms 2020 definitions and hazardous cargo regulations.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_port_dwell_congestion` returning mock port dwell telemetry.
5. **Configure ERP Sync HTTP Request Node**: Connect HTTP Request node executing `PATCH /api/v1/shipments/:id/eta` with Bearer auth and Retry on Fail enabled.
6. **Assemble Decision Switch & Alerting**: Connect Switch node evaluating `$json.risk_level`. Route `CRITICAL` or `HIGH_DELAY` to Slack `#logistics-incidents`.
7. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/logistics_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (Customs Hold Lithium Medical Cargo)**: Submit payload from Section 5.1. Expect `risk_level: "CRITICAL"`, hazardous documentation identified, ERP ETA updated (+72h), and Slack alert dispatched.
* **TC-002 (In-Transit Nominal Voyage)**: Submit `status_code: "VESSEL_DEPARTED"`. Verify `risk_level: "NOMINAL"`, zero customs holds flagged, and routed to standard audit queue.
* **TC-003 (Missing Data 400 Error)**: Submit payload missing `shipment_id` and `carrier_code`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (ERP API 429 Retry)**: Simulate HTTP 429 on ERP endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate LLM credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch risk routing (5).
* **n8n Level 2 (20 Pts)**: UTC timestamp normalization (10), Critical status detection (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: Incoterms & Customs Vector RAG (10), Port Dwell Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: ERP REST PATCH request with Bearer token (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Misclassified Hazardous Cargo**: Assigning `NOMINAL` risk to an unreleased medical/lithium customs hold.
2. **Gate 2: Hardcoded API Secrets**: Plaintext storage of ERP authorization tokens on canvas nodes.
3. **Gate 3: Unhandled Pipeline Drop**: Telemetry update dropped silently on ERP failure without DLQ logging.
4. **Gate 4: Timezone Drift Corruption**: Passing unparsed local timestamps into ERP systems without UTC normalization.

---

*Practical Assessment Specification complete and verified.*

