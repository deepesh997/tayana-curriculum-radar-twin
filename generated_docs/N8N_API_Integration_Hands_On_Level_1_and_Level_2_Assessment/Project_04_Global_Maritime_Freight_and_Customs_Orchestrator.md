# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Global Maritime Freight, Cold-Chain & Customs Orchestrator (Freight-Sync)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 03: FHIR-Bridge](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_03_HealthTech_FHIR_Clinical_Interoperability_Hub.md) | **Project 04: Freight-Sync** | [Project 05: Omni-Mesh](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_05_Omnichannel_ECommerce_Inventory_and_Tax_Mesh.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Global Maritime Freight, Cold-Chain & Customs Orchestrator (Freight-Sync) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-LOGI-PRJ-04** |
| **Industry Domain** | Global Supply Chain, Maritime Freight Logistics, IoT Cold-Chain & Customs Clearance |
| **Difficulty Level** | Very Hard (Haversine Telemetry, ISO 6346 Check-Digit, Mean Kinetic Temp & Customs CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | Supply Chain Integration Developers, Logistics API Architects, Enterprise Automation Engineers |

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
 [5] MULTI-PROTOCOL    : GraphQL Vessel AIS Mock + Customs/Port REST Mock + Reefer IoT Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF Bill of Lading Extraction)
 [7] OPS ALERTS        : Slack Webhook (#customs-coldchain-ops) & Gmail SMTP (Broker Manifests)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Customs Broker Reroute Approval Gate)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Global pharmaceutical and perishable food freight forwarders move refrigerated ("reefer") containers across ocean lanes:
1. **Tampered Container Telemetry & Spoofed Port Clearances:** Ocean carrier and IoT reefer webhooks arrive over unauthenticated maritime satellite relays. Without timing-safe HMAC-SHA256 validation and replay defense, falsified temperature logs or duplicated clearance events cause contaminated cargo to bypass quarantine.
2. **Fragmented Protocols (GraphQL AIS + REST Customs + Binary PDF BoL):** Vessel GPS coordinates and port congestion queues live in a **GraphQL AIS API**, customs declarations and berth bookings require **REST CRUD** endpoints, and legal Bills of Lading (BoL) with HS Tariff Codes arrive as **binary PDF manifests**.
3. **Invalid Container IDs & Cold-Chain Spoilage Math:** Typographical errors in container serial numbers trigger automatic customs holds ($2,500/day demurrage). Moreover, simple average temperature hides pharmaceutical thermal excursions—regulatory GDP compliance mandates **Mean Kinetic Temperature (MKT)** and **Great-Circle Haversine** distance-to-port ETA drift math.
4. **Port Authority Rate Limits & OAuth2 Expiry:** National customs portals impose strict rate limits (HTTP 429) and expire OAuth2 tokens mid-manifest sync.
5. **Unilateral Port Diversion Risk:** Rerouting a 40-foot container to an alternate port incurs $18,000+ in diversion fees and requires Customs Broker HITL sign-off.

#### 2.2 The Automation Solution
Candidates must engineer **Freight-Sync** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **ISO 6346 Shipping Container Check-Digit Validator** (11-character alphanumeric positional weighting modulo 11).
  3. **Great-Circle Haversine Distance & ETA Drift Calculator** in nautical miles from live vessel coordinates to destination port.
  4. **Arrhenius Mean Kinetic Temperature (MKT) Equation** evaluating pharmaceutical cold-chain integrity ($2^\circ\text{C}–8^\circ\text{C}$).
  5. **RFC 5988 `Link` Header Cursor Pagination** harvesting port terminal event feeds with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 failover to Secondary Customs Gateway + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Reefer Telemetry Webhook POST /v1/freight/telemetry] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Event| X3[Drop Duplicate & Log Warning]
    E -->|Unique| F[Phase 3: Upstream GraphQL Vessel AIS & Port Queue Query]
    F --> G[Phase 4: Binary PDF Bill of Lading Extraction + Weight Checksum]
    G --> H[Phase 5: ISO 6346 Check-Digit, Haversine ETA, MKT Math & +E.164 Hygiene]
    H --> I{Phase 6: Cold-Chain & Delay Triage Matrix}
    I -->|MKT > 8.0C or ETA Drift > 24h| J[Phase 7: Mandatory Customs Broker HITL Gate]
    I -->|Nominal Transit| K[Phase 8: RFC 5988 Paginated Port Event Feed Loop]
    J -->|Broker Authorizes Diversion| L[Phase 9: Coordinated Customs & Carrier REST CRUD]
    J -->|Broker Maintains Route| M[Log Waiver to PostgreSQL]
    L -->|POST /customs/declarations| L1[POST File Amended Customs Declaration]
    L -->|PUT /shipments/routing| L2[PUT Replace Alternate Port Routing]
    L -->|PATCH /containers/hold| L3[PATCH Set Cold-Chain Inspection Hold]
    L -->|DELETE /bookings/slot| L4[DELETE Release Original Berth Slot]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup Gateway Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #customs-coldchain-ops]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to freight_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS maritime_shipments (
    shipment_id             VARCHAR(64) PRIMARY KEY,
    container_iso_code      VARCHAR(16) NOT NULL,
    iso_check_digit_valid   BOOLEAN NOT NULL,
    bol_number              VARCHAR(64) NOT NULL,
    distance_remaining_nm   NUMERIC(10, 2) NOT NULL,
    eta_drift_hours         NUMERIC(6, 2) NOT NULL,
    calculated_mkt_celsius  NUMERIC(6, 3) NOT NULL,
    cold_chain_status       VARCHAR(32) NOT NULL CHECK (cold_chain_status IN ('COMPLIANT', 'EXCURSION_WARNING', 'SPOILAGE_QUARANTINE')),
    broker_phone_e164       VARCHAR(20) NOT NULL,
    broker_email            VARCHAR(128) NOT NULL,
    hitl_decision           VARCHAR(32) DEFAULT 'NOT_REQUIRED',
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS customs_api_audit (
    audit_id                SERIAL PRIMARY KEY,
    shipment_id             VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    executed_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS freight_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    shipment_id             VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_maritime_container ON maritime_shipments (container_iso_code);
CREATE INDEX idx_freight_dlq_class ON freight_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/freight/telemetry` verifies `x-freight-signature-sha256` with `crypto.timingSafeEqual` and checks `|now - x-freight-timestamp| <= 300,000ms`. Returns `HTTP 202` immediately upon validation.
* Deduplicate by SHA-256 hash of `shipmentId + telemetryEpoch` inside `$getWorkflowStaticData('global').seenTelemetry`.

#### 🚢 Phase 3: Upstream GraphQL Vessel AIS & Port Congestion Query
* Execute `POST /graphql` with variables `{"vesselImo": "{{ $json.vesselImo }}", "destPortCode": "{{ $json.destPortCode }}"}` to fetch current vessel latitude/longitude, speed in knots, destination port coordinates, and berth wait hours.

#### 📄 Phase 4: Binary PDF Bill of Lading Extraction & Checksum
* Ingest `bill_of_lading.pdf` via `Extract from File (PDF)`.
* Extract BoL ID (`BOL-MAR-[0-9]{6}`), Sailing Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), HS Codes, itemized pallet gross weights, and validate that the sum of line-item pallet weights equals the `TOTAL_GROSS_WEIGHT_KG` footer.

#### 🧠 Phase 5: ISO 6346 Check-Digit, Haversine ETA, MKT Math & Contact Hygiene
1. **ISO 6346 Shipping Container Check-Digit Validator:**
   * Map 4 owner prefix letters to ISO numeric equivalents (skipping multiples of 11: $A=10, B=12, \dots, K=21, L=23, \dots$), multiply each of the first 10 positions $i \in [0..9]$ by $2^i$, compute $\text{sum} \bmod 11$ (if 10, check digit is 0), and verify against character 11. Example valid code: `MSKU9070323`.
2. **Great-Circle Haversine Distance & ETA Drift (Nautical Miles):**
   $$a = \sin^2\left(\frac{\Delta\phi}{2}\right) + \cos(\phi_1)\cos(\phi_2)\sin^2\left(\frac{\Delta\lambda}{2}\right), \quad d_{\text{nm}} = 3440.065 \times 2 \operatorname{atan2}(\sqrt{a}, \sqrt{1-a})$$
   $$\text{UpdatedETA}_{\text{hrs}} = \frac{d_{\text{nm}}}{\text{speedKnots}} + \text{portCongestionWaitHrs}$$
3. **Arrhenius Mean Kinetic Temperature (MKT) Calculation:**
   * Given activation energy $\Delta H = 83.14472\text{ kJ/mol}$ and gas constant $R = 0.008314472\text{ kJ/(mol}\cdot\text{K)}$ over temperature samples $T_1 \dots T_n$ in Kelvin:
   $$T_K = \frac{\Delta H / R}{-\ln\left(\frac{1}{n}\sum_{i=1}^{n} e^{-\Delta H / (R \cdot T_i)}\right)}, \quad \text{MKT}_{^\circ C} = T_K - 273.15$$
   * Flag `SPOILAGE_QUARANTINE` if $\text{MKT}_{^\circ C} > 8.0^\circ\text{C}$.
4. **Customs Broker Hygiene:** Convert phone to strict `+E.164` and validate email via RFC 5322 regex.

#### 🚦 Phase 6 & 7: Mandatory Customs Broker HITL Approval Gate
* If `calculated_mkt_celsius > 8.0` OR `eta_drift_hours > 24`: dispatch interactive HITL approval form to Customs Broker to authorize port diversion and customs amendment.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method Customs/Carrier REST CRUD
* Manage Customs Portal OAuth2 token in `$getWorkflowStaticData('global').customsToken` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs upon broker authorization:
  1. `POST /v1/customs/declarations` — File amended HS Tariff & cold-chain inspection notice.
  2. `PUT /v1/shipments/{{ $json.shipmentId }}/routing` — Replace destination port route with diversion port.
  3. `PATCH /v1/containers/{{ $json.containerIsoCode }}/hold` — Apply `COLD_CHAIN_QUARANTINE` hold flag.
  4. `DELETE /v1/bookings/{{ $json.originalBerthSlotId }}` — Release original congested berth reservation.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate port terminal events via `GET /v2/port-events` using RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (Telemetry + GraphQL AIS + PDF BoL) via **Merge Node** on composite key `shipmentId + containerIsoCode`.
* Enforce error taxonomy (`HTTP 400` immediate DLQ `POISON_PILL_400`; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Secondary Customs Broker API, then `freight_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound Reefer Telemetry Payload (`POST /v1/freight/telemetry`)
```json
{
  "shipmentId": "SHP-MAR-2026-5501",
  "containerIsoCode": "MSKU9070323",
  "vesselImo": "IMO9811000",
  "destPortCode": "NLRTM",
  "originalBerthSlotId": "BERTH-RTM-882",
  "scheduledRemainingHours": 18.0,
  "tempSamplesCelsius": [4.2, 5.1, 11.4, 12.8, 9.6],
  "brokerPhone": "+44 (0) 20 7946 0958",
  "brokerEmail": "customs-desk@eurofreight-brokers.eu"
}
```
*Shared Secret for HMAC-SHA256:* `FREIGHT_SYNC_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "vesselTracking": {
      "vesselImo": "IMO9811000",
      "currentLat": 50.1200,
      "currentLon": -4.8500,
      "speedKnots": 14.5,
      "destPortLat": 51.9244,
      "destPortLon": 4.4777,
      "portCongestionWaitHrs": 22.0
    }
  }
}
```

#### 6.3 Synthetic Binary Bill of Lading PDF Text
```text
======================================================================
                 OCEANIC CARRIER BILL OF LADING
======================================================================
BoL Number   : BOL-MAR-550190
Container ID : MSKU9070323
Sailing Date : 04/11/2026
HS Tariff    : 3002.15 (Immunological Biologics - Cold Chain 2-8C)
Pallet 01    : 4200 kg
Pallet 02    : 3850 kg
Pallet 03    : 4150 kg
TOTAL_GROSS_WEIGHT_KG: 12200
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.port-rotterdam.internal/v2/events?cursor=ZXZlbnRzX3BhZ2VfMg==>; rel="next"`, `X-RateLimit-Remaining: 3`, `X-RateLimit-Reset: 1795000090`
* **Page 2 (Terminal):** No `Link` header; returns final berth congestion snapshot.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path Cold-Chain Excursion** | Valid HMAC, valid ISO code `MSKU9070323`, MKT $> 8.0^\circ\text{C}$, Broker approves. | HTTP 202 returned; MKT & Haversine computed; HITL approved; POST/PUT/PATCH/DELETE executed; Postgres updated. | Execution ID, `maritime_shipments` row, `customs_api_audit` rows. |
| **TC-02** | **HMAC Signature Tampering** | Modified payload body after signature generation. | `crypto.timingSafeEqual` returns HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Attack** | Timestamp 9 minutes in the future (`now + 540,000ms`). | Bi-directional check rejects with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing future drift rejection. |
| **TC-04** | **Duplicate Telemetry Suppression** | Same telemetry packet re-sent within 10 seconds. | Deduplicated by `$getWorkflowStaticData` hash cache. | Second Execution ID stopping at Phase 2. |
| **TC-05** | **Invalid ISO 6346 Check-Digit** | Container code `MSKU9070329` (bad check digit). | Flagged `iso_check_digit_valid = FALSE`; routed to `freight_dead_letter_queue` as `INVALID_ISO_CONTAINER`. | DLQ row showing invalid container ID. |
| **TC-06** | **Customs Gateway 503 Failover** | Primary Customs REST API returns HTTP 503. | Seamlessly fails over to Secondary Customs Gateway; logs `failover_used = TRUE`. | Audit row + execution canvas screenshot. |
| **TC-07** | **Bad HS Tariff 400 Poison Pill** | Customs API rejects malformed HS code with HTTP 400. | Zero retries; quarantined immediately to `freight_dead_letter_queue` as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 intake, `crypto.timingSafeEqual` HMAC validation, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL AIS query + native PDF Bill of Lading extraction with Luxon UTC date and pallet weight checksum validation.
- [ ] **Phase 5:** ISO 6346 check-digit algorithm, Haversine nautical distance, Arrhenius MKT equation, and `+E.164` broker phone hygiene.
- [ ] **Phase 6 & 7:** Mandatory Customs Broker HITL gate before port diversion.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why does pharmaceutical cold-chain compliance require Mean Kinetic Temperature (MKT) instead of a simple arithmetic average of temperature readings?"*
  * **Expected Answer:** Chemical degradation follows the Arrhenius exponential relationship with temperature. A short spike to $12.8^\circ\text{C}$ degrades biologics disproportionately more than an arithmetic mean reflects; MKT weights high-temperature excursions exponentially, preventing spoiled vaccines from being cleared for distribution.
* **Question 2:** *"Walk me through how the ISO 6346 container check-digit algorithm handles letters like `M`, `S`, `K`, `U`."*
  * **Expected Answer:** ISO 6346 assigns `A = 10` through `Z = 38`, deliberately omitting multiples of 11 (`11, 22, 33`) so that modulo-11 arithmetic distinguishes every letter cleanly. Each character value is multiplied by $2^i$, summed, and taken modulo 11 (mapping remainder 10 to `0`).
* **Question 3:** *"Why must the replay window check be bi-directional (`Math.abs(now - ts) <= 300000`) rather than only checking `now - ts <= 300000`?"*
  * **Expected Answer:** Without checking absolute drift, an attacker could supply a timestamp far in the future (`now + 1 year`), bypassing a one-sided staleness check and pre-staging signed packets for delayed replay attacks.
