# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 20: Telecom Network Fault Diagnosis & Autonomous Self-Healing Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 19: EdTech Learning](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_19_EdTech_Autonomous_Curriculum_and_Adaptive_Learning_Agent.md) | **Project 20: Telecom Self-Healing Agent** | [Project 21: Data Privacy](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_21_Autonomous_Data_Sovereignty_and_Privacy_Governance_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 20: Telecom Network Fault Diagnosis & Autonomous Self-Healing Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-20** |
| **Industry Domain** | Telecommunications, 5G Infrastructure, Network Operations Center (NOC) & SD-WAN |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), SNMP/Telemetry Webhooks, Hardware Runbook Vector Store RAG, JS SNR & BGP Flapping Engine, Cisco DNA / Juniper Mist REST API, NOC Diagnostic ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Tier-1 telecommunications carriers manage millions of cell towers, optical switches, and 5G base stations:
1. **Catastrophic Outage Cascades**: A minor fiber degradation or routing flap on an upstream core router triggers alarm storms (10,000+ SNMP traps per minute), obscuring the root cause and delaying repair.
2. **High Mean Time to Repair (MTTR)**: NOC engineers take an average of 3.8 hours to manually parse syslog traces, isolate noisy neighbor optical channels, and cycle hung line cards.
3. **Massive SLA Financial Penalties**: Enterprise leased-line outages exceeding 99.999% ("five nines") availability trigger millions in contractual rebate penalties.
4. **Unnecessary Truck Rolls**: Over 25% of on-site technician field dispatches ("truck rolls", costing $450 each) are triggered by transient software deadlocks that could have been resolved remotely via automated reboot or routing failover.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Telecom Fault Diagnosis & Self-Healing Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of NOC telemetry alarms (`POST /webhook/noc/telemetry-alarm`), schema validation filter checking mandatory fields (`device_id`, `node_ip`, `cell_tower_id`, `alarm_severity`, `optical_snr_db`, `packet_loss_pct`), Switch node routing by severity (`CRITICAL_OUTAGE` vs. `MAJOR_DEGRADATION` vs. `MINOR_WARNING`), and NOC PagerDuty/Slack broadcast.
* **n8n Level 2 Architecture**: Custom JavaScript Code node computing rolling Signal-to-Noise Ratio (SNR) degradation, BGP flapping frequency, identifying topological upstream dependencies, sub-workflow field dispatch invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Software-Defined Network Controllers (e.g., Cisco DNA Spaces / Juniper Mist API `POST /v1/devices/{id}/actions`) with Bearer token authentication, body commands, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **Carrier Network Topology & Hardware Diagnostic Manuals**, a **Self-Healing Network Execution Sub-Workflow tool**, and a strict typed JSON Output Parser emitting root-cause diagnoses and automated remediation commands.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/noc/telemetry-alarm"] --> FilterVal{"Filter Node<br>Validate Alarm Schema"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchSev{"Switch Node<br>Alarm Severity Routing"}
        SwitchSev -- "CRITICAL_OUTAGE" --> SlackNOC["Urgent NOC Broadcast<br>#noc-alarm-board"]
        SwitchSev -- "MAJOR / MINOR" --> JSTelemetryEngine
        SlackNOC --> JSTelemetryEngine
    end

    subgraph PreProc ["Phase 2: SNR & BGP Flap Engine (n8n Level 2)"]
        JSTelemetryEngine["JavaScript Code Node<br>- Compute SNR dB Degradation Delta<br>- Calculate BGP Flapping Frequency<br>- Exclude Transient Spikes"]
    end

    subgraph AgentCore ["Phase 3: Autonomous NOC Diagnostic AI Agent (AI Agent Container)"]
        JSTelemetryEngine --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>Carrier Network Topology & Hardware SOPs<br>(Similarity >= 0.78)"]
        AIAgent <--> HealTool["Sub-Workflow Tool<br>Execute Remote Line-Card Reboot & Traffic Reroute"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict NOC Remediation JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Cisco/Juniper SDN REST API (API Integration)"]
        JSONParser --> RouteAction{"Remediation Decision"}
        RouteAction -- "Remote Heal Safe" --> CiscoAPI["HTTP Request Node<br>Cisco DNA / Juniper Mist REST API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
        RouteAction -- "Hardware Fault" --> SubTruckRoll["Execute Workflow Node<br>Dispatch Field Technician"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#noc-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/noc/telemetry-alarm` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `device_id`, `node_ip`, `cell_tower_id`, `alarm_severity`, and `optical_snr_db`. Reject malformed alarms with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by severity: Output 0 (`CRITICAL_OUTAGE`), Output 1 (`MAJOR_DEGRADATION`), Output 2 (`MINOR_WARNING`).
* **Task 1.4: Notification**: Post priority card to Slack `#noc-alarm-board` for critical alarms.

#### Phase 2: Signal Quality & BGP Flap Engine (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Compute telemetry degradation and determine whether remote self-healing is safe:

```javascript
// n8n Level 2 Code Node: Telecom SNR & Telemetry Analysis Engine
const item = $input.first().json;

const snrDb = parseFloat(item.optical_snr_db) || 0; // Normal is >= 25 dB
const packetLoss = parseFloat(item.packet_loss_pct) || 0;
const flapCount = parseInt(item.bgp_flap_count_1h) || 0;
const cpuUtilization = parseFloat(item.cpu_utilization_pct) || 0;

// Telemetry thresholds
const isOpticalDegradation = snrDb < 18.0;
const isSevereFlapping = flapCount > 10;
const isCpuExhaustion = cpuUtilization > 92.0;

// Candidate self-healing classification
let preliminaryAction = 'MONITOR';
let isSelfHealable = false;

if (isCpuExhaustion && flapCount < 3) {
  preliminaryAction = 'SOFT_RESTART_ROUTING_DAEMON';
  isSelfHealable = true;
} else if (isOpticalDegradation) {
  preliminaryAction = 'REROUTE_OPTICAL_LAMBDA_CHANNEL';
  isSelfHealable = true;
} else if (isSevereFlapping && snrDb >= 25.0) {
  preliminaryAction = 'DAMPEN_BGP_PEER';
  isSelfHealable = true;
} else if (snrDb <= 0.0) {
  preliminaryAction = 'DISPATCH_FIBER_CUT_CREW';
  isSelfHealable = false;
}

return [{
  json: {
    device_id: item.device_id,
    cell_tower_id: item.cell_tower_id,
    node_ip: item.node_ip,
    current_snr_db: snrDb,
    packet_loss_pct: packetLoss,
    preliminary_action: preliminaryAction,
    is_self_healable: isSelfHealable,
    requires_truck_roll: !isSelfHealable && item.alarm_severity === 'CRITICAL_OUTAGE'
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_Dispatch_Field_Technician.json` when `requires_truck_roll` is true.

#### Phase 3: SDN Controller REST API Integration (API Integration)
* **Task 3.1: RESTful Remediation Command**: Call Cisco DNA / Juniper Mist API (`POST /v1/devices/{id}/actions`) with Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff).

#### Phase 4: Autonomous NOC Diagnostic AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.1$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.device_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **Carrier Network Topology, Hardware Diagnostic Manuals & Fiber Cut SOPs** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "device_id": { "type": "string" },
    "root_cause_diagnosis": { "type": "string" },
    "severity_classification": {
      "type": "string",
      "enum": ["RESOLVED_AUTONOMOUSLY", "TRANSIENT_SPIKE_SUPPRESSED", "ESCALATED_FIELD_CREW_DISPATCHED"]
    },
    "self_healing_action_taken": { "type": "string" },
    "impacted_subscriber_estimate": { "type": "number" },
    "mitigation_runbook_reference": { "type": "string" },
    "noc_engineering_log": { "type": "string" }
  },
  "required": [
    "device_id",
    "root_cause_diagnosis",
    "severity_classification",
    "self_healing_action_taken",
    "mitigation_runbook_reference",
    "noc_engineering_log"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Base Station Software Hang (Automated Remote Soft-Restart)
```bash
curl -X POST "http://localhost:5678/webhook/noc/telemetry-alarm" \
  -H "Content-Type: application/json" \
  -d '{
    "device_id": "RTR-CORE-CHI-04",
    "node_ip": "172.24.101.12",
    "cell_tower_id": "TOWER-5G-8819",
    "alarm_severity": "CRITICAL_OUTAGE",
    "optical_snr_db": 28.5,
    "packet_loss_pct": 82.0,
    "bgp_flap_count_1h": 1,
    "cpu_utilization_pct": 98.4
  }'
```
* **Expected Outcome**: Filter passes; JavaScript detects CPU exhaustion with normal SNR; AI Agent consults Core Router Runbook; verifies no physical fiber break; executes remote daemon restart via Cisco API; recovers traffic within 45 seconds.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 20: TELECOM SELF-HEALING AGENT - GRADED RUBRIC                                            |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed alarms with HTTP 400            | [5 pts]             |
|    - Switch node routing by severity + Slack NOC broadcast                  | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node calculating SNR delta & BGP flap frequency | [8 pts]             |
|    - Self-healing eligibility & truck-roll gating logic                     | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (Field Dispatch)        | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific NOC Principal Engineer prompt   | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.1)                  | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - Network Topology & Hardware Diagnostic Runbooks Vector RAG (>= 0.78)   | [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling SDN remediation           | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling Cisco/Juniper API with Bearer Auth   | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #noc-dlq                      | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: SDN controller tokens must use n8n Credentials or `$env.CISCO_DNA_KEY`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Accidental Blackhole Routing)**: The agent must never flap BGP neighbor relationships without verified runbook authorization.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

