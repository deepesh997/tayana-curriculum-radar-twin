# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Aviation MRO Airworthiness, Flight Telemetry & AOG Dispatch Mesh (Aero-MRO-Sync)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 09: Global-Pay-Mesh](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_09_Global_HRIS_Payroll_and_Cross_Border_EOR_Sync.md) | **Project 10: Aero-MRO-Sync** | [Project 11: Treasury-Sweep](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_11_Open_Banking_PSD2_Treasury_and_Liquidity_Sweeper.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Aviation MRO Airworthiness, Flight Telemetry & AOG Dispatch Mesh (Aero-MRO-Sync) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-AERO-PRJ-10** |
| **Industry Domain** | Aerospace & Commercial Aviation, Maintenance Repair & Overhaul (MRO) & AOG Logistics |
| **Difficulty Level** | Very Hard (RUL Flight-Cycle Math, Haversine Nearest-Hub Parts Routing & FAA 8130-3 Parsing) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | Aerospace/Aviation Integration Engineers, MRO ERP API Developers, Enterprise Automation Architects |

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
 [5] MULTI-PROTOCOL    : GraphQL Fleet/MEL Registry Mock + MRO/Gate REST Mock + ACARS Fault Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF FAA Form 8130-3 Release Cert)
 [7] OPS ALERTS        : Slack Webhook (#aog-maintenance-control) & Gmail SMTP (Airworthiness Logs)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Chief Inspector Airworthiness Gate)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Commercial airlines suffer over $150,000 per hour in operational losses when an aircraft enters **AOG (Aircraft on Ground)** status due to unscheduled component faults:
1. **Unauthenticated ACARS Telemetry & Replay Risks:** Aircraft ACARS fault downlinks relay through ground-station webhooks. Without timing-safe HMAC-SHA256 validation and replay protection, corrupted or duplicated maintenance alerts can erroneously ground an airworthy fleet.
2. **Multi-Protocol Aviation Silos (GraphQL + REST + Binary PDF):** Fleet flight-hour logs, Minimum Equipment List (MEL) deferral limits, and global spare-parts depots reside in a **GraphQL Fleet Registry**, AOG work-orders and gate reassignments require **REST CRUD** endpoints, and regulatory part airworthiness tags arrive as **binary PDF FAA Form 8130-3 Authorized Release Certificates**.
3. **Remaining Useful Life (RUL) Decay & Nearest-Hub Spare Routing:** Determining whether a failing turbine sensor can legally fly under an MEL Category C deferral vs mandatory immediate grounding requires deterministic **Flight-Hour / Flight-Cycle RUL** math and **Haversine nearest-depot routing** to locate certified spares.
4. **MRO ERP Rate Quotas & OAuth2 Expiry:** Weather-induced flight disruptions trigger simultaneous maintenance waves, causing HTTP 429 rate limits and OAuth2 token stampedes.
5. **Regulatory Airworthiness Governance:** Signing off an MEL deferral or releasing an AOG aircraft back into passenger service without a licensed **Chief Maintenance Inspector HITL** authorization violates FAA/EASA Part 145 regulations.

#### 2.2 The Automation Solution
Candidates must engineer **Aero-MRO-Sync** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **Remaining Useful Life (RUL) Flight-Cycle & Flight-Hour Decay Calculator** evaluating hard-time regulatory overhaul ceilings.
  3. **ATA Chapter 100 Defect Code Classifier & Haversine Nearest-Hub Spare-Part Selector** choosing the closest airport depot with in-stock certified serials.
  4. **FAA Form 8130-3 Binary PDF Extraction & Serial/Cycle Checksum Verification** preventing unapproved Suspected Unapproved Parts (SUPs).
  5. **RFC 5988 `Link` Header Cursor Pagination** harvesting fleet telemetry fault history with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Backup MRO Hub + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: ACARS Fault Webhook POST /v1/mro/acars-fault] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate ACARS Msg| X3[Drop Duplicate & Log Audit]
    E -->|Unique Fault| F[Phase 3: Upstream GraphQL Fleet Hours, MEL & Parts Depot Query]
    F --> G[Phase 4: Binary PDF FAA Form 8130-3 Extraction + Cycle Checksum]
    G --> H[Phase 5: RUL Decay Math, ATA-100 Classifier, Haversine Hub & +E.164 Hygiene]
    H --> I{Phase 6: Airworthiness & AOG Severity Matrix}
    I -->|RUL <= 5% or ATA-72 Engine Critical| J[Phase 7: Mandatory Chief Inspector HITL Gate]
    I -->|MEL Category C Deferrable| K[Phase 8: RFC 5988 Paginated Fleet Telemetry Loop]
    J -->|Inspector Authorizes AOG Dispatch| L[Phase 9: Coordinated MRO & Gate REST CRUD]
    J -->|Inspector Signs MEL Deferral| M[Log MEL Deferral to PostgreSQL]
    L -->|POST /aog/work-orders| L1[POST Create Priority AOG Work Order]
    L -->|PUT /fleet/mel-deferral| L2[PUT Upsert Aircraft Airworthiness Status]
    L -->|PATCH /parts/status| L3[PATCH Reserve Certified Spare Part Serial]
    L -->|DELETE /gates/assignment| L4[DELETE Release Active Departure Gate]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup MRO Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #aog-maintenance-control]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to mro_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS aviation_mro_events (
    fault_id                VARCHAR(64) PRIMARY KEY,
    aircraft_tail_number    VARCHAR(16) NOT NULL,
    ata_chapter_code        VARCHAR(16) NOT NULL,
    part_serial_number      VARCHAR(64) NOT NULL,
    rul_remaining_pct       NUMERIC(6, 2) NOT NULL,
    selected_spare_hub      VARCHAR(8) NOT NULL,
    hub_distance_km         NUMERIC(10, 2) NOT NULL,
    airworthiness_status    VARCHAR(32) NOT NULL CHECK (airworthiness_status IN ('AOG_GROUNDED', 'MEL_DEFERRED', 'RELEASED_SERVICE', 'SUP_QUARANTINED')),
    inspector_phone_e164    VARCHAR(20) NOT NULL,
    inspector_email         VARCHAR(128) NOT NULL,
    fault_detected_utc      TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS mro_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    fault_id                VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS mro_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    fault_id                VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_mro_tail ON aviation_mro_events (aircraft_tail_number);
CREATE INDEX idx_mro_dlq_class ON mro_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/mro/acars-fault` verifies `x-mro-signature-sha256` via `crypto.timingSafeEqual` and checks `|now - x-mro-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `faultId + aircraftTailNumber` inside `$getWorkflowStaticData('global').seenFaults`.

#### ✈️ Phase 3: Upstream GraphQL Fleet Hours, MEL & Parts Depot Query
* Execute `POST /graphql` with variables `{"tailNumber": "{{ $json.aircraftTailNumber }}", "partNumber": "{{ $json.partNumber }}"}` returning current aircraft GPS coordinates (`airportLat`, `airportLon`), component accumulated flight hours/cycles, hard-time limits, active departure gate assignment ID, and array of spare depots (`hubIata`, `lat`, `lon`, `certifiedStock`, `spareSerial`).

#### 📄 Phase 4: Binary PDF FAA Form 8130-3 Extraction & Checksum
* Ingest `faa_8130_3_release_cert.pdf` via native `Extract from File (PDF)`.
* Extract Form Tracking Number (`FAA-8130-[0-9]{6}`), Inspection Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), Certified Part Serial Number, Remaining Authorized Cycles, and verify `CERT_CYCLE_CHECKSUM` matches the stated remaining cycles.

#### 🧠 Phase 5: RUL Decay Math, ATA-100 Severity, Haversine Nearest-Hub & Contact Hygiene
1. **Remaining Useful Life (RUL) Percentage Math:**
   $$\text{RUL}_{\text{hours}} = \frac{\text{MaxHours} - \text{CurrentHours}}{\text{MaxHours}} \times 100, \quad \text{RUL}_{\text{cycles}} = \frac{\text{MaxCycles} - \text{CurrentCycles}}{\text{MaxCycles}} \times 100$$
   $$\text{EffectiveRUL}\% = \min(\text{RUL}_{\text{hours}}, \text{RUL}_{\text{cycles}})$$
   * Flag `MANDATORY_AOG_GROUNDING` if $\text{EffectiveRUL}\% \le 5.0\%$ OR ATA Chapter starts with `72` (Engine Turbine) or `27` (Flight Controls).
2. **Haversine Nearest-Hub Spare Selector (Kilometers):**
   * Filter depots where `certifiedStock > 0`, compute Great-Circle Haversine distance ($R = 6371\text{ km}$) from current airport coordinates to each depot, and select the minimum-distance hub.
3. **Inspector Contact Hygiene:** Format Chief Maintenance Inspector phone to `+E.164` and validate RFC 5322 email.

#### 🚦 Phase 6 & 7: Mandatory Chief Maintenance Inspector HITL Gate
* If `EffectiveRUL <= 5.0%` OR ATA Chapter is Flight-Critical (`72`, `27`, `29`): pause for Chief Inspector HITL approval before executing AOG grounding and gate release.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method MRO/Gate REST CRUD
* Maintain MRO ERP OAuth2 token in `$getWorkflowStaticData('global').mroToken` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs:
  1. `POST /v1/aog/work-orders` — Create priority AOG work order & courier dispatch from nearest hub.
  2. `PUT /v1/fleet/{{ $json.aircraftTailNumber }}/airworthiness` — Set official fleet status to `AOG_GROUNDED`.
  3. `PATCH /v1/parts/{{ $json.spareSerial }}/status` — Lock certified spare serial status to `RESERVED_AOG`.
  4. `DELETE /v1/gates/{{ $json.gateAssignmentId }}` — Release active passenger departure gate for airport ops.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate historical ACARS fault logs (`GET /v2/fleet/acars-history`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (ACARS Webhook + GraphQL Fleet/Depot + PDF FAA 8130-3) via **Merge Node** on composite key `faultId + aircraftTailNumber`.
* Enforce error taxonomy (`HTTP 400` immediate `POISON_PILL_400` DLQ; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Secondary MRO ERP, then `mro_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound ACARS Fault Webhook Payload (`POST /v1/mro/acars-fault`)
```json
{
  "faultId": "ACARS-2026-55102",
  "aircraftTailNumber": "N842UA",
  "ataChapterCode": "72-30",
  "partNumber": "CFM-HPT-BLADE-9",
  "partSerialNumber": "SN-ENG-44091",
  "gateAssignmentId": "GATE-ORD-B14",
  "inspectorPhone": "+1 (773) 555-0162",
  "inspectorEmail": "chief.inspector@aero-mro.aero",
  "faultDetectedUtc": "2026-11-18T13:20:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `AERO_MRO_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "fleetPartStatus": {
      "tailNumber": "N842UA",
      "airportIata": "ORD",
      "airportLat": 41.9742,
      "airportLon": -87.9073,
      "currentHours": 19200,
      "maxHours": 20000,
      "currentCycles": 9700,
      "maxCycles": 10000,
      "depots": [
        { "hubIata": "ATL", "lat": 33.6407, "lon": -84.4277, "certifiedStock": 2, "spareSerial": "SN-SPARE-ATL09" },
        { "hubIata": "DTW", "lat": 42.2162, "lon": -83.3554, "certifiedStock": 1, "spareSerial": "SN-SPARE-DTW04" },
        { "hubIata": "LAX", "lat": 33.9416, "lon": -118.4085, "certifiedStock": 4, "spareSerial": "SN-SPARE-LAX11" }
      ]
    }
  }
}
```

#### 6.3 Synthetic Binary FAA Form 8130-3 Release Certificate PDF Text
```text
======================================================================
      FAA FORM 8130-3 — AUTHORIZED RELEASE CERTIFICATE (AIRWORTHINESS)
======================================================================
Tracking Number : FAA-8130-551029
Part Number     : CFM-HPT-BLADE-9
Spare Serial    : SN-SPARE-DTW04
Inspection Date : 10/11/2026
Status          : NEW / AIRWORTHY (PART 145 CERTIFIED)
Remaining Cycles: 10000
CERT_CYCLE_CHECKSUM: 10000
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.mro-erp.internal/v2/fleet/acars-history?cursor=YWNhcnNfcGFnZV8y>; rel="next"`, `X-RateLimit-Remaining: 4`, `X-RateLimit-Reset: 1795000420`
* **Page 2 (Terminal):** No `Link` header; returns historical engine EGT exceedance warnings.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path Critical Engine AOG** | Valid HMAC, RUL Cycles $= 3.0\% \le 5\%$, ATA 72-30, Inspector approves AOG. | Nearest hub `DTW` ($\approx 378\text{ km}$) selected over ATL/LAX; FAA 8130-3 verified; POST/PUT/PATCH/DELETE succeed; Postgres updated. | Execution ID, `aviation_mro_events` row, `mro_api_telemetry` rows. |
| **TC-02** | **HMAC Forgery Rejection** | Corrupted `x-mro-signature-sha256` header. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 9 minutes stale (`now - 540,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift check. |
| **TC-04** | **Duplicate ACARS Downlink Drop** | Identical `faultId + aircraftTailNumber` sent twice. | Dropped by `$getWorkflowStaticData` mutex cache. | Second Execution ID stopping at Phase 2. |
| **TC-05** | **Unapproved Part (SUP) Checksum Fail** | PDF `Remaining Cycles` disagrees with `CERT_CYCLE_CHECKSUM`. | Flagged `SUP_QUARANTINED`; routed to `mro_dead_letter_queue` without reserving spare part. | DLQ row showing `SUP_CHECKSUM_FAILURE`. |
| **TC-06** | **Primary MRO ERP 503 Failover** | Primary MRO API returns HTTP 503. | Seamlessly routes to Secondary Backup MRO Hub; logs `failover_used = TRUE`. | Telemetry row + execution canvas proof. |
| **TC-07** | **Gate API 400 Poison Pill Non-Retry** | Unknown gate ID returns HTTP 400. | Zero retries; quarantined immediately as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL fleet/depot query + native PDF FAA Form 8130-3 extraction with Luxon UTC date and cycle checksum.
- [ ] **Phase 5:** Exact RUL min(hours%, cycles%) math, ATA-100 severity check, Haversine nearest-hub selector, and `+E.164` hygiene.
- [ ] **Phase 6 & 7:** Mandatory Chief Inspector HITL gate before AOG grounding and gate release.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why does `EffectiveRUL%` take `Math.min(hoursRulPct, cyclesRulPct)` instead of averaging them?"*
  * **Expected Answer:** Aviation Life-Limited Parts (LLPs) are governed by whichever regulatory limit arrives **first**—short-haul aircraft exhaust takeoff/landing thermal cycles long before flight hours, whereas long-haul widebodies hit flight hours first. Taking the minimum guarantees regulatory compliance.
* **Question 2:** *"Why must your Haversine hub selector filter `certifiedStock > 0` before computing the minimum distance?"*
  * **Expected Answer:** Selecting the geographically closest airport without filtering stock would dispatch an AOG courier to an empty warehouse, wasting critical hours while passengers wait on the tarmac.
* **Question 3:** *"Why do we parse and verify the FAA Form 8130-3 PDF checksum before issuing `PATCH /parts/{serial}/status`?"*
  * **Expected Answer:** Installing an uncertified or counterfeit part (Suspected Unapproved Part) onto a commercial airliner is a federal safety violation; verifying the 8130-3 airworthiness tag integrity prevents locking uncertified inventory onto an AOG work order.
