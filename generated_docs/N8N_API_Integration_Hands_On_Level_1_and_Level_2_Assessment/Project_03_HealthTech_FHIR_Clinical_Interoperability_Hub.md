# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: HealthTech HL7/FHIR Clinical Interoperability & Lab Routing Hub (FHIR-Bridge)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 02: SOAR-Mesh](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_Requirement_Cybersecurity_SOAR_and_Zero_Trust_Quarantine_Mesh.md) | **Project 03: FHIR-Bridge** | [Project 04: Freight-Sync](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_04_Global_Maritime_Freight_and_Customs_Orchestrator.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: HealthTech HL7/FHIR Clinical Interoperability & Lab Routing Hub (FHIR-Bridge) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-HLTH-PRJ-03** |
| **Industry Domain** | HealthTech, Hospital Clinical Interoperability, Diagnostic Labs & SMART-on-FHIR R4 |
| **Difficulty Level** | Very Hard (Multi-Protocol Clinical Orchestration, CKD-EPI Math, HL7 Parsing & FHIR CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | Healthcare Integration Engineers, HL7/FHIR API Developers, Enterprise Automation Architects |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN SPECIFICATION
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, HTTP Request, Code, Merge, Split in Batches, Wait
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or local Docker) with full DDL schema
 [3] API TESTING SUITE : Postman Desktop Client (Exported Collection v2.1 with parameterized tests)
 [4] CRYPTOGRAPHIC LIB : Node.js "crypto" module inside n8n Code nodes (HMAC, timingSafeEqual, SHA-256)
 [5] MULTI-PROTOCOL    : GraphQL Patient Directory Mock + FHIR R4 REST Mock + Lab Webhook Intake
 [6] CLINICAL PARSER   : n8n native "Extract from File" (Binary PDF Pathology Lab Result Extraction)
 [7] CLINICAL ALERTS   : Slack Webhook / Teams (#clinical-panic-values) & Gmail SMTP (Physician Reports)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Attending Physician Order Override Gate)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Multi-hospital healthcare networks integrate dozens of third-party diagnostic laboratories, legacy HL7 v2 instrumentation, and cloud Electronic Health Record (EHR) systems:
1. **Unverified Lab Webhook Ingestion & Replay Risks:** External lab networks push diagnostic telemetry over public HTTP endpoints. Without constant-time HMAC-SHA256 verification and replay-window protection, spoofed or replayed lab results can overwrite patient charts and trigger inappropriate clinical interventions.
2. **Multi-Protocol Clinical Silos (GraphQL + FHIR R4 REST + Binary PDF):** Patient allergy profiles and active encounters reside in an enterprise **GraphQL Directory**, clinical chart updates require strict **FHIR R4 REST CRUD** calls (`POST`, `PUT`, `PATCH`, `DELETE`), and reference pathology panels arrive as **binary PDF diagnostic reports** alongside pipe-delimited HL7 v2 observation segments.
3. **Deterministic Renal & Critical Panic-Value Calculations:** Relying on manual chart review or non-deterministic AI estimates to compute Estimated Glomerular Filtration Rate (**CKD-EPI 2021 eGFR**) or **Serum Anion Gap** leads to dangerous nephrotoxic medication dosing errors.
4. **SMART-on-FHIR OAuth2 Token Stampedes & Rate Throttling:** Hospital EHR APIs enforce aggressive per-minute quotas (HTTP 429) and short-lived OAuth2 tokens. Concurrent lab bursts cause token refresh race conditions (Thundering Herd), locking out the EHR interface engine.
5. **Unilateral Medication Discontinuation Hazard:** Automatically discontinuing a patient's active inpatient prescription upon detecting acute kidney injury without an Attending Physician Human-in-the-Loop (HITL) sign-off violates clinical governance protocols.

#### 2.2 The Automation Solution
Candidates must engineer **FHIR-Bridge** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` over raw webhook buffers.
  2. **Bi-Directional Replay Window ($\pm 300\text{s}$)** & **In-Memory Idempotency Mutex** in `$getWorkflowStaticData('global')`.
  3. **CKD-EPI 2021 Race-Free eGFR Equation & Serum Anion Gap Math** implemented deterministically in JavaScript.
  4. **HL7 v2 `OBX` Pipe-Delimited Segment Parser** verifying lab values against extracted Binary PDF checksums.
  5. **SMART-on-FHIR OAuth2 Client Credentials Lifecycle Mutex** with 60-second safety buffer preventing concurrent token refreshes.
  6. **RFC 5988 `Link` Header Cursor Pagination** with Base64 cursor decoding, adaptive token-bucket Wait pacing, HTTP 429 jittered backoff, and Hot 503 failover to Secondary EHR.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Lab Result Webhook POST /v1/fhir/lab-ingest] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Clock Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh Timestamp| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Order Hash| X3[Drop Duplicate & Log Audit]
    E -->|Unique Lab Order| F[Phase 3: Upstream GraphQL Patient & Allergy Query]
    F --> G[Phase 4: Binary PDF Pathology Extraction + Luxon UTC]
    G --> H[Phase 5: CKD-EPI 2021 eGFR, Anion Gap, HL7 OBX & +E.164 Hygiene]
    H --> I{Phase 6: Clinical Acuity Triage Matrix}
    I -->|eGFR < 30 or Critical Potassium| J[Phase 7: Mandatory Attending Physician HITL Gate]
    I -->|Routine Abnormal / Normal| K[Phase 8: Paginated Historical Lab Feed Harvester]
    J -->|Physician Clicks APPROVE HOLD| L[Phase 9: Coordinated FHIR R4 REST CRUD Calls]
    J -->|Physician Overrides| M[Log Physician Override to PostgreSQL]
    L -->|POST /Observation| L1[POST Create FHIR Observation]
    L -->|PUT /DiagnosticReport| L2[PUT Upsert Diagnostic Report]
    L -->|PATCH /Encounter| L3[PATCH Flag High-Risk Encounter]
    L -->|DELETE /MedicationRequest| L4[DELETE Suspend Nephrotoxic Order]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Secondary EHR Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #clinical-panic-values]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to clinical_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS clinical_lab_orders (
    lab_order_id            VARCHAR(64) PRIMARY KEY,
    patient_mrn             VARCHAR(64) NOT NULL,
    encounter_id            VARCHAR(64) NOT NULL,
    serum_creatinine_mg_dl  NUMERIC(6, 3) NOT NULL,
    calculated_egfr         NUMERIC(6, 2) NOT NULL,
    serum_anion_gap         NUMERIC(6, 2) NOT NULL,
    acuity_tier             VARCHAR(32) NOT NULL CHECK (acuity_tier IN ('CRITICAL_PANIC', 'ABNORMAL_PRIORITY', 'ROUTINE_NORMAL')),
    physician_phone_e164    VARCHAR(20) NOT NULL,
    physician_email         VARCHAR(128) NOT NULL,
    hitl_decision           VARCHAR(32) DEFAULT 'NOT_REQUIRED',
    collected_at_utc        TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fhir_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    lab_order_id            VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS clinical_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    lab_order_id            VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_clinical_patient_mrn ON clinical_lab_orders (patient_mrn);
CREATE INDEX idx_clinical_dlq_class ON clinical_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Configure Webhook `POST /v1/fhir/lab-ingest` with immediate `HTTP 202 Accepted` response after cryptographic screening.
* Compute `HMAC-SHA256(rawBody, $env.FHIR_WEBHOOK_SECRET)` using Node.js `crypto` and validate against header `x-lab-signature-sha256` exclusively via `crypto.timingSafeEqual(expectedBuf, receivedBuf)`. Reject mismatches with `HTTP 401`.
* Verify `Math.abs(Date.now() - Number(headers['x-lab-timestamp'])) <= 300000`. Reject expired or future-dated timestamps with `HTTP 403 REPLAY_WINDOW_VIOLATION`.
* Store SHA-256 fingerprint of `labOrderId + collectedAt` in `$getWorkflowStaticData('global').seenOrders` with 24-hour TTL pruning to drop duplicate webhook deliveries idempotently.

#### 🧬 Phase 3: Upstream GraphQL Patient & Allergy Directory Query
* Issue `POST /graphql` with JSON variables `{"mrn": "{{ $json.patientMrn }}"}` to retrieve `ageYears`, `biologicalSex`, `activeAllergies`, and `activeNephrotoxicMeds` (e.g., `Vancomycin`, `Gentamicin`).

#### 📄 Phase 4: Binary PDF Pathology Report Extraction & Checksum
* Ingest `pathology_panel.pdf` via native `Extract from File (PDF)`.
* Extract Report ID (`LAB-PDF-[0-9]{6}`), Collection Date (`DD/MM/YYYY` converted via Luxon to UTC ISO 8601), electrolyte values (`Na`, `Cl`, `HCO3`, `K`, `Creatinine`), and verify extracted `Serum Potassium` matches the `CRITICAL_K_CHECKSUM` footer.

#### 🧠 Phase 5: CKD-EPI 2021 eGFR Math, Anion Gap, HL7 Parser & Contact Hygiene
1. **CKD-EPI 2021 Race-Free eGFR Formula (JavaScript Code Node):**
   * Parameters: For Female: $\kappa = 0.7$, $\alpha = -0.241$, multiplier $= 1.012$. For Male: $\kappa = 0.9$, $\alpha = -0.302$, multiplier $= 1.000$.
   $$\text{eGFR} = 142 \times \min\left(\frac{S_{cr}}{\kappa}, 1\right)^{\alpha} \times \max\left(\frac{S_{cr}}{\kappa}, 1\right)^{-1.200} \times 0.9938^{\text{Age}} \times \text{SexMultiplier}$$
2. **Serum Anion Gap Formula:**
   $$\text{AnionGap} = \text{Na}^+ - (\text{Cl}^- + \text{HCO}_3^-)$$
   * Flag `METABOLIC_ACIDOSIS_ALERT` if $\text{AnionGap} > 16\text{ mEq/L}$ or `ACUTE_RENAL_FAILURE` if $\text{eGFR} < 30\text{ mL/min/1.73m}^2$.
3. **HL7 v2 `OBX` Pipe-Delimited Segment Parser:** Parse incoming `OBX|1|NM|2160-0^Creatinine||2.85|mg/dL|0.7-1.3|H|||F` string by `|` delimiter and cross-validate field 5 (`2.85`) against the PDF Creatinine value (reject on discrepancy $> 0.01$).
4. **Physician Contact Hygiene:** Normalize attending physician phone to strict `+E.164` and validate email via RFC 5322 regex while blocking disposable domains.

#### 🚦 Phase 6 & 7: Clinical Triage & Mandatory Attending Physician HITL Gate
* If `calculated_egfr < 30` OR `potassium >= 6.0` OR `anion_gap > 16`: dispatch interactive HITL approval form (Slack/n8n Form) to Attending Physician before executing medication suspension.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method FHIR R4 REST CRUD Orchestration
* Maintain SMART-on-FHIR Bearer token in `$getWorkflowStaticData('global').fhirToken` with a **60-second safety buffer** and spin-lock mutex flag (`isRefreshing`).
* Execute 4 distinct HTTP verbs upon authorization:
  1. `POST /fhir/r4/Observation` — Publish structured eGFR & Anion Gap observations.
  2. `PUT /fhir/r4/DiagnosticReport/{{ $json.labOrderId }}` — Idempotently upsert complete pathology report.
  3. `PATCH /fhir/r4/Encounter/{{ $json.encounterId }}` — Append `RENAL_CRITICAL_WATCH` priority tag.
  4. `DELETE /fhir/r4/MedicationRequest/{{ $json.nephrotoxicMedId }}` — Suspend active nephrotoxic infusion order.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Harvest prior 30-day lab trend via `GET /fhir/r4/Observation?patient={{ $json.patientMrn }}` following RFC 5988 `Link: <...>; rel="next"` headers with Base64 cursor decoding and adaptive token-bucket Wait pacing (`X-RateLimit-Remaining`).
* Triangulate 3 streams (Webhook/HL7 + GraphQL Demographics + PDF/Historical Trends) using an n8n **Merge Node** in `Combine by Fields` mode on composite key `patientMrn + labOrderId`.
* Error Taxonomy: `HTTP 400` $\rightarrow$ immediate non-retry quarantine (`POISON_PILL_400`); `HTTP 429` $\rightarrow$ exponential backoff with jitter $\min(30000, 2000 \times 2^{\text{attempt}}) + \text{rand}(0, 1000)$; `HTTP 500/503` $\rightarrow$ **Hot Failover** to Secondary Mirror EHR (`/fhir-backup/r4/...`), then `clinical_dead_letter_queue` if secondary fails.

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound Lab Webhook Payload (`POST /v1/fhir/lab-ingest`)
```json
{
  "labOrderId": "LAB-2026-88412",
  "patientMrn": "MRN-904412",
  "encounterId": "ENC-ICU-7721",
  "hl7ObxSegment": "OBX|1|NM|2160-0^Creatinine||2.85|mg/dL|0.7-1.3|HH|||F",
  "attendingPhysicianPhone": "(312) 555-0194",
  "attendingPhysicianEmail": "dr.patel@metro-health.org",
  "collectedAt": "2026-11-18T08:30:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `FHIR_BRIDGE_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "patient": {
      "mrn": "MRN-904412",
      "ageYears": 64,
      "biologicalSex": "FEMALE",
      "activeAllergies": ["Penicillin", "Sulfa"],
      "activeNephrotoxicMedId": "MEDREQ-VANCO-4401"
    }
  }
}
```

#### 6.3 Synthetic Binary Pathology PDF Text
```text
======================================================================
                 METRO DIAGNOSTIC PATHOLOGY REPORT
======================================================================
Report ID       : LAB-PDF-884120
Patient MRN     : MRN-904412
Collection Date : 18/11/2026
Sodium (Na+)    : 138 mEq/L
Chloride (Cl-)  : 100 mEq/L
Bicarb (HCO3-)  : 18 mEq/L
Potassium (K+)  : 6.2 mEq/L
Creatinine      : 2.85 mg/dL
CRITICAL_K_CHECKSUM: 6.2
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers (Page 1 vs Page 2)
* **Page 1:** `Link: <https://fhir.metro-health.internal/r4/Observation?cursor=cGFnZV8yX2xhYnM=>; rel="next"`, `X-RateLimit-Remaining: 4`, `X-RateLimit-Reset: 1795000060`
* **Page 2 (Terminal):** No `Link` header; returns historical Creatinine `1.10 mg/dL` from 14 days prior.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path Critical Renal Alert** | Valid HMAC, fresh timestamp, PDF Creatinine = 2.85, K+ = 6.2, Physician approves hold. | HTTP 202 returned; eGFR $\approx 18.6$, Anion Gap $= 20$; HITL approved; POST/PUT/PATCH/DELETE FHIR calls succeed; Postgres updated. | Execution ID, `clinical_lab_orders` row, `fhir_api_telemetry` rows. |
| **TC-02** | **HMAC Forgery Rejection** | Corrupted `x-lab-signature-sha256` header. | `crypto.timingSafeEqual` rejects with HTTP 401; zero downstream calls. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 8 minutes stale (`now - 480,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift delta. |
| **TC-04** | **Idempotent Duplicate Drop** | Identical `labOrderId` sent twice within 15 seconds. | Second execution dropped by `$getWorkflowStaticData` mutex cache. | Second Execution ID terminating at Phase 2. |
| **TC-05** | **HL7 vs PDF Checksum Mismatch** | HL7 Creatinine `2.85` vs PDF Creatinine `1.20`. | Discrepancy caught in Phase 5; quarantined as `DATA_INTEGRITY_CONFLICT` in DLQ without updating EHR. | `clinical_dead_letter_queue` row. |
| **TC-06** | **Primary EHR 503 Hot Failover** | Primary FHIR endpoint returns HTTP 503. | Seamlessly routes to Secondary Mirror EHR; records `failover_used = TRUE`. | Telemetry row + execution branch proof. |
| **TC-07** | **FHIR 400 Poison Pill Non-Retry** | Malformed FHIR resource triggers HTTP 400. | Zero retries; quarantined immediately to `clinical_dead_letter_queue` as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 immediate response, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication mutex.
- [ ] **Phase 3 & 4:** GraphQL patient query + native `Extract from File (PDF)` with Luxon UTC ISO 8601 date conversion and checksum verification.
- [ ] **Phase 5:** Exact CKD-EPI 2021 eGFR equation, Anion Gap math, HL7 `OBX` pipe-delimited cross-check, and `+E.164` physician contact hygiene.
- [ ] **Phase 6 & 7:** Mandatory Attending Physician HITL gate guarding `DELETE /MedicationRequest`.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + full FHIR R4 CRUD (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 Base64 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why do we cross-validate the HL7 `OBX` pipe-delimited Creatinine value against the extracted Binary PDF before computing CKD-EPI eGFR?"*
  * **Expected Answer:** In hospital environments, reference labs occasionally suffer mapping drift between HL7 interface engines and formatted pathology PDFs. Cross-validating both sources prevents silently writing corrupted renal metrics into FHIR R4 or discontinuing life-saving antibiotics on bad data.
* **Question 2:** *"How does your OAuth2 token mutex in `$getWorkflowStaticData('global')` prevent a Thundering Herd during a 50-lab morning batch surge?"*
  * **Expected Answer:** When the stored token enters the 60-second pre-expiry buffer, the first worker checks `isRefreshing`, flips it to `true`, performs a single token exchange, updates `accessToken` and `expiresAt`, and releases the lock. Concurrent executions wait or reuse the refreshed token rather than firing 50 parallel client-credential requests that trigger IdP rate limits.
* **Question 3:** *"Why did you map FHIR `DiagnosticReport` to `PUT` instead of `POST`, and `Encounter` to `PATCH`?"*
  * **Expected Answer:** `PUT /DiagnosticReport/{id}` guarantees idempotent full replacement keyed by `labOrderId` so retries never create duplicate diagnostic reports; `PATCH /Encounter/{id}` modifies only the priority flag without clobbering concurrent nurse or bed-assignment updates on the active encounter resource.
