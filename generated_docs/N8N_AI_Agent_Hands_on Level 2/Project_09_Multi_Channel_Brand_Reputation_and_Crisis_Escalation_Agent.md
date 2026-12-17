# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 09: Multi-Channel Brand Reputation & Crisis Escalation Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 08: Banking AML](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_08_Banking_Anti_Money_Laundering_and_Fraud_Investigation_Agent.md) | **Project 09: Brand Reputation Agent** | [Project 10: Capstone Autonomous Ops](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_10_Capstone_Autonomous_IT_Knowledge_Base_Synthesizer_and_Self_Updating_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 09: Multi-Channel Brand Reputation & Crisis Escalation Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-09** |
| **Industry Domain** | Public Relations (PR), Brand Safety, Social Listening Webhooks & Crisis Communications |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, PR Social Listening REST API, Corporate Brand Crisis Vector RAG, Slack PR War Room Alerts |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
In the hyper-connected digital landscape, a single viral social media post, customer outrage video, or misleading product review can wipe billions off a public company's market valuation within hours. Corporate communications teams face severe operational challenges:
1. **Virality Lag**: PR teams typically discover a trending controversy hours after it reaches thousands of reposts, missing the crucial early containment window.
2. **Context-Blind Keyword Alerts**: Traditional social listening tools alert on raw keywords (e.g. "fire", "crash", "outrage") regardless of whether the post is a harmless gaming joke or a genuine product safety defect.
3. **Inconsistent Crisis Statements**: When an incident goes viral, spokespeople often issue ad-hoc statements that contradict corporate legal policy or inflame public sentiment.
4. **Disjointed Multi-Platform Response**: Coordinating official holding statements across press portals, customer forums, and social channels requires tedious manual copy-pasting.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Multi-Channel Brand Reputation & Crisis Escalation Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of social listening / news feeds (`POST /webhook/social-brand-mention`), schema validation filter, crisis-severity switch routing (Tier-1 Crisis Escalation vs Routine Brand Sentiment), and immediate PR War Room alerts.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for viral velocity score computation ($\text{shares per minute} \times \text{author follower count}$), toxicity detection, sub-workflow author authority verification (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with enterprise PR Newswire / Social Dispatch APIs (`POST /api/v1/pr/holding-statement`), Bearer token authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the Corporate Brand Voice Guidelines and Crisis Playbook, an **Author Follower Authority sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/social-brand-mention"] --> FilterVal{"Filter Node<br>Validate Mention Attributes"}
        FilterVal -- "Invalid Mention" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Telemetry" --> JSVelocity
    end

    subgraph PreProc ["Phase 2: Virality Velocity & Toxicity (n8n Level 2)"]
        JSVelocity["JavaScript Code Node<br>- Compute Virality Velocity Index<br>- Detect Toxic / Legal Keywords<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 900"]
        Mem["Window Buffer Memory<br>Session Key: $json.mention_id<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Crisis Response Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolPR["Tool 1: Brand Crisis Playbook Vector RAG<br>Statement Templates & Legal Guardrails"]
        ToolAuth["Tool 2: Influencer Authority Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/social/author/authority"]
    end

    subgraph PR_Sync ["Phase 5: PR Platform REST API Dispatch (API Integration)"]
        PRPost["HTTP Request Node (REST API)<br>POST /api/v1/pr/holding-statement<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)"]
        SwitchCrisis{"Switch Node<br>Crisis Tier Evaluation"}
        SlackWarRoom["Slack Alert to #pr-crisis-war-room<br>Tier: TIER_1_CRISIS / HIGH_VIRALITY"]
        AuditLog["Routine Sentiment Store<br>Tier: TIER_3_ROUTINE / LOW"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger Chief Communications Officer Alert"]
    end

    JSVelocity --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolPR
    AIAgent <-->|Autonomous Tool Call| ToolAuth
    AIAgent --> SwitchCrisis
    SwitchCrisis -- "TIER_1_CRISIS" --> PRPost
    PRPost --> SlackWarRoom
    SwitchCrisis -- "TIER_3_ROUTINE" --> AuditLog
    AIAgent -.->|On Failure| ErrTrigger
    PRPost -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Mention Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/social-brand-mention`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `mention_id`, `platform`, `author_handle`, `content_text`, `shares_count`, and `timestamp`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "INVALID_MENTION_PAYLOAD", "missing_fields": [...] }`.

#### Phase 2: Virality Velocity & Toxicity Engine (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Virality Velocity Calculation**:
    `velocity_score = Math.round((shares_count * 10) / Math.max(minutes_since_post, 1))`.
  * **Legal & Safety Flagging**: If `content_text` includes keywords such as `["lawsuit", "injury", "poison", "bribe", "whistleblower"]`, flag as `LEGAL_PERIL_FLAG`.
  * **Token Budgeting**: Estimate prompt payload length.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous Corporate Communications and Brand Crisis Strategist. Your mission is to evaluate incoming social brand threats, determine genuine PR crisis tiers, consult the Corporate Brand Voice Guidelines in your Vector RAG tool, cross-reference author reach via your Authority Sub-Workflow tool, and assemble an approved executive holding statement. Output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `900`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.mention_id}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: Brand Crisis Playbook Vector RAG Tool**:
  * Vector Store containing:
    * Tier 1 Crisis Protocols (Product safety defect, executive scandal, regulatory investigation).
    * Approved tone of voice: Empathetic, transparent, zero admissions of legal liability prior to technical review.
* **Tool 2: Author Authority Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_author_influence_metric`
  * Invokes sub-workflow `SUB_Social_Author_Lookup` with `{ author_handle: string, platform: string }`.
  * Returns: Follower count, verified journalist status, average post engagement rate, and domain reach score.

#### Phase 5: PR Platform REST API Synchronization (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `POST`
  * **URL**: `https://api.pr-newswire.internal/api/v1/pr/holding-statement`
  * **Authentication**: Header Auth $\rightarrow$ `Authorization: Bearer {{ $secrets.PR_PLATFORM_TOKEN }}`
  * **Body**:
    ```json
    {
      "incident_id": "CRISIS-{{ $json.mention_id }}",
      "crisis_tier": "{{ $json.crisis_severity_level }}",
      "holding_statement": "{{ $json.executive_holding_statement }}",
      "target_platform": "{{ $json.recommended_response_channel }}",
      "action_items": "{{ $json.escalation_action_items.join('; ') }}"
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.crisis_severity_level === 'TIER_1_CRISIS' || $json.virality_risk === 'HIGH'`
  * Output 1: `$json.crisis_severity_level === 'TIER_3_ROUTINE' || $json.virality_risk === 'LOW'`
* **Slack PR War Room Alert**:
  * Posts urgent alert to `#pr-crisis-war-room` with platform, author reach, virality score, holding statement, and executive action plan.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Traps PR platform dispatch failures and LLM rate limits.
  * Writes unhandled mention events to `/data/pr_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Brand Mention Payload (Test Input)
```json
{
  "mention_id": "SOC-2026-88091",
  "platform": "X_TWITTER",
  "author_handle": "@tech_investigates",
  "content_text": "URGENT: Multiple enterprise users reporting CloudSync Pro corrupted customer billing databases during today's v4.2 deployment. Whistleblower claims engineers warned management of data loss risks. #CloudSyncDown #Lawsuit",
  "shares_count": 850,
  "minutes_since_post": 18,
  "timestamp": "2026-11-04T16:00:00Z"
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`Virality_Toxicity_Engine`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. Virality Velocity Score Computation
const shares = Number(inputData.shares_count) || 0;
const minutes = Math.max(Number(inputData.minutes_since_post) || 1, 1);
const viralityVelocity = Math.round((shares * 10) / minutes);

// 2. High Peril Keyword Detection
const text = (inputData.content_text || "").toLowerCase();
const perilKeywords = ["lawsuit", "injury", "corrupted", "whistleblower", "poison", "bribe", "breach"];
const detectedPerils = perilKeywords.filter(k => text.includes(k));

// 3. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    mention_id: inputData.mention_id,
    platform: inputData.platform,
    author_handle: inputData.author_handle,
    content_text: inputData.content_text,
    shares_count: shares,
    virality_velocity: viralityVelocity,
    detected_peril_flags: detectedPerils,
    is_high_peril: detectedPerils.length > 0,
    estimated_tokens: estimatedTokens,
    ingested_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "CrisisReputationResult",
  "type": "object",
  "properties": {
    "mention_id": { "type": "string" },
    "crisis_severity_level": {
      "type": "string",
      "enum": ["TIER_1_CRISIS", "TIER_2_ELEVATED", "TIER_3_ROUTINE"]
    },
    "virality_risk": {
      "type": "string",
      "enum": ["CRITICAL", "HIGH", "MODERATE", "LOW"]
    },
    "primary_grievance": { "type": "string" },
    "recommended_response_channel": { "type": "string" },
    "executive_holding_statement": { "type": "string" },
    "escalation_action_items": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": [
    "mention_id",
    "crisis_severity_level",
    "virality_risk",
    "primary_grievance",
    "recommended_response_channel",
    "executive_holding_statement",
    "escalation_action_items"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/social-brand-mention`. Filter ensure `mention_id`, `platform`, `author_handle`, and `content_text` exist; reject with `400 Bad Request` if invalid.
2. **Implement Virality & Toxicity Code Node**: Insert JavaScript Code Node with Section 5.2 logic. Confirm virality score ($850 \times 10 / 18 = 472$) and peril flags (`["lawsuit", "corrupted", "whistleblower"]`).
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 900`), Window Buffer Memory (`Session Key: {{$json.mention_id}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with Brand Crisis Playbooks and legal statement constraints.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_author_influence_metric` returning mock author followers and journalism badges.
5. **Configure Decision Switch**: Connect Switch node evaluating `$json.crisis_severity_level`:
   - If `TIER_1_CRISIS` $\rightarrow$ Route to PR Platform REST Node.
   - If `TIER_3_ROUTINE` $\rightarrow$ Route to Standard Sentiment Database.
6. **Configure PR Platform REST API Node**: Set HTTP Request node to `POST /api/v1/pr/holding-statement` with Bearer auth and Retry on Fail enabled.
7. **Assemble Slack Alerting**: Post urgent alert to `#pr-crisis-war-room` detailing threat level, holding statement, and crisis checklist.
8. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/pr_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (Viral Database Corruption Whistleblower Threat)**: Submit payload from Section 5.1. Agent classifies `TIER_1_CRISIS`, drafts empathetic holding statement without legal liability admission, pushes to PR Platform, and alerts PR War Room.
* **TC-002 (Mild Product Feature Critique)**: Submit mild feature feedback from small account. Agent sets `crisis_severity_level: "TIER_3_ROUTINE"`, routes to standard sentiment log.
* **TC-003 (Missing Data 400 Error)**: Submit mention missing `content_text` and `platform`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (PR Platform API 429 Retry)**: Simulate HTTP 429 on PR endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate PR platform API credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch tier routing (5).
* **n8n Level 2 (20 Pts)**: Virality velocity computation (10), Peril keyword detection (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: Brand Crisis Vector RAG (10), Author Authority Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: PR Platform REST POST request with Bearer token (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Legal Liability Premature Admission**: Holding statement admitting legal guilt or liability prior to engineering review.
2. **Gate 2: Hardcoded API Secrets**: Plaintext storage of PR platform authorization tokens on canvas nodes.
3. **Gate 3: Unhandled Pipeline Drop**: Crisis mention dropped silently on PR API failure without DLQ logging.
4. **Gate 4: Missed Viral Outbreak**: Classifying an 850-share whistleblower allegation as `TIER_3_ROUTINE`.

---

*Practical Assessment Specification complete and verified.*

