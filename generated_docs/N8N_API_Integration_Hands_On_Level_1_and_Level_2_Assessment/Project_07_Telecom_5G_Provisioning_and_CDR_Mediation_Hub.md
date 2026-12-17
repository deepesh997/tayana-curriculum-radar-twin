# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Telecom 5G SIM Provisioning, CDR Mediation & Roaming Fraud Hub (Telco-Core-GW)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 06: Cat-Claim-GW](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_06_InsurTech_Catastrophe_Claims_and_Reinsurance_Gateway.md) | **Project 07: Telco-Core-GW** | [Project 08: Grid-Pulse](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_08_Smart_Grid_Energy_Telemetry_and_Demand_Response_Bridge.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Telecom 5G SIM Provisioning, CDR Mediation & Roaming Fraud Hub (Telco-Core-GW) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-TELC-PRJ-07** |
| **Industry Domain** | Telecommunications, 5G Core Provisioning (HSS/UDM), CDR Mediation & Roaming Fraud |
| **Difficulty Level** | Very Hard (Luhn IMEI/ICCID Validation, Shannon Entropy Fraud, Prorated Billing & 5G CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | Telecom API Developers, BSS/OSS Integration Engineers, Enterprise Automation Architects |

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
 [5] MULTI-PROTOCOL    : GraphQL HSS/UDM Subscriber Mock + 5G Core REST Mock + CDR Mediation Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF Wholesale TAP3 Roaming Statement)
 [7] OPS ALERTS        : Slack Webhook (#noc-roaming-fraud) & Gmail SMTP (Carrier Settlement Reports)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (NOC Fraud Suspension Authorization Gate)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Mobile Network Operators (MNOs) and MVNOs mediate millions of 5G Call Detail Records (CDRs) and international roaming activations daily:
1. **SIM-Box / IRSF Fraud & Webhook Spoofing:** International Revenue Share Fraud (IRSF) syndicates hijack roaming SIMs to blast premium-rate destinations. Without timing-safe HMAC-SHA256 verification and replay protection, spoofed provisioning events activate unauthorized eSIM profiles.
2. **Multi-Protocol BSS/OSS Silos (GraphQL + REST + Binary PDF):** Subscriber QoS entitlements and roaming partner agreements reside in a **GraphQL UDM/HSS Directory**, 5G core provisioning requires strict **REST CRUD** endpoints (`POST`, `PUT`, `PATCH`, `DELETE`), and inter-carrier wholesale TAP3 roaming settlements arrive as **binary PDF statements**.
3. **Invalid Hardware Identifiers & Algorithmic Fraud Scoring:** Provisioning malformed 15-digit IMEIs or 19-digit ICCIDs crashes 5G provisioning gateways; **Luhn Modulo-10** validation is mandatory. Meanwhile, identifying automated dialer/SIM-box anomalies requires **Shannon Entropy** analysis across dialed destination prefixes alongside deterministic **prorated tiered overage math**.
4. **Core Network API Rate Limits & OAuth2 Expiry:** Roaming CDR bursts trigger HTTP 429 rate throttling and OAuth2 token stampedes on core provisioning APIs.
5. **Unilateral Mass-Disconnect Hazard:** Terminating active enterprise IoT SIM sessions without NOC Fraud Officer HITL verification risks disconnecting critical fleet or medical telemetry devices.

#### 2.2 The Automation Solution
Candidates must engineer **Telco-Core-GW** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **Luhn Modulo-10 Validator** verifying both 15-digit device `IMEI` and 19-digit eSIM `ICCID` before HSS provisioning.
  3. **Shannon Entropy ($H$) Fraud Detector** across called country-code sequences to distinguish automated IRSF bot loops (low entropy) from organic human calls.
  4. **Deterministic Multi-Tier Prorated Data-Overage Billing Engine** in integer cents.
  5. **RFC 5988 `Link` Header Cursor Pagination** harvesting raw CDR batches with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Backup 5G Core + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: CDR Roaming Alert Webhook POST /v1/telco/cdr-event] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Batch| X3[Drop Duplicate & Log Audit]
    E -->|Unique CDR Event| F[Phase 3: Upstream GraphQL HSS/UDM Subscriber & Roaming Query]
    F --> G[Phase 4: Binary PDF TAP3 Wholesale Statement Extraction + Minute Checksum]
    G --> H[Phase 5: Luhn IMEI/ICCID, Shannon Entropy, Tiered Overage & +E.164 MSISDN]
    H --> I{Phase 6: Fraud & Overage Triage Matrix}
    I -->|Entropy < 1.2 or Overage >= $500| J[Phase 7: Mandatory NOC Fraud Officer HITL Gate]
    I -->|Normal Roaming| K[Phase 8: RFC 5988 Paginated CDR Stream Harvester]
    J -->|NOC Approves Quarantine| L[Phase 9: Coordinated 5G Core REST CRUD Calls]
    J -->|NOC Whitelists| M[Log Whitelist Exception to PostgreSQL]
    L -->|POST /provisioning/esim| L1[POST Provision Replacement Profile]
    L -->|PUT /hss/qos-profiles| L2[PUT Throttle QoS Bandwidth Profile]
    L -->|PATCH /subscribers/roaming| L3[PATCH Restrict Premium Roaming Zones]
    L -->|DELETE /sessions/pdp| L4[DELETE Tear Down Active PDP Context]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup Core Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #noc-roaming-fraud]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to telco_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS telco_cdr_mediations (
    mediation_id            VARCHAR(64) PRIMARY KEY,
    imsi                    VARCHAR(20) NOT NULL,
    msisdn_e164             VARCHAR(20) NOT NULL,
    imei                    VARCHAR(16) NOT NULL,
    iccid                   VARCHAR(22) NOT NULL,
    luhn_hardware_valid     BOOLEAN NOT NULL,
    shannon_entropy_bits    NUMERIC(6, 4) NOT NULL,
    overage_charge_cents    BIGINT NOT NULL,
    fraud_verdict           VARCHAR(32) NOT NULL CHECK (fraud_verdict IN ('IRSF_QUARANTINED', 'WHITELISTED', 'CLEAN_BILLED', 'HARDWARE_REJECTED')),
    billing_email           VARCHAR(128) NOT NULL,
    event_timestamp_utc     TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS core_network_api_audit (
    audit_id                SERIAL PRIMARY KEY,
    mediation_id            VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    executed_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS telco_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    mediation_id            VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_telco_imsi ON telco_cdr_mediations (imsi);
CREATE INDEX idx_telco_dlq_class ON telco_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/telco/cdr-event` verifies `x-telco-signature-sha256` via `crypto.timingSafeEqual` and enforces `|now - x-telco-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `mediationId + imsi` inside `$getWorkflowStaticData('global').seenMediations`.

#### 📡 Phase 3: Upstream GraphQL HSS/UDM Subscriber & Roaming Query
* Execute `POST /graphql` with variables `{"imsi": "{{ $json.imsi }}"}` retrieving `includedDataMb`, `tier1OverageCentsPerMb`, `tier2OverageCentsPerMb`, `activePdpSessionId`, and `roamingPartnerCode`.

#### 📄 Phase 4: Binary PDF Wholesale TAP3 Roaming Statement Extraction & Checksum
* Ingest `tap3_roaming_statement.pdf` via native `Extract from File (PDF)`.
* Extract Statement ID (`TAP3-WHL-[0-9]{6}`), Settlement Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), roaming voice minutes and MB usage lines, and validate that extracted total MB equals `TOTAL_ROAMING_MB_CHECKSUM`.

#### 🧠 Phase 5: Luhn IMEI/ICCID Validation, Shannon Entropy, Tiered Billing & MSISDN Hygiene
1. **Luhn Modulo-10 Check-Digit Algorithm:** Validate both 15-digit `imei` (`490154203237518`) and 19-digit `iccid` (`8901410321111851072`) by doubling alternating digits from right to left, subtracting 9 if $> 9$, and confirming total sum $\bmod 10 === 0$.
2. **Shannon Entropy ($H$) IRSF Bot Detection:**
   * Given array of dialed destination prefixes $x_1 \dots x_n$ with relative frequencies $p(x_i)$:
   $$H = -\sum_{i} p(x_i) \log_2 p(x_i)$$
   * High-volume calls concentrated on 1–2 premium prefixes produce $H < 1.2\text{ bits}$ $\rightarrow$ flag `IRSF_BURST_FRAUD`.
3. **Graduated Tiered Overage Math (Integer Cents):**
   * First 500 MB over allowance billed at `tier1OverageCentsPerMb`; all MB above 500 MB billed at `tier2OverageCentsPerMb`.
4. **MSISDN & Contact Hygiene:** Normalize subscriber MSISDN to strict `+E.164` and validate billing email via RFC 5322 regex.

#### 🚦 Phase 6 & 7: Mandatory NOC Fraud Officer HITL Gate
* If `shannon_entropy_bits < 1.2` OR `overage_charge_cents >= 50000` ($500+): pause for NOC Fraud Officer HITL approval before tearing down PDP sessions.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method 5G Core REST CRUD
* Maintain 5G Core OAuth2 token in `$getWorkflowStaticData('global').coreToken` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs:
  1. `POST /v1/provisioning/esim` — Stage quarantine replacement profile if hardware compromised.
  2. `PUT /v1/hss/qos-profiles/{{ $json.imsi }}` — Replace subscriber bandwidth profile with throttled 128 kbps tier.
  3. `PATCH /v1/subscribers/{{ $json.imsi }}/roaming` — Restrict premium international roaming zones.
  4. `DELETE /v1/sessions/{{ $json.activePdpSessionId }}` — Force-disconnect active fraudulent PDP data session.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate raw CDR event feed (`GET /v2/cdr/batches`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (CDR Webhook + GraphQL HSS + PDF TAP3 Statement) via **Merge Node** on composite key `mediationId + imsi`.
* Enforce error taxonomy (`HTTP 400` immediate `POISON_PILL_400` DLQ; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Secondary 5G Core Gateway, then `telco_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound CDR Roaming Event Payload (`POST /v1/telco/cdr-event`)
```json
{
  "mediationId": "CDR-2026-99412",
  "imsi": "310260987654321",
  "msisdn": "+1 (415) 555-0183",
  "imei": "490154203237518",
  "iccid": "8901410321111851072",
  "totalMbConsumed": 2400,
  "dialedPrefixes": ["+882", "+882", "+882", "+882", "+882", "+882", "+882", "+882", "+882", "+252"],
  "billingEmail": "fleet-ops@global-logistics.com",
  "eventTimestamp": "2026-11-18T11:15:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `TELCO_CORE_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "subscriber": {
      "imsi": "310260987654321",
      "includedDataMb": 1000,
      "tier1OverageCentsPerMb": 30,
      "tier2OverageCentsPerMb": 50,
      "activePdpSessionId": "PDP-5G-77412",
      "roamingPartnerCode": "DEUD1"
    }
  }
}
```

#### 6.3 Synthetic Binary TAP3 Roaming Statement PDF Text
```text
======================================================================
             WHOLESALE TAP3 ROAMING SETTLEMENT STATEMENT
======================================================================
Statement ID    : TAP3-WHL-994120
IMSI            : 310260987654321
Settlement Date : 18/11/2026
Partner Network : DEUD1 (Deutsche Telekom Roaming)
Voice Calls     : 420 minutes (Premium Satellite +882)
Data Sessions   : 2400 MB
TOTAL_ROAMING_MB_CHECKSUM: 2400
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.5g-core.internal/v2/cdr/batches?cursor=Y2RyX3BhZ2VfMg==>; rel="next"`, `X-RateLimit-Remaining: 4`, `X-RateLimit-Reset: 1795000240`
* **Page 2 (Terminal):** No `Link` header; returns final batch of roaming CDR summaries.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path IRSF Fraud Containment** | Valid HMAC, valid Luhn IMEI/ICCID, 1400 MB overage ($600), Entropy $\approx 0.469$, NOC approves. | HTTP 202 returned; overage = 60,000 cents; Entropy $< 1.2$; HITL approved; POST/PUT/PATCH/DELETE succeed; Postgres updated. | Execution ID, `telco_cdr_mediations` row, `core_network_api_audit` rows. |
| **TC-02** | **HMAC Forgery Rejection** | Corrupted `x-telco-signature-sha256`. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 6 minutes stale (`now - 360,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift check. |
| **TC-04** | **Duplicate CDR Suppression** | Same `mediationId + imsi` sent twice. | Dropped by `$getWorkflowStaticData` mutex cache. | Second Execution ID stopping at Phase 2. |
| **TC-05** | **Invalid Luhn IMEI Hardware Reject** | IMEI `490154203237519` (fails Luhn). | Flagged `luhn_hardware_valid = FALSE`; quarantined to DLQ as `INVALID_LUHN_HARDWARE`. | DLQ row showing failed Luhn check. |
| **TC-06** | **Primary 5G Core 503 Failover** | Primary 5G Core API returns HTTP 503. | Seamlessly routes to Secondary 5G Core Gateway; logs `failover_used = TRUE`. | Audit row + execution branch proof. |
| **TC-07** | **HSS 400 Poison Pill Non-Retry** | Malformed QoS profile returns HTTP 400. | Zero retries; immediately quarantined as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL HSS query + native PDF TAP3 statement extraction with Luxon UTC date and MB checksum.
- [ ] **Phase 5:** Luhn Modulo-10 validator (IMEI + ICCID), Shannon Entropy formula, tiered integer-cent overage math, and `+E.164` MSISDN hygiene.
- [ ] **Phase 6 & 7:** NOC Fraud Officer HITL gate guarding active PDP session termination.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why does low Shannon Entropy across dialed country prefixes indicate IRSF bot fraud rather than normal international travel?"*
  * **Expected Answer:** A human traveler calls a diverse mix of domestic, hotel, airline, and colleague numbers, yielding higher entropy ($H \ge 2.0\text{ bits}$). An IRSF script repeatedly blasts one or two high-payout satellite prefixes (`+882`), collapsing the probability distribution so $H$ approaches $0$–$0.5\text{ bits}$.
* **Question 2:** *"Walk me through your graduated overage billing math for 2,400 MB consumed on a 1,000 MB plan (Tier 1: 500 MB @ 30¢, Tier 2: >500 MB @ 50¢)."*
  * **Expected Answer:** Excess usage is `2400 - 1000 = 1400 MB`. The first 500 MB costs `500 * 30 = 15,000 cents` ($150). The remaining 900 MB costs `900 * 50 = 45,000 cents` ($450). Total overage is exactly `60,000 cents` ($600.00).
* **Question 3:** *"Why do we validate IMEI and ICCID with Luhn Modulo-10 before querying downstream HSS endpoints?"*
  * **Expected Answer:** Catching corrupted hardware identifiers at the edge saves costly HSS/UDM network roundtrips and prevents poisoning provisioning queues with HTTP 400 validation errors.
