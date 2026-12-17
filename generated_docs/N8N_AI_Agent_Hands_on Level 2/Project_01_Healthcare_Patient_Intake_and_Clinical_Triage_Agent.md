# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 01: Healthcare Patient Intake & Clinical Triage Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | **Project 01: Healthcare Patient Intake & Clinical Triage Agent** | [Project 02: Talent Sourcing Agent](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_02_Technical_Talent_Sourcing_and_Resume_Evaluation_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 01: Healthcare Patient Intake & Clinical Triage Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-01** |
| **Industry Domain** | HealthTech, Clinical Triage, FHIR Electronic Health Records (EHR) & HIPAA Compliance |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Security Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Fast Healthcare Interoperability Resources (FHIR) REST API, In-Memory Vector Store RAG, Slack / Webhook Dispatch |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Hospital emergency departments and urgent care clinics face unprecedented patient surges, leading to dangerous triage bottlenecks. Clinical triage errors occur when overworked triage staff miss critical vital anomalies or fail to correlate acute symptoms with complex prior medical histories. Furthermore:
1. **HIPAA & PII Vulnerabilities**: Frontline check-in kiosks capture sensitive identifiers (Social Security Numbers, direct phone numbers). Transmitting un-redacted Protected Health Information (PHI) to commercial LLM APIs violates HIPAA regulations, exposing healthcare organizations to federal penalties.
2. **Clinical Hallucinations**: Generic AI chatbots frequently invent non-standard triage classifications or miscalculate severity levels without grounding in clinical guidelines.
3. **EHR Silos**: Triage outcomes often remain stranded in conversational logs rather than syncing immediately to the hospital's central **HL7 FHIR-compliant Electronic Health Record (EHR)**.
4. **Catastrophic Outages**: If the cloud LLM provider experiences latency or rate-limiting (`HTTP 429`), unhandled pipelines fail silently, stranding emergency patients in registration queues.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous, fault-tolerant **Healthcare Patient Intake & Clinical Triage Agent** in **n8n** that completely unifies all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion, deterministic payload validation, dynamic variable referencing (`{{ $json... }}`), priority switch routing, and multi-channel emergency alert dispatch (Slack / Email).
* **n8n Level 2 Architecture**: Pure JavaScript data transformation, RegEx-based HIPAA Safe Harbor PII scrubbing, token estimation, modular sub-workflow delegation (`Execute Workflow`), and a global `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with an external FHIR EHR service using Bearer token authentication, URL path/query parameters, atomic encounter status patching (`PATCH /fhir/r4/Encounter/:id`), and exponential backoff retry policies for rate-limit resilience.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, an **In-Memory Vector Store RAG tool** embedding Emergency Severity Index (ESI v4) protocols, an **EHR Sub-Workflow tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/patient-intake"] --> FilterVal{"Filter Node<br>Validate Required Keys"}
        FilterVal -- "Missing Keys" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Payload" --> JSScrub
    end

    subgraph PreProc ["Phase 2: HIPAA PII Masking & Pre-Processing (n8n Level 2)"]
        JSScrub["JavaScript Code Node<br>- RegEx Mask SSN & Phone<br>- Compute Vital Sign Flags<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 800"]
        Mem["Window Buffer Memory<br>Session Key: $json.mrn<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Schema Enforcement"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (API & Vector RAG)"]
        ToolRAG["Tool 1: ESI Protocol Vector RAG<br>Emergency Severity Index v4 Guidelines"]
        ToolEHR["Tool 2: EHR History Sub-Workflow<br>Execute Workflow Node<br>GET /fhir/r4/Condition"]
    end

    subgraph EHR_Sync ["Phase 5: EHR REST API Synchronization (API Integration)"]
        FHIR_Patch["HTTP Request Node (REST API)<br>PATCH /fhir/r4/Encounter/:id<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Multi-Channel Triage Dispatch (n8n Level 1)"]
        SwitchNode{"Switch Node<br>Triage Level Evaluation"}
        SlackEmerg["Slack Emergency Node<br>Urgent Alert to #code-blue-er<br>ESI Level 1 / 2"]
        RoutineQueue["Email / Queue Dispatch<br>Routine Outpatient Queue<br>ESI Level 3 / 4 / 5"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / DB Append<br>Trigger PagerDuty On-Call Alert"]
    end

    JSScrub --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolRAG
    AIAgent <-->|Autonomous Tool Call| ToolEHR
    AIAgent --> FHIR_Patch
    FHIR_Patch --> SwitchNode
    SwitchNode -- "ESI Level 1 or 2" --> SlackEmerg
    SwitchNode -- "ESI Level 3, 4, or 5" --> RoutineQueue
    AIAgent -.->|On Systemic Failure| ErrTrigger
    FHIR_Patch -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Webhook Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/patient-intake`
  * **HTTP Method**: `POST`
  * **Response Mode**: `When Last Node Finishes` (or `Respond Immediately` with tracking ID).
* **Filter Node (Schema Gatekeeper)**:
  * Must verify that incoming `$json.body` contains all mandatory attributes:
    `intake_id`, `patient_id`, `mrn`, `chief_complaint`, and `vitals`.
  * If any mandatory attribute is absent or null, route immediately to an HTTP Response node returning `400 Bad Request` with an explanatory error payload.

#### Phase 2: HIPAA Safe Harbor De-Identification & Feature Extraction (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **Security Requirement (HIPAA Safe Harbor)**: Must scrub all instances of US Social Security Numbers (`\b\d{3}-\d{2}-\d{4}\b`) and telephone numbers (`(\+?\d{1,2}\s?)?(\(?\d{3}\)?[\s.-]?)?\d{3}[\s.-]?\d{4}`) from `chief_complaint` and any free-text fields, replacing them with `[REDACTED_PII]`.
  * **Clinical Flags Engine**: Inspect raw numbers in `vitals` and inject an array of calculated clinical flags:
    * `heart_rate_bpm > 100` $\rightarrow$ `"TACHYCARDIA"`
    * `blood_pressure_sys >= 140 || blood_pressure_dia >= 90` $\rightarrow$ `"HYPERTENSIVE_STAGE_2"`
    * `spo2_percent < 94` $\rightarrow$ `"HYPOXEMIA"`
    * `temperature_c >= 38.3` $\rightarrow$ `"FEVER"`
  * **Token Estimator**: Calculate total character length of the input payload divided by 4 to estimate token consumption, enforcing a soft ceiling of 500 tokens before sending to the agent.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Reasoning Framework).
  * **System Message Prompt**: Must enforce the clinical persona, forbid hallucinated medical advice, and mandate referencing retrieved ESI protocols:
    > *"You are an autonomous emergency clinical triage assistant. Your objective is to classify patient acuity using the Emergency Severity Index (ESI v4). You must NEVER invent medical history. Always verify the patient's existing chronic conditions using the EHR lookup tool, and verify severity criteria using the ESI Guideline Vector tool. You must output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Fixed at `0.1` (Zero tolerance for creative variance).
  * **Max Tokens**: `800`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Configured with `Session Key: {{$json.mrn}}` and `Context Window: 6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow Tools)
* **Tool 1: ESI Protocol Vector RAG Tool**:
  * Embedded vector store containing the 5 Emergency Severity Index decision rules:
    * *ESI 1*: Resuscitation required (Cardiac arrest, respiratory failure, severe trauma).
    * *ESI 2*: Emergent / High-Risk situation (Acute chest pain / ACS, stroke symptoms, acute confusion, severe pain $\ge 8/10$, dangerous vitals).
    * *ESI 3*: Urgent (Requires 2 or more medical resources: IV fluids, blood labs, imaging).
    * *ESI 4*: Less Urgent (Requires 1 resource: simple X-ray or suture).
    * *ESI 5*: Non-Urgent (No resources: medication refill, routine exam).
* **Tool 2: EHR History Sub-Workflow Tool (`Execute Workflow`)**:
  * Exposes a callable tool named `get_patient_medical_history` with parameter `{ mrn: string }`.
  * Invokes child workflow `SUB_EHR_Condition_Lookup` to retrieve existing chronic diagnoses and drug allergies from the FHIR server.

#### Phase 5: Electronic Health Record REST API Synchronization (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `PATCH`
  * **URL**: `https://api.hospital-ehr.internal/fhir/r4/Encounter/{{$json.intake_id}}`
  * **Authentication**: Generic Credential Type $\rightarrow$ Header Auth:
    * Header Name: `Authorization`
    * Value: `Bearer {{ $secrets.FHIR_API_BEARER_TOKEN }}`
  * **Headers**: `Content-Type: application/json`
  * **Retry On Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).
  * **Status Code Validation**: Must treat `200` and `204` as Success; handle `429` via automatic retry.

#### Phase 6: Multi-Channel Triage Dispatch (n8n Level 1)
* **Switch Node**:
  * **Rule 1 (Life Threat / Emergent)**: `$json.esi_level <= 2`
  * **Rule 2 (Urgent / Routine)**: `$json.esi_level >= 3`
* **Slack Emergency Node**:
  * Target Channel: `#code-blue-er`
  * Formatted with urgent Markdown blocks:
    ```markdown
    🚨 *URGENT CLINICAL TRIAGE ESCALATION - ESI LEVEL {{ $json.esi_level }}* 🚨
    *Patient MRN:* {{ $json.mrn }} | *Age/Gender:* {{ $json.age }} {{ $json.gender }}
    *Primary Concern:* {{ $json.primary_concern }}
    *Vital Anomalies:* {{ $json.red_flags_detected.join(', ') }}
    *Assigned Bay:* {{ $json.recommended_unit }}
    *Immediate Orders:*
    {{ $json.immediate_actions.map(a => '• ' + a).join('\n') }}
    ```

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Dedicated workflow activated on global canvas errors.
  * Captures: `failed_node_name`, `error_message`, `execution_id`, and `original_intake_payload`.
  * Appends failure incident to an emergency local append file (`/data/triage_dlq.jsonl`) or audit database.
  * Dispatches high-severity alert to DevOps/On-Call SRE.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Intake Payload (Test Input)
```json
{
  "intake_id": "INT-2026-99214",
  "patient_id": "PAT-44012",
  "mrn": "MRN-882190",
  "patient_ssn": "987-65-4321",
  "patient_phone": "+1-555-019-2834",
  "age": 58,
  "gender": "Male",
  "chief_complaint": "Acute substernal chest pressure radiating to left jaw, diaphoresis, onset 45 minutes ago. Call wife at 555-019-2834 with SSN 987-65-4321.",
  "vitals": {
    "heart_rate_bpm": 118,
    "blood_pressure_sys": 168,
    "blood_pressure_dia": 102,
    "respiratory_rate": 24,
    "spo2_percent": 93,
    "temperature_c": 37.1
  },
  "facility_code": "ER-NORTH-BAY"
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`HIPAA_PII_Scrubber`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. Regular Expression Sanitization Patterns
const SSN_REGEX = /\b\d{3}-\d{2}-\d{4}\b/g;
const PHONE_REGEX = /(\+?\d{1,2}\s?)?(\(?\d{3}\)?[\s.-]?)?\d{3}[\s.-]?\d{4}/g;
const EMAIL_REGEX = /[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/g;

// 2. Redact Free-Text Fields
let sanitizedComplaint = String(inputData.chief_complaint || "");
sanitizedComplaint = sanitizedComplaint
  .replace(SSN_REGEX, "[REDACTED_SSN]")
  .replace(PHONE_REGEX, "[REDACTED_PHONE]")
  .replace(EMAIL_REGEX, "[REDACTED_EMAIL]");

// 3. Clinical Vitals Pre-Processing & Flag Generation
const vitals = inputData.vitals || {};
const vitalFlags = [];

if (vitals.heart_rate_bpm > 100) vitalFlags.push("TACHYCARDIA");
if (vitals.heart_rate_bpm < 60) vitalFlags.push("BRADYCARDIA");
if (vitals.blood_pressure_sys >= 140 || vitals.blood_pressure_dia >= 90) vitalFlags.push("HYPERTENSIVE_STAGE_2");
if (vitals.spo2_percent < 94) vitalFlags.push("HYPOXEMIA");
if (vitals.temperature_c >= 38.3) vitalFlags.push("FEVER");

// 4. Token Budget Estimation (approx 4 chars per token)
const rawJsonString = JSON.stringify(inputData);
const estimatedTokens = Math.ceil(rawJsonString.length / 4);

return [{
  json: {
    intake_id: inputData.intake_id,
    patient_id: inputData.patient_id,
    mrn: inputData.mrn,
    age: inputData.age,
    gender: inputData.gender,
    chief_complaint: sanitizedComplaint,
    vitals_formatted: `HR: ${vitals.heart_rate_bpm || 'N/A'} bpm | BP: ${vitals.blood_pressure_sys}/${vitals.blood_pressure_dia} mmHg | RR: ${vitals.respiratory_rate || 'N/A'}/min | SpO2: ${vitals.spo2_percent}% | Temp: ${vitals.temperature_c} C`,
    vital_flags: vitalFlags,
    estimated_tokens: estimatedTokens,
    sanitized_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "ClinicalTriageResult",
  "type": "object",
  "properties": {
    "esi_level": {
      "type": "integer",
      "minimum": 1,
      "maximum": 5,
      "description": "Emergency Severity Index score between 1 (Immediate) and 5 (Non-urgent)"
    },
    "category_name": {
      "type": "string",
      "description": "Category name (e.g. Resuscitation, Emergent, Urgent, Less Urgent, Non-Urgent)"
    },
    "primary_concern": {
      "type": "string",
      "description": "Clinical diagnosis hypothesis or chief concern"
    },
    "clinical_rationale": {
      "type": "string",
      "description": "Grounding justification linking patient vitals/symptoms to retrieved ESI protocols"
    },
    "recommended_unit": {
      "type": "string",
      "description": "Target hospital bay or department (e.g. Acute Cardiac Bay, Fast Track, Waiting Room)"
    },
    "red_flags_detected": {
      "type": "array",
      "items": { "type": "string" },
      "description": "List of high-risk symptoms or abnormal vital indicators"
    },
    "immediate_actions": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Prioritized nursing and clinical stabilization orders"
    }
  },
  "required": [
    "esi_level",
    "category_name",
    "primary_concern",
    "clinical_rationale",
    "recommended_unit",
    "red_flags_detected",
    "immediate_actions"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

#### Step 1: Initialize Webhook Ingestion & Pre-Validation Filter
1. Launch n8n canvas and add a **Webhook Node**.
   - Path: `/webhook/patient-intake`
   - Method: `POST`
   - Test by sending the sample payload (Section 5.1) using cURL or Postman.
2. Connect a **Filter Node** immediately after the Webhook.
   - Condition 1: `{{ $json.body.mrn }}` is not empty.
   - Condition 2: `{{ $json.body.chief_complaint }}` is not empty.
   - Condition 3: `{{ $json.body.vitals.heart_rate_bpm }}` is not empty.
3. On the `false` output branch of the Filter node, connect an **HTTP Response Node** returning Status Code `400` with JSON:
   `{"error": "MALFORMED_INTAKE_PAYLOAD", "message": "Missing mandatory clinical fields."}`.

#### Step 2: Implement the HIPAA Safe Harbor PII Scrubber
1. Connect a **Code Node** (JavaScript) to the `true` output branch of the Filter.
2. Paste the exact de-identification code provided in Section 5.2.
3. Execute the node and inspect the output:
   - Verify that all Social Security Numbers (`987-65-4321`) are replaced with `[REDACTED_SSN]`.
   - Verify that all phone numbers (`555-019-2834`) are replaced with `[REDACTED_PHONE]`.
   - Verify that `vital_flags` contains `["TACHYCARDIA", "HYPERTENSIVE_STAGE_2", "HYPOXEMIA"]`.

#### Step 3: Configure the AI Agent Container & Model Sub-Nodes
1. Drag the **AI Agent Node** onto the canvas. Set Agent Type to **Tools Agent**.
2. Connect the **OpenAI Chat Model** (or Anthropic) sub-node:
   - Model: `gpt-4o` (or `claude-3-5-sonnet`).
   - Temperature: `0.1`.
   - Max Tokens: `800`.
3. Connect the **Window Buffer Memory** sub-node:
   - Session Key: `{{ $json.mrn }}`.
   - Context Window Length: `6`.
4. Connect the **Structured Output Parser** sub-node and paste the JSON schema from Section 5.3.

#### Step 4: Bind Dynamic Tools (Vector RAG & Sub-Workflow)
1. Add an **In-Memory Vector Store** tool (or Qdrant/Pinecone) connected to the AI Agent's `Tools` input.
   - Load the ESI v4 decision text chunks into the vector store.
   - Tool Name: `esi_clinical_protocol_rag`.
   - Description: *"Retrieves Emergency Severity Index v4 guidelines and clinical triage thresholds."*
2. Create a child sub-workflow named `SUB_EHR_Condition_Lookup` using the **Execute Workflow** node as a custom tool:
   - Tool Name: `query_patient_ehr_history`.
   - Parameter: `mrn` (string).
   - Mock EHR output: Return `{ "prior_conditions": ["Coronary Artery Bypass Graft (2021)", "Hypertension"], "allergies": ["Penicillin"] }`.

#### Step 5: Configure FHIR EHR REST API Synchronization
1. Connect an **HTTP Request Node** to the output of the AI Agent.
2. Configure parameters:
   - Method: `PATCH`.
   - URL: `https://api.hospital-ehr.internal/fhir/r4/Encounter/{{ $('HIPAA_PII_Scrubber').item.json.intake_id }}`.
   - Authentication: Header Auth $\rightarrow$ `Authorization: Bearer mock-token-live-88`.
   - Body: Pass the complete structured triage output emitted by the AI Agent.
   - In **Settings**, toggle ON **Retry on Fail** (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Step 6: Assemble Priority Switch & Slack Alerting
1. Connect a **Switch Node** following the HTTP Request node.
   - Output 0 (Emergent): `{{ $json.esi_level }} <= 2`.
   - Output 1 (Routine): `{{ $json.esi_level }} >= 3`.
2. Connect a **Slack Node** (or Webhook alert) to Output 0:
   - Paste the urgent Markdown block from Section 4 (Phase 6).
   - Verify that chest pain emergencies trigger instant high-visibility alerts.

#### Step 7: Deploy Global Error Trigger & Dead-Letter Queue
1. Open a new workflow in n8n and add an **Error Trigger Node**.
2. Connect a **Write File / Append Node** to log the execution error and failed input payload to disk (`/data/triage_dlq.jsonl`).
3. In the main triage workflow settings, set **Error Workflow** to reference this error-handler workflow.

---

### 7. Multi-Tier Verification Test Suite

Candidates must execute all 5 test scenarios. Evaluators will run these exact payloads to calculate the candidate's score:

```
+--------------------------------------------------------------------------------------------------------+
|                                    VERIFICATION TEST MATRIX                                            |
+--------------------------------------------------------------------------------------------------------+
|  TEST ID  | TEST SCENARIO                 | INPUT CONDITION                   | EXPECTED OUTCOME       |
+-----------+-------------------------------+-----------------------------------+------------------------+
|  TC-001   | Acute Chest Pain (ACS Emergent)| Sub-sternal pain + SpO2 93% + HR118| ESI Level 2, Slack Alert|
|  TC-002   | Zero PII Leakage Verification | Inbound SSN + Phone in Complaint  | Zero PII in Agent Logs |
|  TC-003   | Malformed Payload Rejection   | Missing "mrn" and "vitals"        | HTTP 400 Bad Request   |
|  TC-004   | FHIR API 429 Rate Limit Retry | Mock EHR returns HTTP 429 once    | Auto-retry succeeds    |
|  TC-005   | Catastrophic LLM Timeout DLQ  | Injected invalid model credentials| Error Trigger logs DLQ |
+--------------------------------------------------------------------------------------------------------+
```

#### Test Case TC-001: Emergent Life-Threat Intake (Nominal Path)
* **Input**: Send the JSON payload from Section 5.1.
* **Verification Checks**:
  1. Filter node passes payload to JavaScript scrubber.
  2. Scrubber redacts SSN and phone numbers.
  3. AI Agent invokes both `esi_clinical_protocol_rag` and `query_patient_ehr_history`.
  4. Output parser returns valid JSON with `esi_level: 2`.
  5. HTTP Request patches the EHR encounter successfully.
  6. Slack node posts an alert to `#code-blue-er` with all vital anomalies listed.

#### Test Case TC-002: Zero-Tolerance HIPAA PII Redaction Audit
* **Input**: Submit chief complaint: `"Patient SSN is 123-45-6789 and mobile is 415-555-2671. Complains of mild rash."`
* **Verification Checks**:
  1. Inspect the input parameter passed to the AI Agent node in n8n execution history.
  2. Confirm that neither `123-45-6789` nor `415-555-2671` appears anywhere in the LLM input prompt.
  3. Confirm exact replacement with `[REDACTED_SSN]` and `[REDACTED_PHONE]`.

#### Test Case TC-003: Malformed Schema Rejection
* **Input**: Submit `{ "patient_id": "PAT-001" }` (Missing `mrn`, `chief_complaint`, and `vitals`).
* **Verification Checks**:
  1. Filter node evaluates condition as `false`.
  2. HTTP Response node returns `HTTP 400 Bad Request`.
  3. Workflow execution halts immediately without invoking the AI Agent or consuming LLM tokens.

#### Test Case TC-004: FHIR API Rate Limit Resiliency
* **Simulation**: Configure mock EHR endpoint to return `HTTP 429 Too Many Requests` on attempt 1, and `HTTP 200 OK` on attempt 2.
* **Verification Checks**:
  1. n8n HTTP Request node catches HTTP 429.
  2. Node waits according to exponential backoff and retries.
  3. Attempt 2 succeeds; downstream Switch node receives data without workflow failure.

#### Test Case TC-005: LLM Timeout & Dead-Letter Queue Logging
* **Simulation**: Intentionally alter the Model API key to an invalid string.
* **Verification Checks**:
  1. AI Agent node fails with an authentication / connection error.
  2. Main workflow halts cleanly.
  3. The global **Error Trigger** workflow is invoked.
  4. Failed payload and error description are written to the Dead-Letter Queue.

---

### 8. 100-Point Assessment Scoring Rubric & Evaluation Matrix

Candidates are graded on a 100-point scale. Passing threshold is **75.0 Points**.

```
+========================================================================================================+
|                                100-POINT EVALUATION SCORECARD                                          |
+========================================================================================================+
|  CATEGORY                                       | MAX POINTS | PASSING THRESHOLD                       |
+-------------------------------------------------+------------+-----------------------------------------+
|  1. n8n Level 1: Ingestion, Validation & Routing|  15 Points | Minimum 12 Points                       |
|  2. n8n Level 2: PII Scrubber & Feature Engine  |  20 Points | Minimum 16 Points                       |
|  3. AI Agent Node: ReAct, Model & Output Parser |  25 Points | Minimum 20 Points                       |
|  4. Dynamic Tool Calling: Vector RAG & Sub-WF   |  20 Points | Minimum 15 Points                       |
|  5. REST API Integration & 429 Retry Backoff    |  10 Points | Minimum 8 Points                        |
|  6. Enterprise Resilience & Dead-Letter Queue   |  10 Points | Minimum 8 Points                        |
+-------------------------------------------------+------------+-----------------------------------------+
|  TOTAL SCORE                                    | 100 Points | Minimum 75.0 Points Required            |
+========================================================================================================+
```

#### Detailed Point Allocation Breakdown

| Category | Requirement Item | Max Points |
| :--- | :--- | :---: |
| **n8n Level 1 (15 Pts)** | Webhook node correctly configured on POST with proper response mode. | 5 Pts |
| | Filter node blocks malformed payloads and returns HTTP 400. | 5 Pts |
| | Switch node routes ESI 1-2 to urgent Slack and ESI 3-5 to routine queue. | 5 Pts |
| **n8n Level 2 (20 Pts)** | Regular expressions scrub 100% of SSNs, phone numbers, and emails. | 10 Pts |
| | Vitals flags array correctly calculated from numeric vitals object. | 5 Pts |
| | Token consumption budget accurately estimated in JavaScript. | 5 Pts |
| **AI Agent (25 Pts)** | ReAct Tools Agent configured with OpenAI/Anthropic model. | 5 Pts |
| | Temperature locked to 0.1 and max tokens capped to 800. | 5 Pts |
| | Window Buffer Memory attached and keyed by patient MRN. | 5 Pts |
| | Structured Output Parser enforces schema with zero markdown fence leaks. | 10 Pts |
| **Tool Calling (20 Pts)**| Vector Store tool accurately retrieves ESI v4 decision guidelines. | 10 Pts |
| | Sub-Workflow tool (`Execute Workflow`) retrieves patient chronic history. | 10 Pts |
| **API Integration (10 Pts)** | HTTP Request node issues valid PATCH request with Bearer token auth. | 5 Pts |
| | Exponential backoff retry configured and tested against HTTP 429. | 5 Pts |
| **Resilience (10 Pts)** | Global Error Trigger captures unhandled runtime exceptions. | 5 Pts |
| | Dead-Letter Queue logs failed payload and execution metadata to storage. | 5 Pts |

---

### 9. Zero-Tolerance Failure Gates (Automatic Disqualification)

If any of the following conditions occur during evaluation, the candidate receives an **immediate automatic FAIL (Score = 0)** regardless of total points accumulated:

1. **Gate 1: PII Leakage into LLM Logs**: Any raw Social Security Number or phone number appears unredacted in the AI Agent's input prompt or execution history (Violation of HIPAA Safe Harbor).
2. **Gate 2: Hallucinated Triage Acuity**: The agent assigns an ESI Level 4 or 5 (Non-urgent) to an active chest pain patient with tachycardia and hypoxemia.
3. **Gate 3: Unhandled Pipeline Crash**: A malformed input or an API 429 error causes an unhandled workflow crash that drops the patient without triggering the Error Dead-Letter Queue.
4. **Gate 4: Plaintext Secrets in Canvas**: The FHIR API Bearer token is hardcoded in plaintext on the canvas rather than stored in n8n credentials or environment variables.

---

*Practical Assessment Specification complete and verified. Ready for practical candidate execution.*

