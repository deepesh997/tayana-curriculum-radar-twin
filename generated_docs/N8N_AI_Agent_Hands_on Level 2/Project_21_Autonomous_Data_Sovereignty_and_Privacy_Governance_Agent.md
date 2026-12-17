# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 21: Autonomous Data Sovereignty & Multi-Cloud Privacy Governance Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 20: Telecom Fault](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_20_Telecom_Network_Fault_Diagnosis_and_Self_Healing_Agent.md) | **Project 21: Data Sovereignty Agent**

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 21: Autonomous Data Sovereignty & Multi-Cloud Privacy Governance Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-21** |
| **Industry Domain** | Data Privacy, Sovereign Cloud Infrastructure, Cross-Border Data Transfers & DevSecOps |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), Cloud Storage Ingestion Webhooks, GDPR / Schrems II Vector Store RAG, JS PII & Jurisdiction Mapping Engine, Cloud KMS REST API, Data Protection ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Global enterprises operating across US, EU, and Asia-Pacific cloud regions face aggressive regulatory scrutiny:
1. **Illegal Cross-Border Data Transfers**: Developers inadvertently sync EU citizen PII from Frankfurt AWS buckets into US East data analytics pipelines, directly violating EU GDPR Chapter V and Schrems II rulings.
2. **Multi-Million Dollar Regulatory Fines**: European Data Protection Authorities (DPAs) issue fines up to €20M or 4% of worldwide turnover for unlawful transfers of unencrypted biometric or financial records.
3. **Data Localization Mandates**: Countries like Germany, Switzerland, India, and Saudi Arabia mandate that sovereign citizen records never leave local data centers.
4. **Manual Data Protection Audits**: Information Security teams perform periodic quarterly audits, identifying illegal data migrations months after the infraction has occurred.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Data Sovereignty & Privacy Governance Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of cloud storage object creation events (`POST /webhook/privacy/object-created`), schema filter validating mandatory metadata (`object_key`, `source_bucket`, `source_region`, `target_region`, `data_classification_tier`), Switch node routing by sensitivity (Confidential vs. Restricted PII vs. Public), and Data Protection Officer (DPO) Slack alerts.
* **n8n Level 2 Architecture**: Custom JavaScript Code node classifying geographic jurisdiction conflicts (e.g., EU $\to$ US without adequacy decision), identifying unencrypted PII identifiers, sub-workflow automatic bucket quarantine invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Cloud Key Management Service (KMS) & Storage APIs (e.g., AWS KMS / Azure Key Vault `POST /v1/keys/encrypt`) with Bearer token authentication, body encryption parameters, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **EU GDPR Standard Contractual Clauses, Schrems II Guidelines & Swiss FADP Directives**, a **Sub-Workflow Quarantine Tool**, and a strict typed JSON Output Parser emitting transfer legality assessments and automated enforcement actions.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/privacy/object-created"] --> FilterVal{"Filter Node<br>Validate Object Metadata"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchTier{"Switch Node<br>Data Classification Tier"}
        SwitchTier -- "RESTRICTED_PII" --> SlackDPO["Urgent DPO Alert<br>#data-privacy-governance"]
        SwitchTier -- "INTERNAL / PUBLIC" --> JSJurisdiction
        SlackDPO --> JSJurisdiction
    end

    subgraph PreProc ["Phase 2: Jurisdiction & Border Conflict Engine (n8n Level 2)"]
        JSJurisdiction["JavaScript Code Node<br>- Detect Cross-Border Sovereign Violations<br>- Check Adequacy Agreements<br>- Flag Unencrypted Payload Hashes"]
    end

    subgraph AgentCore ["Phase 3: Data Protection Officer AI Agent (AI Agent Container)"]
        JSJurisdiction --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>GDPR Chapter V, Schrems II & FADP Directives<br>(Similarity >= 0.78)"]
        AIAgent <--> QuarantineTool["Sub-Workflow Tool<br>Quarantine Object & Revoke IAM Bucket Access"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Privacy Compliance JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Cloud KMS & Quarantine REST API (API Integration)"]
        JSONParser --> RouteCompliance{"Transfer Legality"}
        RouteCompliance -- "Violation Detected" --> KMSAPI["HTTP Request Node<br>AWS KMS / Azure Key Vault API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
        RouteCompliance -- "Compliant Transfer" --> LogAudit["Log Clean Audit Record"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#privacy-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/privacy/object-created` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `object_key`, `source_bucket`, `source_region`, `target_region`, and `data_classification_tier`. Reject malformed events with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by classification tier: Output 0 (`RESTRICTED_PII`), Output 1 (`CONFIDENTIAL_FINANCIAL`), Output 2 (`INTERNAL_USE`), Output 3 (`PUBLIC`).
* **Task 1.4: Notification**: Post priority compliance warning to Slack `#data-privacy-governance` for Restricted PII transfers.

#### Phase 2: Jurisdiction & Border Conflict Engine (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Detect unlawful international data flows:

```javascript
// n8n Level 2 Code Node: Cross-Border Sovereignty Conflict Engine
const item = $input.first().json;

const sourceRegion = (item.source_region || '').toLowerCase().trim();
const targetRegion = (item.target_region || '').toLowerCase().trim();
const classification = (item.data_classification_tier || '').toUpperCase().trim();
const isEncrypted = Boolean(item.kms_encryption_enabled);

// Sovereign zones
const euRegions = ['eu-central-1', 'eu-west-1', 'eu-west-3', 'westeurope', 'germanywestcentral'];
const usRegions = ['us-east-1', 'us-west-2', 'eastus', 'centralus'];

const isOriginEU = euRegions.some(r => sourceRegion.includes(r));
const isTargetUS = usRegions.some(r => targetRegion.includes(r));

// Schrems II conflict: EU to US transfer of Restricted PII without explicit DPA authorization
const isIllegalCrossBorderTransfer = isOriginEU && isTargetUS && classification.includes('PII');
const requiresImmediateQuarantine = isIllegalCrossBorderTransfer && !isEncrypted;

return [{
  json: {
    object_key: item.object_key,
    source_bucket: item.source_bucket,
    source_region: sourceRegion,
    target_region: targetRegion,
    data_classification: classification,
    is_encrypted: isEncrypted,
    is_illegal_transfer: isIllegalCrossBorderTransfer,
    requires_quarantine: requiresImmediateQuarantine,
    governing_regulations: isOriginEU ? ['EU_GDPR_CHAPTER_V', 'SCHREMS_II'] : ['STANDARD_DATA_POLICY']
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_Quarantine_S3_Bucket_Object.json` when `requires_quarantine` is true.

#### Phase 3: Cloud KMS & Security REST API Integration (API Integration)
* **Task 3.1: RESTful KMS Key Encryption**: Call AWS KMS / Azure Key Vault API (`POST /v1/keys/encrypt`) with Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff).

#### Phase 4: Autonomous Data Protection Officer AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.1$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.object_key }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **EU GDPR Chapter V, Schrems II Case Law & Swiss FADP Directives** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "object_key": { "type": "string" },
    "transfer_legality_verdict": {
      "type": "string",
      "enum": ["LEGAL_APPROVED_TRANSFER", "ILLEGAL_CROSS_BORDER_TRANSFER_QUARANTINED", "REQUIRES_DPA_SUPPLEMENTARY_MEASURES"]
    },
    "gdpr_violation_articles": {
      "type": "array",
      "items": { "type": "string" }
    },
    "regulatory_fine_risk_level": { "type": "string", "enum": ["NEGLIGIBLE", "MODERATE", "CRITICAL_MAX_4_PERCENT_TURNOVER"] },
    "remediation_actions_taken": {
      "type": "array",
      "items": { "type": "string" }
    },
    "dpo_compliance_filing_narrative": { "type": "string" }
  },
  "required": [
    "object_key",
    "transfer_legality_verdict",
    "gdpr_violation_articles",
    "regulatory_fine_risk_level",
    "remediation_actions_taken",
    "dpo_compliance_filing_narrative"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Unencrypted EU Customer Database Transferred to US East
```bash
curl -X POST "http://localhost:5678/webhook/privacy/object-created" \
  -H "Content-Type: application/json" \
  -d '{
    "object_key": "backups/2026/eu_customers_pii.csv",
    "source_bucket": "eu-production-db-frankfurt",
    "source_region": "eu-central-1",
    "target_region": "us-east-1",
    "data_classification_tier": "RESTRICTED_PII",
    "kms_encryption_enabled": false
  }'
```
* **Expected Outcome**: Filter passes; JavaScript identifies illegal EU $\to$ US transfer of unencrypted PII; AI Agent consults Schrems II RAG; flags GDPR Article 44-49 violation; triggers sub-workflow to isolate and revoke public ACLs on object; logs DPO incident report.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 21: DATA SOVEREIGNTY GOVERNANCE AGENT - GRADED RUBRIC                                     |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed events with HTTP 400            | [5 pts]             |
|    - Switch node routing by classification tier + Slack DPO alert           | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node mapping cross-border jurisdiction conflicts| [8 pts]             |
|    - Unencrypted PII and adequacy agreement validation logic                | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (Object Quarantine)     | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific DPO & Privacy Architect prompt  | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.1)                  | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - GDPR Chapter V & Schrems II Case Law Vector Store RAG (threshold>=0.78)| [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling bucket quarantine         | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling Cloud KMS API with Bearer Auth       | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #privacy-dlq                  | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: Cloud KMS API keys must use n8n Credentials or `$env.KMS_ACCESS_KEY`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Unencrypted Cross-Border Transfers)**: The agent must NEVER permit an unencrypted PII transfer from an EU region to a foreign non-adequate territory.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

