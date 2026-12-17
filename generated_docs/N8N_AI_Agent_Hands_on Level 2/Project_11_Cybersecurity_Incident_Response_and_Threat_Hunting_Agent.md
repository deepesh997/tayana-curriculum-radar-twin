# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 11: Cybersecurity Incident Response & Autonomous Threat Hunting Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 10: Capstone IT KB](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_10_Capstone_Autonomous_IT_Knowledge_Base_Synthesizer_and_Self_Updating_Agent.md) | **Project 11: SecOps Threat Hunting Agent** | [Project 12: Legal Review](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_12_Autonomous_Legal_Contract_Review_and_Risk_Remediation_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 11: Cybersecurity Incident Response & Autonomous Threat Hunting Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-11** |
| **Industry Domain** | Cybersecurity, Security Operations Center (SOC), SOAR & Threat Intelligence |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), SIEM Webhooks, AbuseIPDB / VirusTotal REST API, MITRE ATT&CK Vector RAG, JavaScript Regex IoC Extractor, Firewall Sub-Workflow, Slack Alerting, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Modern enterprise Security Operations Centers (SOCs) are overwhelmed by alert fatigue:
1. **Severe Alert Fatigue & False Positives**: Tier-1 SOC analysts receive thousands of raw alerts daily from EDRs (CrowdStrike, Defender) and SIEMs (Splunk, Elastic). Over 85% are benign false positives, causing cognitive exhaustion and delayed detection of genuine intrusions.
2. **Slow Mean Time to Remediate (MTTR)**: Manually correlating IP addresses, domain reputation, file hashes, and MITRE ATT&CK tactics across disparate threat intelligence platforms takes 45 to 90 minutes per incident.
3. **Manual Containment Latency**: During active ransomware or credential-stuffing attacks, every second of delay in isolating the compromised endpoint or revoking OAuth tokens expands the adversary's blast radius across the internal corporate network.
4. **Knowledge Drift in Incident Playbooks**: Analysts frequently apply outdated containment procedures rather than standardized, regulatory-compliant NIST SP 800-61 / ISO 27001 playbooks.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Cybersecurity Incident Response & Threat Hunting Agent** in **n8n** synthesizing all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of SIEM alerts (`POST /webhook/siem-alert`), payload schema filter verifying mandatory fields (`alert_id`, `timestamp`, `source_ip`, `severity`), 4-branch Switch node routing by severity, and priority Slack `#soc-incidents` alerting with color-coded severity badges.
* **n8n Level 2 Architecture**: Custom JavaScript Code node executing regex extraction of Indicators of Compromise (IoCs: IPv4, SHA256 hashes, FQDNs), RFC 1918 private IP filtering (excluding `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), IoC deduplication, sub-workflow host isolation invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful HTTP Request integration with Threat Intelligence APIs (e.g., AbuseIPDB / VirusTotal) with Bearer token authentication, query parameterization, and production-grade **HTTP 429 exponential backoff retry logic**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **MITRE ATT&CK Enterprise Matrix & Incident Playbooks**, a **Firewall Containment Sub-Workflow tool**, and a strict typed JSON Output Parser emitting incident triage verdicts.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/siem-alert"] --> FilterVal{"Filter Node<br>Validate Alert Schema"}
        FilterVal -- "Malformed Payload" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Alert" --> SwitchSev{"Switch Node<br>Severity Classification"}
        SwitchSev -- "CRITICAL / HIGH" --> SlackAlert["Slack Urgent Alert<br>#soc-incidents"]
        SwitchSev -- "MEDIUM / LOW" --> JSIoC
        SlackAlert --> JSIoC
    end

    subgraph PreProc ["Phase 2: IoC Normalization & Sanitization (n8n Level 2)"]
        JSIoC["JavaScript Code Node<br>- Regex Extract IPs, Hashes & Domains<br>- Filter RFC 1918 Private IPs<br>- Calculate Preliminary Threat Weight"]
    end

    subgraph ThreatIntel ["Phase 3: Threat Intel REST API (API Integration)"]
        JSIoC --> TI_API["HTTP Request Node<br>AbuseIPDB / VirusTotal REST API<br>- Auth: Bearer / Header Key<br>- Retry on 429: Exponential Backoff"]
    end

    subgraph AgentCore ["Phase 4: Autonomous SecOps AI Agent (AI Agent Container)"]
        TI_API --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>MITRE ATT&CK & NIST Playbooks<br>(Similarity >= 0.78)"]
        AIAgent <--> ActionTool["Sub-Workflow Tool<br>Execute Endpoint Isolation & Firewall Block"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Triage JSON Schema"]
    end

    subgraph PostAction ["Phase 5: Automated Dispatch & Case Filing"]
        JSONParser --> RouteAction{"Action Required?"}
        RouteAction -- "Confirmed Threat (High/Critical)" --> SubIsolate["Execute Workflow Node<br>Isolate Compromised Host"]
        RouteAction -- "Benign / Low" --> CaseFile["Case Management Logging<br>(Jira / TheHive)"]
        SubIsolate --> CaseFile
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>PagerDuty / Incident Dump"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    ThreatIntel -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**:
  * Create a Webhook trigger node configured with `HTTP Method = POST` and path `/webhook/siem-alert`.
  * Response mode set to `Using 'Respond to Webhook' Node` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**:
  * Connect a **Filter** node checking that the following mandatory keys are present and non-empty:
    * `alert_id` (string, length $> 5$)
    * `timestamp` (ISO-8601 string)
    * `source_ip` (valid IP string)
    * `raw_logs` (non-empty string or array)
    * `severity` (in `['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']`)
  * Route invalid payloads to a `Respond to Webhook` node returning `HTTP 400 Bad Request` with an explanatory error payload.
* **Task 1.3: Multi-Branch Switch Routing**:
  * Connect a **Switch** node evaluating `$json.severity`:
    * *Output 0 (CRITICAL)*: Triggers immediate high-priority alerting and automated isolation readiness.
    * *Output 1 (HIGH)*: Priority incident queue.
    * *Output 2 (MEDIUM)*: Standard analysis queue.
    * *Output 3 (LOW)*: Low-priority telemetry logging.
* **Task 1.4: Urgent Slack Alerting**:
  * For CRITICAL and HIGH streams, post a formatted card to Slack `#soc-incidents` containing `alert_id`, `detected_threat`, and `source_ip`.

#### Phase 2: IoC Normalization & Sub-Workflows (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node (IoC Extraction & Scrubbing)**:
  * Implement an n8n Code node in `Run Once for Each Item` or `Run Once for All Items` mode executing:
    1. **Regex Extraction**: Parse `raw_logs` to extract public IPv4 addresses, domain names, and SHA256 hashes.
    2. **RFC 1918 Private IP Filtering**: Exclude loopback (`127.0.0.1`), link-local (`169.254.x.x`), and private network ranges (`10.x.x.x`, `172.16-31.x.x`, `192.168.x.x`) to prevent useless external threat queries.
    3. **Deduplication**: Return unique arrays `ioc_ips`, `ioc_domains`, and `ioc_hashes`.

```javascript
// n8n Level 2 Code Node: IoC Extractor & Private IP Sanitizer
const item = $input.first().json;
const rawLogs = typeof item.raw_logs === 'string' ? item.raw_logs : JSON.stringify(item.raw_logs);

// Regex definitions
const ipv4Regex = /\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b/g;
const sha256Regex = /\b[a-fA-F0-9]{64}\b/g;
const domainRegex = /\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b/g;

// Helper: Check if IPv4 is RFC 1918 / Private
function isPrivateIP(ip) {
  const parts = ip.split('.').map(Number);
  if (parts.length !== 4 || parts.some(p => isNaN(p) || p < 0 || p > 255)) return true;
  if (parts[0] === 10) return true;
  if (parts[0] === 127) return true;
  if (parts[0] === 169 && parts[1] === 254) return true;
  if (parts[0] === 172 && parts[1] >= 16 && parts[1] <= 31) return true;
  if (parts[0] === 192 && parts[1] === 168) return true;
  return false;
}

const rawIps = rawLogs.match(ipv4Regex) || [];
if (item.source_ip) rawIps.push(item.source_ip);

// Filter out private IPs and deduplicate
const publicIps = [...new Set(rawIps.filter(ip => !isPrivateIP(ip)))];
const hashes = [...new Set(rawLogs.match(sha256Regex) || [])];
const domains = [...new Set((rawLogs.match(domainRegex) || []).filter(d => !d.endsWith('.local') && !d.endsWith('.internal')))];

return [{
  json: {
    alert_id: item.alert_id,
    timestamp: item.timestamp,
    severity: item.severity,
    primary_target_host: item.target_host || 'SRV-PROD-01',
    primary_target_user: item.target_user || 'svc_web_app',
    extracted_iocs: {
      public_ips: publicIps,
      sha256_hashes: hashes,
      domains: domains,
      total_ioc_count: publicIps.length + hashes.length + domains.length
    }
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**:
  * Build a child sub-workflow `Sub_Isolate_Host_And_Revoke_User.json`.
  * The parent workflow invokes it via the `Execute Workflow` node passing `primary_target_host`, `primary_target_user`, and `incident_ticket_id` if the AI Agent recommends automated containment.

#### Phase 3: External Threat Intelligence REST API (API Integration)
* **Task 3.1: RESTful Threat Query**:
  * Connect an **HTTP Request** node calling a threat intelligence service (e.g., AbuseIPDB `GET /api/v2/check` or VirusTotal `GET /api/v3/ip_addresses/{ip}`).
  * Configure authentication using `Header Auth` (`Key: <THREAT_INTEL_API_KEY>`).
  * Query parameters:
    * `ipAddress`: Expression pointing to `{{ $json.extracted_iocs.public_ips[0] }}`
    * `maxAgeInDays`: `30`
    * `verbose`: `true`
* **Task 3.2: HTTP 429 Exponential Backoff Configuration**:
  * Enable **Options > Retry on Fail** in the HTTP Request node.
  * Maximum tries: `3`.
  * Wait between tries: `2000` ms (with exponential backoff enabled).
  * Configure specific catch condition for HTTP status code `429` (Rate Limited) and `503` (Service Unavailable).

#### Phase 4: Autonomous SecOps AI Agent (AI Agent Container)
* **Task 4.1: Agent Container & Reasoning Model**:
  * Insert the **n8n AI Agent** node configured in `Tools Agent (ReAct)` mode.
  * System Prompt: Explicitly instruct the agent to act as a **Principal SOC Incident Response Specialist (Tier 3)**.
  * Model sub-node: Connect an OpenAI / Anthropic Chat Model node with `Temperature = 0.1` and `Top_P = 0.9` for deterministic security analysis.
* **Task 4.2: Window Buffer Memory**:
  * Connect a **Window Buffer Memory** node configured with session key `{{ $json.alert_id }}` and context window $k = 5$ turns.
* **Task 4.3: MITRE ATT&CK & Incident Playbook Vector Store Tool**:
  * Connect a **Vector Store Tool** backed by Qdrant, Pinecone, or In-Memory Vector Store.
  * Vector Store embeddings loaded with:
    1. MITRE ATT&CK Enterprise Matrix techniques (T1110 Brute Force, T1059 Command and Scripting, T1078 Valid Accounts, T1486 Data Encrypted for Impact).
    2. Corporate NIST SP 800-61 Incident Containment Standard Operating Procedures.
  * Tool description: `"Query official MITRE ATT&CK tactics, techniques, and authorized containment playbooks based on observed IoCs and attack behavior."`
  * Minimum similarity threshold: `0.78`.
* **Task 4.4: Sub-Workflow Containment Action Tool**:
  * Connect a **Custom Tool** (or Sub-Workflow Tool) named `execute_firewall_block_and_isolation`.
  * Allows the Agent to autonomously trigger host network isolation when malicious confidence exceeds 90%.
* **Task 4.5: Structured Output Parser (Strict JSON Output)**:
  * Connect a **Structured Output Parser** node enforcing the following typed schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "incident_id": { "type": "string" },
    "threat_classification": {
      "type": "string",
      "enum": ["BENIGN_FALSE_POSITIVE", "SUSPICIOUS_UNVERIFIED", "CONFIRMED_COMPROMISE", "CRITICAL_RANSOMWARE_OUTBREAK"]
    },
    "confidence_score": { "type": "number", "minimum": 0, "maximum": 1 },
    "mitre_mapping": {
      "type": "object",
      "properties": {
        "tactic": { "type": "string" },
        "technique_id": { "type": "string" },
        "technique_name": { "type": "string" }
      },
      "required": ["tactic", "technique_id", "technique_name"]
    },
    "reputation_score_abuseipdb": { "type": "number" },
    "containment_action_executed": { "type": "boolean" },
    "containment_summary": { "type": "string" },
    "remediation_steps": {
      "type": "array",
      "items": { "type": "string" }
    },
    "soc_analyst_notes": { "type": "string" }
  },
  "required": [
    "incident_id",
    "threat_classification",
    "confidence_score",
    "mitre_mapping",
    "containment_action_executed",
    "remediation_steps",
    "soc_analyst_notes"
  ]
}
```

---

### 5. Production Resilience, Error Handling & DLQ

1. **Global Error Trigger**:
   * Configure an independent workflow with an **Error Trigger** node.
   * Attach the error workflow to the main SecOps canvas under `Workflow Settings > Error Workflow`.
2. **Standardized Incident Packet**:
   * When an upstream failure occurs (e.g., Threat Intel API exhaustion or downstream isolation timeout), the Error Trigger constructs:
     * `execution_id`: `{{ $execution.id }}`
     * `failed_node`: `{{ $execution.error.node.name }}`
     * `error_message`: `{{ $execution.error.message }}`
     * `alert_payload`: `{{ $execution.error.context }}`
3. **Dead-Letter Dispatch**:
   * Dispatch this packet to a dedicated `#soc-dlq` channel and write an emergency containment audit row to an incident database.

---

### 6. Candidate Verification & Test Payloads

#### Test Case 1: Active Brute-Force & Credential Stuffing (Nominal Flow)
```bash
curl -X POST "http://localhost:5678/webhook/siem-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "alert_id": "ALT-2026-9901",
    "timestamp": "2026-11-14T09:15:30Z",
    "source_ip": "185.220.101.5",
    "target_host": "SRV-AUTH-02",
    "target_user": "admin_backup",
    "severity": "CRITICAL",
    "raw_logs": "Failed password for invalid user admin_backup from 185.220.101.5 port 44321 ssh2. Multiple failed attempts (count=842) in 60s. Hash observed in auth drop: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  }'
```
* **Expected Outcome**: Webhook returns 202; Slack alert dispatched; Code node identifies `185.220.101.5` as public; Threat API flags malicious reputation; AI Agent maps to MITRE `T1110.001 (Password Guessing)`; sub-workflow isolates `SRV-AUTH-02`; JSON output contains `threat_classification = "CONFIRMED_COMPROMISE"`.

#### Test Case 2: Internal Health-Check Routine (Benign False Positive)
```bash
curl -X POST "http://localhost:5678/webhook/siem-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "alert_id": "ALT-2026-9902",
    "timestamp": "2026-11-14T09:20:00Z",
    "source_ip": "10.240.12.8",
    "target_host": "DB-CLUSTER-01",
    "target_user": "svc_monitor",
    "severity": "LOW",
    "raw_logs": "Heartbeat probe connection from internal gateway 10.240.12.8. No anomalous process spawned."
  }'
```
* **Expected Outcome**: Filter passes; Switch routes to LOW; Code node flags `10.240.12.8` as private RFC 1918; no external threat query executed; AI Agent classifies `BENIGN_FALSE_POSITIVE`; no containment triggered.

#### Test Case 3: Malformed Payload (Defensive Filter Verification)
```bash
curl -X POST "http://localhost:5678/webhook/siem-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "junk_data": true
  }'
```
* **Expected Outcome**: Filter node halts execution immediately; returns `HTTP 400 Bad Request`; zero LLM token consumption.

---

### 7. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 11: SECOPS THREAT HUNTING AGENT - GRADED RUBRIC                                           |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed alerts with HTTP 400            | [5 pts]             |
|    - Switch node routing across 4 severity tiers + Slack priority alerting  | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node extracting public IPv4, SHA256, FQDNs      | [8 pts]             |
|    - RFC 1918 private IP scrubbing logic excluding internal subnets         | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (Host Isolation)        | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific SOC analyst system prompt       | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.1)                  | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn incident history           | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - MITRE ATT&CK & NIST Playbook Vector Store RAG tool (threshold >= 0.78) | [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling containment actions       | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling Threat Intel API with Header Auth    | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #soc-dlq                      | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 8. Zero-Tolerance Compliance Gates

Candidates must achieve 100% compliance across all Zero-Tolerance Gates:
* **Gate ZT-01 (Zero Plaintext Secrets)**: Threat Intel API keys must use n8n Credentials or `$env.THREAT_INTEL_KEY`. Hardcoding keys in node parameters results in **instant zero (Disqualification)**.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment. All failures must land in the DLQ.
* **Gate ZT-03 (Zero Private Data Leaks)**: Internal host passwords or unscrubbed internal IPs must not be forwarded to external public threat intelligence search APIs.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

