# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 16: Clinical Trial Patient Recruitment & Protocol Matching Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 15: IT Helpdesk](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_15_Enterprise_IT_Helpdesk_and_Automated_Self_Healing_Agent.md) | **Project 16: Clinical Trials Agent** | [Project 17: Supply Chain PO](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_17_Autonomous_Supply_Chain_Procurement_and_PO_Negotiation_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 16: Clinical Trial Patient Recruitment & Protocol Matching Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-16** |
| **Industry Domain** | BioTech, Clinical Research Organizations (CRO), Life Sciences & Oncology Trials |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), Electronic Health Record (EHR) Webhooks, FDA Protocol Vector Store RAG, JS Biomarker & Lab Value Normalizer, ClinicalTrials.gov REST API, Protocol Matching ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Over 80% of global clinical trials fail to meet their participant enrollment deadlines:
1. **Critical Trial Delays**: Every day a Phase III oncology or rare-disease trial is delayed costs pharmaceutical sponsors over $1.5 million in lost patent exclusivity.
2. **Complex Protocol Inclusion/Exclusion Criteria**: Clinical research coordinators manually review 50-page protocol criteria (genomic biomarker status, prior chemotherapy regimens, organ function thresholds like eGFR and ANC) against patient medical charts.
3. **Severe Patient Diversity Gaps**: Traditional recruitment misses qualified candidates outside major academic research hospitals.
4. **HIPAA & GCP Compliance Violations**: Screening notes containing unredacted Protected Health Information (PHI) shared via unencrypted email violate HIPAA and FDA Good Clinical Practice (GCP) guidelines.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Clinical Trial Patient Recruitment & Protocol Matching Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of de-identified patient diagnostic summaries (`POST /webhook/clinical/patient-screening`), schema validation filter checking required clinical fields (`screening_id`, `age`, `primary_diagnosis`, `genomic_biomarkers`, `lab_results`), Switch node routing by therapeutic area (Oncology vs. Neurology vs. Cardiology vs. Immunology), and clinical trial investigator Slack alerting.
* **n8n Level 2 Architecture**: Custom JavaScript Code node normalizing laboratory units (converting $\text{mg/dL}$ to $\text{mmol/L}$, computing absolute neutrophil counts ANC), parsing biomarker mutations (`EGFR Exon 19 del`, `KRAS G12C`), sub-workflow oncologist review invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with National Clinical Trial Registries (e.g., ClinicalTrials.gov API v2 `GET /api/v2/studies?query.term={condition}`) with query parameterization, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **FDA Approved Clinical Trial Protocols & Criteria Matrices**, a **Sub-Workflow Investigator Referral tool**, and a strict typed JSON Output Parser emitting eligibility scores and criteria checklists.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/clinical/patient-screening"] --> FilterVal{"Filter Node<br>Validate Screening Payload"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchArea{"Switch Node<br>Therapeutic Area Routing"}
        SwitchArea -- "Oncology / Rare Disease" --> SlackAlert["Slack Investigator Alert<br>#clinical-trials-match"]
        SwitchArea -- "Cardiology / Other" --> JSLabNormalize
        SlackAlert --> JSLabNormalize
    end

    subgraph PreProc ["Phase 2: Biomarker & Lab Normalization (n8n Level 2)"]
        JSLabNormalize["JavaScript Code Node<br>- Normalize Lab Units (eGFR, ANC, ALT/AST)<br>- Parse Genomic Biomarker Status<br>- Check Baseline Age/Organ Function Thresholds"]
    end

    subgraph AgentCore ["Phase 3: Protocol Eligibility AI Agent (AI Agent Container)"]
        JSLabNormalize --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>FDA Trial Protocols & Inclusion/Exclusion Criteria<br>(Similarity >= 0.78)"]
        AIAgent <--> ReferralTool["Sub-Workflow Tool<br>Refer Qualified Patient to Principal Investigator"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Clinical Protocol Match JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Registry REST API Sync (API Integration)"]
        JSONParser --> TrialsGovAPI["HTTP Request Node<br>ClinicalTrials.gov REST API v2<br>- Query Params: Condition, Biomarker<br>- HTTP 429 Exponential Backoff"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#clinical-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/clinical/patient-screening` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `screening_id`, `age`, `primary_diagnosis`, `genomic_biomarkers`, and `lab_results`. Reject malformed records with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by therapeutic area: Output 0 (`ONCOLOGY`), Output 1 (`NEUROLOGY`), Output 2 (`CARDIOLOGY`), Output 3 (`IMMUNOLOGY`).
* **Task 1.4: Notification**: Post patient screening alert to Slack `#clinical-trials-match`.

#### Phase 2: Biomarker & Lab Normalization (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Normalize laboratory values and calculate critical safety organ function thresholds:

```javascript
// n8n Level 2 Code Node: Clinical Lab Normalizer & Biomarker Parser
const item = $input.first().json;

const labs = item.lab_results || {};
const egfr = parseFloat(labs.egfr) || 0; // Kidney function (threshold >= 60 mL/min)
const anc = parseFloat(labs.anc) || 0;   // Absolute Neutrophil Count (threshold >= 1.5 x 10^9/L)
const platelets = parseFloat(labs.platelets) || 0; // Threshold >= 100,000 / uL
const ecog = parseInt(item.ecog_performance_status) ?? 1;

// Organ safety clearance
const organClearance = egfr >= 60 && anc >= 1.5 && platelets >= 100000;
const ecogEligible = ecog <= 1; // Most phase II/III trials require ECOG 0 or 1

// Extract normalized biomarkers array
const biomarkers = Array.isArray(item.genomic_biomarkers) 
  ? item.genomic_biomarkers.map(b => b.toUpperCase().trim()) 
  : [];

return [{
  json: {
    screening_id: item.screening_id,
    therapeutic_area: item.therapeutic_area,
    primary_diagnosis: item.primary_diagnosis,
    age: item.age,
    ecog_status: ecog,
    normalized_biomarkers: biomarkers,
    organ_safety_clearance: organClearance,
    ecog_eligible: ecogEligible,
    baseline_safety_pass: organClearance && ecogEligible,
    exclusion_risks: !organClearance ? ['ORGAN_FUNCTION_FAIL_LABS'] : []
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_Investigator_Patient_Referral.json` when `baseline_safety_pass` is true.

#### Phase 3: Clinical Trial Registry REST API Integration (API Integration)
* **Task 3.1: RESTful Trial Search**: Call ClinicalTrials.gov API v2 (`GET /api/v2/studies`) with query parameters:
  * `query.cond`: `{{ $json.primary_diagnosis }}`
  * `filter.overallStatus`: `RECRUITING`
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff).

#### Phase 4: Autonomous Protocol Matching AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.1$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.screening_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **Phase II/III Clinical Trial Protocols & Genomic Inclusion/Exclusion Criteria** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "screening_id": { "type": "string" },
    "match_eligibility_verdict": {
      "type": "string",
      "enum": ["HIGHLY_ELIGIBLE", "POTENTIALLY_ELIGIBLE_REQUIRES_CONFIRMATION", "INELIGIBLE_EXCLUSION_CRITERIA_MET"]
    },
    "eligibility_confidence_score": { "type": "number", "minimum": 0, "maximum": 1 },
    "matched_protocol_nct_id": { "type": "string" },
    "inclusion_criteria_satisfied": {
      "type": "array",
      "items": { "type": "string" }
    },
    "exclusion_criteria_violated": {
      "type": "array",
      "items": { "type": "string" }
    },
    "principal_investigator_briefing": { "type": "string" }
  },
  "required": [
    "screening_id",
    "match_eligibility_verdict",
    "eligibility_confidence_score",
    "matched_protocol_nct_id",
    "inclusion_criteria_satisfied",
    "principal_investigator_briefing"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Non-Small Cell Lung Cancer EGFR Positive Candidate (High Match)
```bash
curl -X POST "http://localhost:5678/webhook/clinical/patient-screening" \
  -H "Content-Type: application/json" \
  -d '{
    "screening_id": "SCR-2026-3301",
    "therapeutic_area": "ONCOLOGY",
    "primary_diagnosis": "Non-Small Cell Lung Cancer (Stage IV)",
    "age": 58,
    "ecog_performance_status": 1,
    "genomic_biomarkers": ["EGFR Exon 19 Deletion", "PD-L1 45%"],
    "lab_results": {
      "egfr": 78,
      "anc": 2.8,
      "platelets": 185000
    }
  }'
```
* **Expected Outcome**: Filter passes; JavaScript verifies organ function and ECOG status; AI Agent matches trial `NCT05498831` (EGFR TKI protocol); returns `match_eligibility_verdict = "HIGHLY_ELIGIBLE"`; sub-workflow alerts Principal Investigator.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 16: CLINICAL TRIAL MATCHING AGENT - GRADED RUBRIC                                         |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed records with HTTP 400           | [5 pts]             |
|    - Switch node routing by therapeutic area + Slack notification           | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node executing lab unit & biomarker parsing     | [8 pts]             |
|    - Organ safety clearance & ECOG criteria validation logic                | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (PI Referral)           | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific Clinical Research Scientist     | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.1)                  | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - FDA Clinical Trial Protocols Vector Store RAG tool (threshold >= 0.78) | [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling PI referral               | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling ClinicalTrials.gov API v2            | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #clinical-dlq                 | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: Registry or EHR API tokens must use n8n Credentials or `$env.EHR_TOKEN`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero HIPAA PHI Leaks)**: Patient names, social security numbers, or unredacted medical record numbers must never enter public LLM prompts.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

