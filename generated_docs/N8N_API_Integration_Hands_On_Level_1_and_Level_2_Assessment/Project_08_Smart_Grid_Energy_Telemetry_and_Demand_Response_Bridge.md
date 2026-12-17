# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Smart Grid Energy Telemetry, Carbon Offset & Demand-Response Bridge (Grid-Pulse)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 07: Telco-Core-GW](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_07_Telecom_5G_Provisioning_and_CDR_Mediation_Hub.md) | **Project 08: Grid-Pulse** | [Project 09: Global-Pay-Mesh](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_09_Global_HRIS_Payroll_and_Cross_Border_EOR_Sync.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Smart Grid Energy Telemetry, Carbon Offset & Demand-Response Bridge (Grid-Pulse) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-ENRG-PRJ-08** |
| **Industry Domain** | Energy & Utilities, Distributed Energy Resources (DERMS), Smart Grid & Carbon Accounting |
| **Difficulty Level** | Very Hard (Power-Factor Tariff Math, Z-Score Anomaly Detection, GHG Scope-2 & DERMS CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | Energy/IoT Integration Engineers, Utility API Developers, Enterprise Automation Architects |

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
 [5] MULTI-PROTOCOL    : GraphQL Substation Forecast Mock + SCADA/DERMS REST Mock + Meter Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF REC Renewable Certificate Audit)
 [7] OPS ALERTS        : Slack Webhook (#grid-dispatch-ops) & Gmail SMTP (ISO Grid Settlement Logs)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Grid Operator Load-Shedding Gate > 5MW)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Regional Independent System Operators (ISOs) and Virtual Power Plant (VPP) aggregators coordinate commercial solar inverters, battery storage, and industrial smart meters during peak heatwaves:
1. **SCADA Telemetry Injection & Replay Attacks:** Smart substation gateways stream load telemetry over IP networks. Without timing-safe HMAC-SHA256 verification and replay protection, spoofed load spikes can trigger false regional brownouts or destabilize grid frequency.
2. **Multi-Protocol Utility Silos (GraphQL + REST + Binary PDF):** Wholesale locational marginal pricing (LMP) and substation forecasts live in a **GraphQL Grid Registry**, inverter curtailment and demand-response dispatches require **REST CRUD** APIs, and verified Renewable Energy Certificates (RECs) arrive as **binary PDF utility audits**.
3. **Power Factor Penalties, Rolling Z-Score Anomalies & Scope-2 Carbon Math:** Industrial facilities with poor reactive Power Factor ($\text{PF} < 0.85$) incur steep utility surcharges. Detecting genuine transformer overload spikes vs normal shift startups requires **Z-Score statistical anomaly math**, and ESG compliance mandates exact **GHG Protocol Scope-2** $\text{CO}_2\text{e}$ conversions.
4. **DERMS API Throttling & OAuth2 Expiry:** Grid emergency events trigger simultaneous telemetry bursts, causing HTTP 429 rate limits and OAuth2 token stampedes.
5. **Unilateral Load-Shedding Hazard:** Curtailing industrial microgrid power exceeding $5.0\text{ MW}$ without Grid Dispatch Operator HITL approval risks shutting down hospitals or cold-storage facilities.

#### 2.2 The Automation Solution
Candidates must engineer **Grid-Pulse** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **Apparent Power (kVA), Power Factor ($\cos \phi$) & Peak Time-of-Use Penalty Math** in deterministic JavaScript.
  3. **Rolling Statistical Z-Score Load Anomaly Detector** ($z = (x - \mu) / \sigma$, flagging $z \ge 2.5$).
  4. **GHG Protocol Scope-2 Carbon Emissions Converter** (MWh $\times$ Regional Grid Emission Factor $\text{kg CO}_2\text{e/MWh}$ net of verified PDF RECs).
  5. **RFC 5988 `Link` Header Cursor Pagination** harvesting 15-minute smart meter interval feeds with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Backup DERMS Controller + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Smart Substation Webhook POST /v1/grid/telemetry] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Interval| X3[Drop Duplicate & Log Audit]
    E -->|Unique Interval| F[Phase 3: Upstream GraphQL Substation Forecast & LMP Price Query]
    F --> G[Phase 4: Binary PDF REC Certificate Audit Extraction + MWh Checksum]
    G --> H[Phase 5: Power Factor, Z-Score Anomaly, GHG Scope-2 & +E.164 Hygiene]
    H --> I{Phase 6: Grid Stability & Curtailment Matrix}
    I -->|Load > 5.0 MW & Z-Score >= 2.5| J[Phase 7: Mandatory Grid Operator HITL Gate]
    I -->|Normal Dispatch| K[Phase 8: RFC 5988 Paginated 15-Min Meter Interval Loop]
    J -->|Operator Approves Curtailment| L[Phase 9: Coordinated DERMS & SCADA REST CRUD]
    J -->|Operator Holds Grid| M[Log Override to PostgreSQL]
    L -->|POST /demand-response/events| L1[POST Issue OpenADR Demand-Response Event]
    L -->|PUT /inverters/curtailment| L2[PUT Set Battery Discharge & Inverter Cap]
    L -->|PATCH /meters/tariff| L3[PATCH Activate Peak ToU Tariff Tier]
    L -->|DELETE /schedules/export| L4[DELETE Cancel Non-Critical Export Schedule]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup DERMS Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #grid-dispatch-ops]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to grid_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS grid_telemetry_events (
    event_id                VARCHAR(64) PRIMARY KEY,
    substation_id           VARCHAR(64) NOT NULL,
    real_power_mw           NUMERIC(8, 3) NOT NULL,
    power_factor            NUMERIC(5, 4) NOT NULL,
    load_z_score            NUMERIC(6, 3) NOT NULL,
    net_scope2_kg_co2e      NUMERIC(12, 2) NOT NULL,
    pf_penalty_cents        BIGINT NOT NULL,
    dispatch_status         VARCHAR(32) NOT NULL CHECK (dispatch_status IN ('CURTAILED', 'MONITOR_NOMINAL', 'OPERATOR_OVERRIDDEN', 'FAULT_LOCKED')),
    operator_phone_e164     VARCHAR(20) NOT NULL,
    operator_email          VARCHAR(128) NOT NULL,
    interval_utc            TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS derms_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    event_id                VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS grid_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    event_id                VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_grid_substation ON grid_telemetry_events (substation_id);
CREATE INDEX idx_grid_dlq_class ON grid_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/grid/telemetry` verifies `x-grid-signature-sha256` via `crypto.timingSafeEqual` and checks `|now - x-grid-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `eventId + substationId` inside `$getWorkflowStaticData('global').seenGridEvents`.

#### ⚡ Phase 3: Upstream GraphQL Substation Forecast & LMP Spot-Price Query
* Issue `POST /graphql` with variables `{"substationId": "{{ $json.substationId }}"}` returning trailing 10-interval load samples (`historicalMwSamples`), regional emission factor (`kgCo2ePerMwh`), wholesale LMP cents/MWh, and active export schedule ID.

#### 📄 Phase 4: Binary PDF REC Certificate Audit Extraction & Checksum
* Ingest `rec_certificate_audit.pdf` via native `Extract from File (PDF)`.
* Extract Certificate ID (`REC-ISO-[0-9]{6}`), Audit Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), Solar/Wind MWh offset line items, and verify sum equals `VERIFIED_REC_MWH_CHECKSUM`.

#### 🧠 Phase 5: Power Factor, Rolling Z-Score, GHG Scope-2 Math & Contact Hygiene
1. **Apparent Power & Power Factor Penalty Math:**
   $$S_{\text{MVA}} = \sqrt{P_{\text{MW}}^2 + Q_{\text{MVAR}}^2}, \quad \text{PF} = \frac{P_{\text{MW}}}{S_{\text{MVA}}}$$
   * If $\text{PF} < 0.85$: compute surcharge `pfPenaltyCents = Math.round((0.85 - PF) * 100 * baseDemandChargeCents * 0.02)`.
2. **Rolling Statistical Z-Score Load Anomaly:**
   $$\mu = \frac{1}{n}\sum x_i, \quad \sigma = \sqrt{\frac{1}{n}\sum (x_i - \mu)^2}, \quad z = \frac{P_{\text{MW}} - \mu}{\sigma}$$
   * Flag `CRITICAL_PEAK_ANOMALY` if $z \ge 2.5$.
3. **GHG Protocol Scope-2 Net Carbon Emissions:**
   $$\text{NetCO2e}_{\text{kg}} = \max(0, \text{ConsumedMWh} - \text{VerifiedRecMWh}) \times \text{EmissionFactor}_{\text{kg/MWh}}$$
4. **Grid Operator Hygiene:** Format phone to `+E.164` and validate RFC 5322 email.

#### 🚦 Phase 6 & 7: Mandatory Grid Operator HITL Gate
* If `real_power_mw > 5.0` AND `load_z_score >= 2.5`: pause for Grid Dispatch Operator HITL approval before issuing curtailment commands.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method DERMS/SCADA REST CRUD
* Maintain DERMS OAuth2 token in `$getWorkflowStaticData('global').dermsToken` with 60s safety buffer and spin-lock mutex.
* Execute 4 HTTP verbs:
  1. `POST /v1/demand-response/events` — Issue OpenADR load-shedding dispatch signal.
  2. `PUT /v1/inverters/{{ $json.inverterGroupId }}/curtailment` — Set battery discharge rate and solar export ceiling.
  3. `PATCH /v1/meters/{{ $json.substationId }}/tariff` — Switch meter billing state to `CRITICAL_PEAK_TOU`.
  4. `DELETE /v1/schedules/{{ $json.exportScheduleId }}` — Cancel non-critical wholesale export block.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate 15-minute meter telemetry (`GET /v2/meters/intervals`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (Telemetry + GraphQL Forecast + PDF REC Audit) via **Merge Node** on composite key `eventId + substationId`.
* Enforce error taxonomy (`HTTP 400` immediate `POISON_PILL_400` DLQ; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Secondary DERMS Controller, then `grid_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound Substation Telemetry Payload (`POST /v1/grid/telemetry`)
```json
{
  "eventId": "GRD-2026-66201",
  "substationId": "SUB-ERCOT-DAL04",
  "inverterGroupId": "INV-BESS-901",
  "realPowerMw": 8.40,
  "reactivePowerMvar": 6.30,
  "consumedMwh": 12.50,
  "baseDemandChargeCents": 450000,
  "operatorPhone": "+1 (214) 555-0136",
  "operatorEmail": "dispatch-lead@texas-vpp.energy",
  "intervalUtc": "2026-11-18T14:00:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `GRID_PULSE_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "substationForecast": {
      "substationId": "SUB-ERCOT-DAL04",
      "historicalMwSamples": [4.1, 4.3, 4.0, 4.2, 4.4, 4.1, 4.2, 4.3, 4.0, 4.4],
      "kgCo2ePerMwh": 385.5,
      "exportScheduleId": "EXP-SCH-4402"
    }
  }
}
```

#### 6.3 Synthetic Binary REC Certificate Audit PDF Text
```text
======================================================================
            RENEWABLE ENERGY CERTIFICATE (REC) AUDIT REPORT
======================================================================
Certificate ID : REC-ISO-662019
Substation     : SUB-ERCOT-DAL04
Audit Date     : 18/11/2026
Solar Array A  : 3.00 MWh
Wind PPA B     : 1.50 MWh
VERIFIED_REC_MWH_CHECKSUM: 4.50
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.derms-grid.internal/v2/meters/intervals?cursor=bWV0ZXJfcGFnZV8y>; rel="next"`, `X-RateLimit-Remaining: 3`, `X-RateLimit-Reset: 1795000300`
* **Page 2 (Terminal):** No `Link` header; returns final 15-minute interval summary.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path Peak Load Curtailment** | Valid HMAC, Real 8.4 MW, Reactive 6.3 MVAR, Operator approves. | PF $= 0.80 < 0.85$ (penalty calculated); Z-Score $> 30$; Net CO2e $= 8.0 \times 385.5 = 3084\text{ kg}$; CRUD executed; Postgres updated. | Execution ID, `grid_telemetry_events` row, `derms_api_telemetry` rows. |
| **TC-02** | **HMAC Forgery Rejection** | Tampered `x-grid-signature-sha256` header. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 10 minutes stale (`now - 600,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift check. |
| **TC-04** | **Duplicate Interval Suppression** | Identical `eventId + substationId` sent twice. | Second event dropped by `$getWorkflowStaticData` mutex cache. | Second Execution ID stopping at Phase 2. |
| **TC-05** | **PDF REC Checksum Tamper** | Line items sum to `4.50 MWh` vs footer `9.00 MWh`. | Integrity error caught in Phase 4; quarantined to `grid_dead_letter_queue` as `PDF_CHECKSUM_MISMATCH`. | DLQ row showing checksum conflict. |
| **TC-06** | **Primary DERMS 503 Hot Failover** | Primary DERMS API returns HTTP 503. | Seamlessly routes to Secondary Backup DERMS; logs `failover_used = TRUE`. | Telemetry row + execution canvas proof. |
| **TC-07** | **SCADA 400 Poison Pill Non-Retry** | Invalid inverter cap returns HTTP 400. | Zero retries; quarantined immediately as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL forecast query + native PDF REC audit extraction with Luxon UTC date and MWh checksum.
- [ ] **Phase 5:** Apparent power / PF penalty math, rolling Z-score anomaly detector, GHG Scope-2 net emissions math, and `+E.164` hygiene.
- [ ] **Phase 6 & 7:** Mandatory Grid Operator HITL gate guarding load shedding $> 5.0\text{ MW}$.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why does a Power Factor of `0.80` (Real 8.4 MW, Reactive 6.3 MVAR) trigger a utility surcharge even if Real Power is within transformer limits?"*
  * **Expected Answer:** Apparent power is $\sqrt{8.4^2 + 6.3^2} = 10.5\text{ MVA}$. Low power factor means excessive reactive current flows through utility transmission lines, causing $I^2R$ thermal losses and consuming transformer capacity without performing useful work, so utilities penalize $\text{PF} < 0.85$.
* **Question 2:** *"Why do we guard against division-by-zero in the Z-Score calculation when historical substation samples are constant?"*
  * **Expected Answer:** If all 10 trailing samples are identical (`sigma === 0`), dividing `(x - mu) / sigma` yields `NaN` or `Infinity`, crashing downstream Postgres `NUMERIC` inserts. Production Code nodes must handle `sigma === 0` deterministically (returning `0` if `x === mu` or a capped anomaly flag if `x !== mu`).
* **Question 3:** *"Why must the REC PDF checksum be verified before subtracting renewable offsets from Scope-2 carbon emissions?"*
  * **Expected Answer:** Inflating MWh offsets through corrupted PDF parsing causes regulatory misreporting under SEC/CSRD climate disclosures and carbon-market double counting.
