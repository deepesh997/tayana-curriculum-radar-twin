# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 12: Autonomous Legal Contract Review & Risk Remediation Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 11: SecOps Threat Hunting](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_11_Cybersecurity_Incident_Response_and_Threat_Hunting_Agent.md) | **Project 12: Legal Contract Review Agent** | [Project 13: InsurTech Claims](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_13_InsurTech_Autonomous_Claims_Adjudication_and_Fraud_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 12: Autonomous Legal Contract Review & Risk Remediation Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-12** |
| **Industry Domain** | LegalTech, Corporate Legal Operations, Contract Lifecycle Management (CLM) & Regulatory Risk |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), DocuSign / Ironclad Webhooks, Legal Playbook Vector Store RAG, Custom JavaScript Clause Chunking, Ironclad REST API, Slack Approvals, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Enterprise legal departments are inundated with third-party Master Service Agreements (MSAs), Non-Disclosure Agreements (NDAs), and Data Processing Agreements (DPAs):
1. **Contract Review Bottlenecks**: In-house counsel spends 3 to 5 hours reviewing each standard vendor agreement, creating weeks of procurement delays for fast-moving sales and engineering teams.
2. **Hidden Liability Exposure**: Critical indemnification caps, unlimited liability clauses, non-standard governing laws, and aggressive payment terms are easily missed under reviewer fatigue.
3. **Data Privacy Non-Compliance**: Vendor contracts often lack mandatory GDPR Standard Contractual Clauses (SCCs) or CCPA service provider definitions, exposing the enterprise to regulatory fines up to 4% of global turnover.
4. **Negotiation Inconsistency**: Different attorneys redline the same vendor terms differently, leading to conflicting corporate legal precedents.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Legal Contract Review & Risk Remediation Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of contract submission events (`POST /webhook/legal/contract-review`), schema filtering for required contract metadata (`contract_id`, `vendor_name`, `contract_type`, `raw_text`), multi-branch Switch routing by contract type (NDA vs. MSA vs. DPA vs. SOW), and automated Slack alerting with risk status.
* **n8n Level 2 Architecture**: Custom JavaScript Code node executing clause segmentation, indemnification and liability clause extraction, contract risk scoring, sub-workflow legal redlining invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Contract Lifecycle Management (CLM) platforms (e.g., Ironclad / DocuSign CLM `POST /api/v1/records/{id}/redlines`) with Bearer OAuth2 authentication, query/body payloads, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **Corporate Legal Playbook & Standard Clause Library**, a **Sub-Workflow Escalation tool**, and a strict typed JSON Output Parser emitting line-item redlines and risk classifications.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/legal/contract-review"] --> FilterVal{"Filter Node<br>Validate Contract Payload"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchType{"Switch Node<br>Contract Type Routing"}
        SwitchType -- "MSA / DPA" --> HighRiskCard["Slack Legal Queue Alert<br>#legal-ops-triage"]
        SwitchType -- "Standard NDA" --> JSClauseSplit
        HighRiskCard --> JSClauseSplit
    end

    subgraph PreProc ["Phase 2: Clause Segmentation & Scoring (n8n Level 2)"]
        JSClauseSplit["JavaScript Code Node<br>- Split Raw Text into Clauses<br>- Detect High-Risk Liability Keywords<br>- Calculate Baseline Risk Score"]
    end

    subgraph AgentCore ["Phase 3: Legal Reasoning AI Agent (AI Agent Container)"]
        JSClauseSplit --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>Corporate Legal Playbook & Approved Clauses<br>(Similarity >= 0.78)"]
        AIAgent <--> SubTool["Sub-Workflow Tool<br>Trigger Legal Escalation Workflow"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Legal Review JSON Schema"]
    end

    subgraph PostAction ["Phase 4: CLM REST API Sync (API Integration)"]
        JSONParser --> IroncladSync["HTTP Request Node<br>Ironclad / DocuSign CLM REST API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#legal-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Ingest contract submission payloads (`POST /webhook/legal/contract-review`) with immediate 202 Accepted response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `contract_id`, `vendor_name`, `contract_type`, and `contract_text`. Reject missing keys with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by contract type: Output 0 for `MSA`, Output 1 for `DPA`, Output 2 for `NDA`, Output 3 for `SOW`.
* **Task 1.4: Notification**: Post structured metadata cards to Slack `#legal-ops-triage` for high-liability contract types.

#### Phase 2: Clause Segmentation & Risk Normalization (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Implement clause extraction, liability cap detection, and preliminary risk weight calculation:

```javascript
// n8n Level 2 Code Node: Legal Clause Segmenter & Risk Parser
const item = $input.first().json;
const text = item.contract_text || '';

// High-risk trigger patterns
const patterns = {
  unlimited_liability: /(unlimited liability|no cap on damages|shall not exceed 10x)/i,
  non_standard_jurisdiction: /(governing law shall be|jurisdiction of the courts of (?!delaware|new york|california|england))/i,
  ip_assignment: /(transfers all rights, title and interest|work made for hire|exclusive assignment)/i,
  auto_renewal: /(automatically renew(?:s)? for successive periods of|notice at least 90 days prior)/i
};

const clauses = text.split(/\n\s*\n/).filter(c => c.trim().length > 30);
const flaggedClauses = [];

clauses.forEach((clause, index) => {
  for (const [riskType, regex] of Object.entries(patterns)) {
    if (regex.test(clause)) {
      flaggedClauses.push({
        clause_index: index + 1,
        risk_category: riskType,
        excerpt: clause.trim().substring(0, 200) + '...'
      });
    }
  }
});

return [{
  json: {
    contract_id: item.contract_id,
    vendor_name: item.vendor_name,
    contract_type: item.contract_type,
    total_clauses: clauses.length,
    preliminary_risk_level: flaggedClauses.length > 2 ? 'HIGH' : flaggedClauses.length > 0 ? 'MEDIUM' : 'LOW',
    flagged_clauses: flaggedClauses,
    sanitized_contract_text: text
  }
}];
```

* **Task 2.2: Sub-Workflow Modularization (`Execute Workflow`)**: Connect child workflow `Sub_Escalate_High_Risk_Contract.json` to assign an emergency priority review task to General Counsel when risk is `HIGH`.

#### Phase 3: External CLM REST API Integration (API Integration)
* **Task 3.1: RESTful Redline Dispatch**: Call Ironclad / DocuSign CLM API (`POST /api/v1/records/{id}/redlines`) with Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff) to handle CLM API rate limits.

#### Phase 4: Autonomous Legal Review AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure the AI Agent container in `Tools Agent` mode with low temperature ($\le 0.1$) for zero legal hallucination.
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.contract_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing the **Corporate Legal Playbook & Standard Clause Library** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "contract_id": { "type": "string" },
    "overall_verdict": { "type": "string", "enum": ["APPROVE_AS_IS", "APPROVE_WITH_REDLINES", "REJECT_UNACCEPTABLE_RISK"] },
    "risk_score_100": { "type": "number", "minimum": 0, "maximum": 100 },
    "executive_legal_summary": { "type": "string" },
    "redline_recommendations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "clause_name": { "type": "string" },
          "problematic_text": { "type": "string" },
          "recommended_replacement_text": { "type": "string" },
          "fallback_position": { "type": "string" },
          "legal_justification": { "type": "string" }
        },
        "required": ["clause_name", "problematic_text", "recommended_replacement_text", "legal_justification"]
      }
    },
    "requires_gc_escalation": { "type": "boolean" }
  },
  "required": ["contract_id", "overall_verdict", "risk_score_100", "executive_legal_summary", "redline_recommendations", "requires_gc_escalation"]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Unacceptable Unlimited Liability Clause (High Risk)
```bash
curl -X POST "http://localhost:5678/webhook/legal/contract-review" \
  -H "Content-Type: application/json" \
  -d '{
    "contract_id": "CNT-2026-8801",
    "vendor_name": "CloudScale Analytics Inc.",
    "contract_type": "MSA",
    "contract_text": "Section 8. Limitation of Liability. IN NO EVENT SHALL VENDOR BE LIABLE FOR ANY DAMAGES. HOWEVER, CUSTOMER AGREES TO UNLIMITED LIABILITY FOR ANY BREACH OF CONFIDENTIALITY OR USE OF SERVICES.\n\nSection 12. Governing Law. This Agreement shall be governed by the laws of the Republic of Seychelles, without regard to conflict of law principles."
  }'
```
* **Expected Outcome**: Filter validates payload; Switch routes to MSA; JavaScript flags unlimited liability and non-standard jurisdiction; AI Agent queries Legal Playbook, replaces clause with standard mutual 1x annual fee cap, and sets `overall_verdict = "APPROVE_WITH_REDLINES"`.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 12: LEGAL CONTRACT REVIEW AGENT - GRADED RUBRIC                                           |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed payloads with HTTP 400          | [5 pts]             |
|    - Switch node routing by contract type + Slack legal triage alerting      | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node executing clause segmentation & risk parser| [8 pts]             |
|    - Regex-based liability cap and jurisdiction detection logic             | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (GC Escalation)         | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific Legal Counsel system prompt     | [7 pts]             |
|    - Low-temperature model (Temperature <= 0.1) for zero legal hallucination| [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - Corporate Legal Playbook Vector Store RAG tool (threshold >= 0.78)     | [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling GC escalation             | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling CLM API with Bearer OAuth2 Auth      | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #legal-dlq                    | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: CLM API tokens must use n8n Credentials or `$env.CLM_API_KEY`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Attorney-Client Privilege Leaks)**: Proprietary corporate trade secrets must not be exposed to unauthorized external search APIs.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

