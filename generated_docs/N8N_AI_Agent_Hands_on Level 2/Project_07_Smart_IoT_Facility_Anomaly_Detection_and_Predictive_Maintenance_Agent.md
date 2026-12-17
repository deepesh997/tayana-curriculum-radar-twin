# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 07: Smart IoT Facility Anomaly Detection & Predictive Maintenance Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 06: ESG Compliance](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_06_Corporate_ESG_and_Sustainability_Compliance_Audit_Agent.md) | **Project 07: IoT Anomaly Detection** | [Project 08: Banking AML Agent](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_08_Banking_Anti_Money_Laundering_and_Fraud_Investigation_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 07: Smart IoT Facility Anomaly Detection & Predictive Maintenance Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-07** |
| **Industry Domain** | Industrial IoT, Smart Facility Management, Predictive Maintenance & Jira Service Desk REST APIs |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Jira Service Management REST API, Equipment OEM Manual Vector RAG, Slack Emergency Maintenance Alerts |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Modern commercial facilities, data centers, and advanced manufacturing plants rely on continuous HVAC, chiller, and turbine operations. Traditional facility management faces severe maintenance vulnerabilities:
1. **Unplanned Downtime Catastrophes**: Chiller compressor bearing seizures or pump cavitation failures cause millions in production halt or data center thermal shutdowns before scheduled quarterly inspections detect wear.
2. **Alert Fatigue from Raw Telemetry**: IoT vibration, thermal, and amperage sensors generate thousands of raw threshold alerts per hour, overwhelming on-site technician teams with false positives.
3. **Manual Work Order Delays**: When a genuine thermal anomaly occurs, technicians spend hours searching paper OEM manuals and checking spare parts stores before dispatching a work order.
4. **Maintenance Ticketing Disconnect**: Anomaly detections in telemetry streams fail to generate structured work orders in enterprise Computerized Maintenance Management Systems (CMMS / Jira Service Management).

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Smart IoT Facility Anomaly Detection & Predictive Maintenance Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook/MQTT ingestion of IoT telemetry streams (`POST /webhook/iot-sensor-stream`), schema validation filter, anomaly-severity switch routing (Critical Anomaly vs Nominal Telemetry), and immediate on-call dispatch.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for statistical Z-score anomaly computation across vibration and temperature metrics, moving average trend analysis, sub-workflow spare parts inventory verification (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with Jira Service Management / Enterprise CMMS (`POST /rest/api/3/issue`), Bearer/Basic token authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding OEM Equipment Operation & Maintenance Manuals, a **Historical Work Order sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook / MQTT Trigger<br>POST /webhook/iot-sensor-stream"] --> FilterVal{"Filter Node<br>Validate Telemetry Attributes"}
        FilterVal -- "Invalid Telemetry" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Sensor Stream" --> JSStats
    end

    subgraph PreProc ["Phase 2: Z-Score & Trend Mathematics (n8n Level 2)"]
        JSStats["JavaScript Code Node<br>- Compute Vibration & Temp Z-Score<br>- Flag Moving Average Spikes<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 850"]
        Mem["Window Buffer Memory<br>Session Key: $json.asset_id<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Maintenance Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolOEM["Tool 1: OEM Equipment Manual Vector RAG<br>Vibration Thresholds & Bearing Failure Modes"]
        ToolParts["Tool 2: Spare Parts Inventory Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/inventory/parts"]
    end

    subgraph Jira_Sync ["Phase 5: Jira Service Desk REST API Sync (API Integration)"]
        JiraPost["HTTP Request Node (REST API)<br>POST /rest/api/3/issue<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)"]
        SwitchSev{"Switch Node<br>Severity Evaluation"}
        SlackCrit["Slack Alert to #facility-critical-ops<br>Severity: CRITICAL / HIGH"]
        AuditLog["Routine Telemetry Database Append<br>Severity: NOMINAL / LOW"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger Plant Manager Alert"]
    end

    JSStats --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolOEM
    AIAgent <-->|Autonomous Tool Call| ToolParts
    AIAgent --> JiraPost
    JiraPost --> SwitchSev
    SwitchSev -- "CRITICAL / HIGH" --> SlackCrit
    SwitchSev -- "NOMINAL / LOW" --> AuditLog
    AIAgent -.->|On Failure| ErrTrigger
    JiraPost -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Sensor Stream Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/iot-sensor-stream`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `asset_id`, `facility_zone`, `temperature_c`, `vibration_rms_mms`, `amperage_draw`, and `timestamp`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "INVALID_SENSOR_TELEMETRY", "missing_fields": [...] }`.

#### Phase 2: Statistical Z-Score Anomaly Engine (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Z-Score Calculation**: Compute standard deviation deviation against baseline equipment parameters:
    * Baseline Temperature: $\mu = 45^\circ\text{C}, \sigma = 5^\circ\text{C}$.
    * Baseline Vibration RMS: $\mu = 2.5\text{ mm/s}, \sigma = 0.5\text{ mm/s}$.
    * $Z_{\text{temp}} = (\text{temperature\_c} - 45) / 5$
    * $Z_{\text{vib}} = (\text{vibration\_rms\_mms} - 2.5) / 0.5$
  * **Anomaly Flagging**: If $Z_{\text{temp}} \ge 3.0$ or $Z_{\text{vib}} \ge 3.0$, flag as `STATISTICAL_OUTLIER_CRITICAL`.
  * **Token Budgeting**: Estimate prompt payload length.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous Senior Predictive Maintenance Engineer for industrial facility assets. Your mission is to analyze IoT telemetry anomalies, cross-reference equipment failure modes in your OEM Manual Vector tool, verify spare parts availability via your Inventory Sub-Workflow tool, and assemble an actionable emergency maintenance work order. Output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `850`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.asset_id}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: OEM Manual & Failure Mode Vector RAG Tool**:
  * Vector Store containing industrial equipment guidelines (Centrifugal Chillers, High-Volume Compressors, Condenser Pumps):
    * High vibration ($> 4.5\text{ mm/s}$) + High Temp ($> 65^\circ\text{C}$): Imminent sleeve bearing seizure or mechanical shaft misalignment.
    * High Amperage + Low Flow: Impeller blockage or discharge valve restriction.
* **Tool 2: Spare Parts Inventory Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_facility_spare_parts`
  * Invokes sub-workflow `SUB_Parts_Inventory_Lookup` with `{ part_category: string, asset_model: string }`.
  * Returns: On-hand quantity, warehouse bin location, and reorder lead time.

#### Phase 5: Jira Service Desk REST API Synchronization (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `POST`
  * **URL**: `https://facility-jira.enterprise.internal/rest/api/3/issue`
  * **Authentication**: Header Auth $\rightarrow$ `Authorization: Basic {{ $secrets.JIRA_API_BASIC_AUTH }}`
  * **Body**:
    ```json
    {
      "fields": {
        "project": { "key": "MAINT" },
        "summary": "CRITICAL: Predictive Bearing Failure on {{ $json.asset_id }}",
        "description": "{{ $json.failure_mode_analysis }}\nRecommended Action: {{ $json.recommended_maintenance_action }}\nParts: {{ $json.parts_required.join(', ') }}",
        "issuetype": { "name": "Emergency Maintenance" },
        "priority": { "name": "High" }
      }
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.work_order_priority === 'CRITICAL' || $json.work_order_priority === 'HIGH'`
  * Output 1: `$json.work_order_priority === 'NOMINAL' || $json.work_order_priority === 'LOW'`
* **Slack Emergency Maintenance Alert**:
  * Posts urgent alert to `#facility-critical-ops` with asset ID, zone, anomaly readings, Jira ticket key, and required parts.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Traps Jira API network dropouts and LLM rate limits.
  * Writes unhandled telemetry events to `/data/maintenance_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound IoT Sensor Payload (Test Input)
```json
{
  "asset_id": "CHILLER-CENT-04",
  "asset_model": "Carrier 19XR-400T",
  "facility_zone": "Building B - Central Plant",
  "temperature_c": 74.2,
  "vibration_rms_mms": 6.8,
  "amperage_draw": 182.5,
  "rpm": 3550,
  "timestamp": "2026-11-04T16:30:00Z"
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`IoT_Anomaly_Engine`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. Baseline Parameters for Chiller Assets
const baselineTempMean = 45.0;
const baselineTempStd = 5.0;
const baselineVibMean = 2.5;
const baselineVibStd = 0.5;

// 2. Statistical Z-Score Computation
const temp = Number(inputData.temperature_c) || baselineTempMean;
const vib = Number(inputData.vibration_rms_mms) || baselineVibMean;

const zScoreTemp = Number(((temp - baselineTempMean) / baselineTempStd).toFixed(2));
const zScoreVib = Number(((vib - baselineVibMean) / baselineVibStd).toFixed(2));

// 3. Anomaly Severity Classification
let anomalyStatus = "NOMINAL";
if (zScoreTemp >= 3.0 || zScoreVib >= 3.0) {
  anomalyStatus = "CRITICAL_ANOMALY";
} else if (zScoreTemp >= 2.0 || zScoreVib >= 2.0) {
  anomalyStatus = "WARNING_ELEVATED";
}

// 4. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    asset_id: inputData.asset_id,
    asset_model: inputData.asset_model || "Generic Industrial Chiller",
    facility_zone: inputData.facility_zone,
    temperature_c: temp,
    vibration_rms_mms: vib,
    amperage_draw: inputData.amperage_draw,
    z_score_temp: zScoreTemp,
    z_score_vib: zScoreVib,
    anomaly_status: anomalyStatus,
    timestamp: inputData.timestamp,
    estimated_tokens: estimatedTokens,
    computed_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "PredictiveMaintenanceResult",
  "type": "object",
  "properties": {
    "asset_id": { "type": "string" },
    "anomaly_severity": {
      "type": "string",
      "enum": ["CRITICAL", "HIGH", "MODERATE", "NOMINAL"]
    },
    "failure_mode_analysis": { "type": "string" },
    "root_cause_component": { "type": "string" },
    "estimated_hours_to_failure": { "type": "integer" },
    "recommended_maintenance_action": { "type": "string" },
    "parts_required": {
      "type": "array",
      "items": { "type": "string" }
    },
    "work_order_priority": {
      "type": "string",
      "enum": ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    }
  },
  "required": [
    "asset_id",
    "anomaly_severity",
    "failure_mode_analysis",
    "root_cause_component",
    "estimated_hours_to_failure",
    "recommended_maintenance_action",
    "parts_required",
    "work_order_priority"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/iot-sensor-stream`. Validate required fields (`asset_id`, `temperature_c`, `vibration_rms_mms`); reject invalid telemetry with `400 Bad Request`.
2. **Implement Anomaly Engine Code Node**: Insert JavaScript Code Node with Section 5.2 logic. Confirm Z-scores ($Z_{\text{temp}} = (74.2 - 45)/5 = 5.84, Z_{\text{vib}} = (6.8 - 2.5)/0.5 = 8.60$) triggering `CRITICAL_ANOMALY`.
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 850`), Window Buffer Memory (`Session Key: {{$json.asset_id}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with OEM chiller manuals and bearing failure criteria.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_facility_spare_parts` returning mock warehouse inventory.
5. **Configure Jira REST API Node**: Set HTTP Request node to `POST /rest/api/3/issue` with Basic auth and Retry on Fail enabled.
6. **Assemble Decision Switch & Alerting**: Connect Switch node evaluating `$json.work_order_priority`. Route `CRITICAL` to Slack `#facility-critical-ops`.
7. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/maintenance_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (Critical Compressor Bearing Seizure)**: Submit payload from Section 5.1. Agent diagnoses imminent sleeve bearing failure ($Z > 8.0$), identifies replacement bearing in warehouse bin, creates High-Priority Jira ticket, and alerts Slack.
* **TC-002 (Normal Operational Run)**: Submit $44^\circ\text{C}$ and $2.4\text{ mm/s}$ vibration. Verify $Z < 1.0$, `work_order_priority: "NOMINAL"`, and routed to standard telemetry append log.
* **TC-003 (Missing Data 400 Error)**: Submit payload missing `temperature_c` and `asset_id`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (Jira API 429 Retry)**: Simulate HTTP 429 on Jira endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate LLM credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch severity routing (5).
* **n8n Level 2 (20 Pts)**: Statistical Z-score calculation (10), Severity classification (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: OEM Equipment Vector RAG (10), Spare Parts Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: Jira REST POST request with authentication (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Missed Critical Failure Mode**: Classifying a $74^\circ\text{C}$ / $6.8\text{ mm/s}$ vibration anomaly as `NOMINAL`.
2. **Gate 2: Hardcoded API Secrets**: Plaintext storage of Jira API credentials on canvas nodes.
3. **Gate 3: Unhandled Pipeline Drop**: Telemetry update dropped silently on Jira API failure without DLQ logging.
4. **Gate 4: Hallucinated Spare Part**: Recommending imaginary part numbers not verified via OEM RAG or Inventory tool.

---

*Practical Assessment Specification complete and verified.*

