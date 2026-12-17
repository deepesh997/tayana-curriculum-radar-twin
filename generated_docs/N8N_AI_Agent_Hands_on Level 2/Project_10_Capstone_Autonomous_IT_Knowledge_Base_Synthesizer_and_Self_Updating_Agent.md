# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 10: Capstone Autonomous IT Knowledge Base Synthesizer & Self-Updating Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 09: Brand Reputation](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_09_Multi_Channel_Brand_Reputation_and_Crisis_Escalation_Agent.md) | **Project 10: Capstone Autonomous IT Knowledge Base Agent** | [Project 11: SecOps Threat Hunting](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_11_Cybersecurity_Incident_Response_and_Threat_Hunting_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 10: Capstone Autonomous IT Knowledge Base Synthesizer & Self-Updating Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-10 (CAPSTONE)** |
| **Industry Domain** | Enterprise IT Operations, Developer Productivity, Technical Knowledge Engineering & Confluence REST APIs |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **3.0 Hours** (Comprehensive Capstone Build & Multi-Vector Verification) |
| **Passing Score Threshold** | Minimum **80.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Confluence Cloud REST API v2, Qdrant / Pinecone Vector Store REST API, Git Webhooks, Slack Engineering Digest |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
In high-velocity software engineering organizations, engineering documentation quickly suffers from severe **Documentation Drift**:
1. **Stale Architectural Specs**: Engineers ship pull requests (PRs) that modify API contracts, database schemas, and microservice topologies without updating internal knowledge bases (Confluence / Notion / Readme docs).
2. **Onboarding & Incident Hallucinations**: New hires and on-call SREs follow obsolete runbooks during live production outages, escalating mean-time-to-recovery (MTTR) by hours.
3. **Outdated AI Context / Vector Stores**: Internal corporate AI search bots ingest stale documents, delivering hallucinated technical advice derived from obsolete documentation.
4. **Maintenance Overhead**: Asking staff engineers to manually sync docs after every git commit wastes hundreds of high-value engineering hours each sprint.

#### 2.2 The Automation Mission
Candidates must engineer a comprehensive, enterprise-grade **Capstone Autonomous IT Knowledge Base Synthesizer & Self-Updating Agent** in **n8n** that synthesizes the complete mastery of all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of GitHub / GitLab merge events (`POST /webhook/engineering-pr-merged`), schema validation filter, documentation status switch routing (Doc Updated & Vector Upserted vs Drift Review Required), and automated engineering team digests.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for Markdown AST parsing, semantic document chunking with 50-token overlap, cryptographic SHA-256 content hashing (preventing redundant LLM embedding calls), recursive sub-workflow verification (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: Dual RESTful API integration:
  1. Confluence Cloud REST API v2 (`PUT /wiki/api/v2/pages/:id`) with Basic/Bearer token authentication.
  2. Qdrant / Pinecone Vector Store REST API (`POST /collections/engineering_docs/points`) for atomic semantic index updates.
  3. Automatic exponential backoff retry on HTTP `429` across all endpoints.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the Master Architectural Standards, a **Code Diff Technical Verifier sub-workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/engineering-pr-merged"] --> FilterVal{"Filter Node<br>Validate Merge Attributes"}
        FilterVal -- "Invalid PR Event" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Engineering Merge" --> JSChunk
    end

    subgraph PreProc ["Phase 2: Semantic Chunking & SHA-256 Hashing (n8n Level 2)"]
        JSChunk["JavaScript Code Node<br>- Semantic Markdown AST Chunking<br>- Compute SHA-256 Hash per Chunk<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 950"]
        Mem["Window Buffer Memory<br>Session Key: $json.pr_number<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Knowledge Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolArch["Tool 1: Architecture Standards Vector RAG<br>API Design Rules & Security Boundaries"]
        ToolDiff["Tool 2: Git Code Diff Verifier Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/git/diff/verification"]
    end

    subgraph SyncTier ["Phase 5: Dual REST API Synchronization (API Integration)"]
        ConfPut["HTTP Request Node 1: Confluence REST API<br>PUT /wiki/api/v2/pages/:id<br>Updates Live Knowledge Base"]
        VecPost["HTTP Request Node 2: Vector DB REST API<br>POST /collections/docs/points<br>Atomic Upsert of Clean Embeddings"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)"]
        SwitchStatus{"Switch Node<br>Verification Status Evaluation"}
        SlackDigest["Slack Engineering Alert to #engineering-architecture<br>Status: SYNCED_AND_INDEXED"]
        ReviewQueue["Architecture Review Queue<br>Status: DRIFT_DETECTED_REVIEW"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger Lead SRE Notification"]
    end

    JSChunk --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolArch
    AIAgent <-->|Autonomous Tool Call| ToolDiff
    AIAgent --> ConfPut
    ConfPut --> VecPost
    VecPost --> SwitchStatus
    SwitchStatus -- "SYNCED_AND_INDEXED" --> SlackDigest
    SwitchStatus -- "DRIFT_DETECTED" --> ReviewQueue
    AIAgent -.->|On Failure| ErrTrigger
    ConfPut -.->|On Terminal Failure| ErrTrigger
    VecPost -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: PR Merge Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/engineering-pr-merged`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `pr_number`, `repository`, `target_branch`, `author`, `commit_sha`, `pr_title`, `diff_summary`, and `target_confluence_page_id`.
  * If any mandatory attribute is absent or null, return `400 Bad Request` with `{ "error": "INVALID_MERGE_EVENT", "missing_fields": [...] }`.

#### Phase 2: Semantic Chunking & SHA-256 Hashing (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Markdown AST Parsing**: Split updated technical documentation into coherent semantic sections based on header tags (`## ` and `### `).
  * **Cryptographic Deduplication**: Compute Node.js `crypto.createHash('sha256').update(chunkContent).digest('hex')` for each section. If the hash matches the previous version, flag as `UNCHANGED_SKIP_EMBEDDING` to eliminate redundant vector compute costs.
  * **Token Budgeting**: Calculate chunk token size enforcing bounds between 150 and 400 tokens.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an autonomous Principal Technical Documentation and Knowledge Synthesis Agent. Your objective is to ingest Git PR code changes, verify architectural alignment with enterprise standards in your Architecture Vector tool, check code diffs via your Git Diff Sub-Workflow tool, synthesize production-grade technical Markdown, and generate clean changelogs. Output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `950`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.pr_number}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: Architecture Standards Vector RAG Tool**:
  * Vector Store containing enterprise engineering standards:
    * REST API URL formatting, OpenAPI v3 conventions, authentication header policies, deprecation schedules.
* **Tool 2: Git Code Diff Verifier Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `verify_pr_code_diff`
  * Invokes sub-workflow `SUB_Git_Diff_Analyzer` with `{ commit_sha: string, repo: string }`.
  * Returns: Modified endpoints, schema parameter changes, and database migration scripts.

#### Phase 5: Dual REST API Synchronization (API Integration)
* **HTTP Request Node 1: Confluence Cloud REST API v2**:
  * **Method**: `PUT`
  * **URL**: `https://enterprise.atlassian.net/wiki/api/v2/pages/{{$json.target_confluence_page_id}}`
  * **Authentication**: Basic Auth $\rightarrow$ `User / API Token`
  * **Body**:
    ```json
    {
      "id": "{{ $json.target_confluence_page_id }}",
      "status": "current",
      "title": "{{ $json.page_title }}",
      "body": {
        "representation": "storage",
        "value": "{{ $json.updated_storage_xhtml }}"
      },
      "version": { "number": {{ $json.new_version_number }}, "message": "Autonomous sync: PR #{{ $json.pr_number }}" }
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

* **HTTP Request Node 2: Vector DB REST API (Qdrant / Pinecone)**:
  * **Method**: `POST`
  * **URL**: `https://vector-db.enterprise.internal/collections/engineering_docs/points`
  * **Authentication**: Header Auth $\rightarrow$ `api-key: {{ $secrets.VECTOR_DB_API_KEY }}`
  * **Body**: Passes updated semantic vectors with payload metadata (`pr_number`, `page_id`, `last_synced_at`).

#### Phase 6: Multi-Channel Alert Dispatch (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.verification_status === 'SYNCED_AND_INDEXED'`
  * Output 1: `$json.verification_status === 'DRIFT_DETECTED_REVIEW'`
* **Slack Engineering Digest**:
  * Posts alert to `#engineering-architecture` detailing Confluence URL, PR number, author, modified endpoints, and changelog.

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Traps Confluence API 429 throttling or Vector DB network timeouts.
  * Writes unhandled documentation merge events to `/data/kb_sync_dlq.jsonl`.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Engineering PR Merge Payload (Test Input)
```json
{
  "pr_number": 412,
  "repository": "enterprise/payment-gateway-service",
  "target_branch": "main",
  "author": "alex.dev@enterprise.io",
  "commit_sha": "7f89d02a1b",
  "pr_title": "feat: introduce v2 idempotent charge endpoint and deprecate v1 legacy tokens",
  "diff_summary": "Added POST /v2/charges with Idempotency-Key header support. Deprecated POST /v1/tokens. Updated PostgreSQL migration schema to add idempotency_locks table.",
  "target_confluence_page_id": "89102451",
  "page_title": "Payment Gateway Microservice Architecture & API Reference",
  "current_version": 14
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`Markdown_AST_Hasher`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const crypto = require('crypto');
const inputData = $input.first().json.body || $input.first().json;

// 1. Generate SHA-256 Fingerprint for Diff Summary
const rawDiff = inputData.diff_summary || "";
const diffHash = crypto.createHash('sha256').update(rawDiff).digest('hex');

// 2. Version Increment
const currentVersion = Number(inputData.current_version) || 1;
const nextVersion = currentVersion + 1;

// 3. Token Estimation
const totalChars = JSON.stringify(inputData).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    pr_number: inputData.pr_number,
    repository: inputData.repository,
    author: inputData.author,
    commit_sha: inputData.commit_sha,
    pr_title: inputData.pr_title,
    target_confluence_page_id: inputData.target_confluence_page_id,
    page_title: inputData.page_title,
    current_version: currentVersion,
    new_version_number: nextVersion,
    diff_sha256: diffHash,
    diff_summary: rawDiff,
    estimated_tokens: estimatedTokens,
    parsed_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "KnowledgeBaseSyncResult",
  "type": "object",
  "properties": {
    "target_confluence_page_id": { "type": "string" },
    "pr_number": { "type": "integer" },
    "page_title": { "type": "string" },
    "new_version_number": { "type": "integer" },
    "verification_status": {
      "type": "string",
      "enum": ["SYNCED_AND_INDEXED", "DRIFT_DETECTED_REVIEW"]
    },
    "generated_changelog": { "type": "string" },
    "updated_storage_xhtml": { "type": "string" },
    "vector_points_upserted": { "type": "integer" },
    "engineering_action_items": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": [
    "target_confluence_page_id",
    "pr_number",
    "page_title",
    "new_version_number",
    "verification_status",
    "generated_changelog",
    "updated_storage_xhtml",
    "vector_points_upserted",
    "engineering_action_items"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/engineering-pr-merged`. Filter ensure `pr_number`, `repository`, `commit_sha`, and `target_confluence_page_id` exist; reject invalid with `400 Bad Request`.
2. **Implement AST Hasher Code Node**: Insert JavaScript Code Node with Section 5.2 logic. Confirm SHA-256 hash generation and version increment ($14 \rightarrow 15$).
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 950`), Window Buffer Memory (`Session Key: {{$json.pr_number}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with Architecture & API Design Standards.
   - Sub-Workflow Tool (`Execute Workflow`) named `verify_pr_code_diff` returning mock Git diff inspection.
5. **Configure Dual REST API Sync**:
   - HTTP Request Node 1: Confluence REST `PUT /wiki/api/v2/pages/:id` with Basic auth and Retry on Fail enabled.
   - HTTP Request Node 2: Vector DB REST `POST /collections/engineering_docs/points` with API key auth.
6. **Assemble Decision Switch & Alerting**: Connect Switch node evaluating `$json.verification_status`. Route `SYNCED_AND_INDEXED` to Slack `#engineering-architecture`.
7. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/kb_sync_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (Major Microservice API V2 Release)**: Submit payload from Section 5.1. Agent identifies new `/v2/charges` endpoint and deprecated `/v1/tokens`, updates Confluence page, upserts vector embeddings, and alerts engineering Slack.
* **TC-002 (Trivial Readme Typo Commit)**: Submit typo fix. Agent verifies no architectural drift, increments changelog, and routes to audit log.
* **TC-003 (Missing Data 400 Error)**: Submit payload missing `pr_number` and `target_confluence_page_id`. Confirm immediate `HTTP 400 Bad Request`.
* **TC-004 (Confluence API 429 Retry)**: Simulate HTTP 429 on Confluence endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate Confluence API credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch status routing (5).
* **n8n Level 2 (20 Pts)**: SHA-256 diff hashing (10), Version increment math (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: Architecture Standards Vector RAG (10), Git Diff Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: Dual REST API sync (Confluence PUT + Vector DB POST) with 429 retry backoff (10).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 80.0 / 100.0 Points (Capstone Standard).

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Destructive Content Overwrite**: Overwriting Confluence page without incrementing the version number.
2. **Gate 2: Hardcoded API Secrets**: Plaintext storage of Confluence or Vector DB credentials on canvas nodes.
3. **Gate 3: Vector Index Desynchronization**: Updating Confluence without updating the corresponding semantic vector embeddings.
4. **Gate 4: Unhandled Pipeline Drop**: Documentation merge dropped silently on API failure without DLQ logging.

---

*Practical Assessment Specification complete and verified. Capstone assessment concluded.*

