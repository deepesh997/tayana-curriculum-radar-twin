# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: InsurTech Catastrophe Claims, Loss-Run & Reinsurance Cession Gateway (Cat-Claim-GW)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 05: Omni-Mesh](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_05_Omnichannel_ECommerce_Inventory_and_Tax_Mesh.md) | **Project 06: Cat-Claim-GW** | [Project 07: Telco-Core-GW](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_07_Telecom_5G_Provisioning_and_CDR_Mediation_Hub.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: InsurTech Catastrophe Claims, Loss-Run & Reinsurance Cession Gateway (Cat-Claim-GW) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-INSR-PRJ-06** |
| **Industry Domain** | Property & Casualty Insurance, Catastrophe Claims, Actuarial Reinsurance & SIU |
| **Difficulty Level** | Very Hard (Excess-of-Loss Cession Math, Jaro-Winkler Entity Resolution & Treaty CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | InsurTech Integration Developers, Actuarial API Engineers, Enterprise Automation Architects |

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
 [5] MULTI-PROTOCOL    : GraphQL Policy/Treaty Mock + Claims/Reinsurance REST Mock + FNOL Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF Independent Adjuster Loss Report)
 [7] OPS ALERTS        : Slack Webhook (#cat-claims-desk) & Gmail SMTP (Reinsurer Cession Notices)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Senior Adjuster Payout Gate >= $50k)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
During major hurricanes or wildfire catastrophes, Property & Casualty (P&C) insurers ingest tens of thousands of First Notice of Loss (FNOL) claims while ceding excess liabilities to reinsurers (Munich Re, Swiss Re):
1. **Duplicate FNOL Storms & Webhook Tampering:** Public claimant portals experience frantic re-submissions and automated fraud bots. Without timing-safe HMAC-SHA256 verification and idempotency locking, insurers establish duplicate statutory loss reserves.
2. **Multi-Protocol Insurance Silos (GraphQL + REST + Binary PDF):** Active policy endorsements and Excess-of-Loss (XoL) reinsurance treaty layers reside in a **GraphQL Underwriting Engine**, reserve ledgers and treaty cessions require **REST CRUD** APIs, and field damage inspections arrive as **binary PDF adjuster loss reports**.
3. **Actuarial Layer Cession Math & Watchlist Fuzzy Matching:** Splitting a $320,000 catastrophe loss across policyholder deductible, primary carrier retention, Layer-1 treaty, and Layer-2 treaty requires deterministic arithmetic—not guesswork. Meanwhile, fraud rings slightly alter beneficiary names (`Jonathan Smyth` vs `Jonathon Smith`), evading exact-match checks and requiring **Jaro-Winkler similarity**.
4. **Reinsurer API Rate Limits & OAuth2 Expiry:** Catastrophe claim bursts trigger HTTP 429 throttling and OAuth2 token stampedes on reinsurance bordereaux portals.
5. **High-Severity Payout Governance:** Releasing reserves or settlement disbursements $\ge \$50,000$ without Senior Claims Adjuster HITL sign-off breaches statutory underwriting authority.

#### 2.2 The Automation Solution
Candidates must engineer **Cat-Claim-GW** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **Excess-of-Loss (XoL) Multi-Layer Reinsurance Cession Engine** calculating exact primary retention, Layer-1 ceded, and Layer-2 ceded amounts in integer cents.
  3. **Jaro-Winkler String Similarity Algorithm** detecting beneficiary-to-SIU-watchlist name collisions ($\ge 0.88$ threshold).
  4. **Geospatial Bounding-Box Catastrophe Zone Validator** confirming insured coordinates lie inside the declared NOAA/FEMA catastrophe polygon.
  5. **RFC 5988 `Link` Header Cursor Pagination** pulling historical loss bordereaux with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Backup Reinsurance Gateway + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: FNOL Catastrophe Webhook POST /v1/claims/cat-fnol] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Claim| X3[Drop Duplicate & Log Audit]
    E -->|Unique Claim| F[Phase 3: Upstream GraphQL Policy & XoL Treaty Query]
    F --> G[Phase 4: Binary PDF Adjuster Loss Report Extraction + Sum Checksum]
    G --> H[Phase 5: XoL Layer Math, Jaro-Winkler SIU Check, Geo-Box & +E.164 Hygiene]
    H --> I{Phase 6: Payout Authority & SIU Matrix}
    I -->|Net Loss >= $50,000 or Jaro-Winkler >= 0.88| J[Phase 7: Mandatory Senior Adjuster HITL Gate]
    I -->|Standard Fast-Track Claim| K[Phase 8: RFC 5988 Paginated Loss Bordereaux Loop]
    J -->|Adjuster Approves Reserve & Cession| L[Phase 9: Coordinated Claims & Reinsurance REST CRUD]
    J -->|Adjuster Flags SIU Hold| M[Log SIU Hold to PostgreSQL]
    L -->|POST /claims/reserves| L1[POST Establish Statutory Reserve]
    L -->|PUT /treaties/cession| L2[PUT Upsert XoL Treaty Cession Notice]
    L -->|PATCH /claims/adjudication| L3[PATCH Update Claim Status to CEDED]
    L -->|DELETE /claims/temp-hold| L4[DELETE Release Preliminary Intake Hold]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup Gateway Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #cat-claims-desk]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to claims_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS catastrophe_claims (
    claim_id                VARCHAR(64) PRIMARY KEY,
    policy_number           VARCHAR(64) NOT NULL,
    cat_event_code          VARCHAR(32) NOT NULL,
    in_cat_zone             BOOLEAN NOT NULL,
    gross_loss_cents        BIGINT NOT NULL,
    deductible_cents        BIGINT NOT NULL,
    primary_retained_cents  BIGINT NOT NULL,
    layer1_ceded_cents      BIGINT NOT NULL,
    layer2_ceded_cents      BIGINT NOT NULL,
    siu_jaro_winkler_score  NUMERIC(5, 4) NOT NULL,
    claimant_phone_e164     VARCHAR(20) NOT NULL,
    claimant_email          VARCHAR(128) NOT NULL,
    adjudication_status     VARCHAR(32) NOT NULL CHECK (adjudication_status IN ('CEDED', 'SIU_HOLD', 'FAST_TRACK_PAID', 'DENIED')),
    loss_date_utc           TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS reinsurance_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    claim_id                VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS claims_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    claim_id                VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_cat_claims_policy ON catastrophe_claims (policy_number);
CREATE INDEX idx_cat_dlq_class ON claims_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/claims/cat-fnol` verifies `x-claim-signature-sha256` with `crypto.timingSafeEqual` and checks `|now - x-claim-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `claimId + policyNumber` inside `$getWorkflowStaticData('global').seenClaims`.

#### 📜 Phase 3: Upstream GraphQL Policy Endorsement & XoL Treaty Query
* Issue `POST /graphql` with variables `{"policyNumber": "{{ $json.policyNumber }}", "catEventCode": "{{ $json.catEventCode }}"}` returning `deductibleCents`, `primaryRetentionCents`, `layer1LimitCents`, `layer2LimitCents`, catastrophe bounding box `[minLat, maxLat, minLon, maxLon]`, and SIU watchlist names.

#### 📄 Phase 4: Binary PDF Adjuster Loss Assessment Extraction & Checksum
* Ingest `adjuster_loss_report.pdf` via native `Extract from File (PDF)`.
* Extract Report ID (`ADJ-CAT-[0-9]{6}`), Loss Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), itemized damage line items (Roof, Structural, Contents), and verify sum equals `VERIFIED_GROSS_LOSS_CENTS`.

#### 🧠 Phase 5: XoL Reinsurance Cession Math, Jaro-Winkler SIU & Geo-Box Check
1. **Excess-of-Loss (XoL) Multi-Layer Waterfall (Integer Cents):**
   $$\text{NetInsuredLoss} = \max(0, \text{GrossLoss} - \text{Deductible})$$
   $$\text{PrimaryRetained} = \min(\text{NetInsuredLoss}, \text{Retention}), \quad \text{Excess}_1 = \max(0, \text{NetInsuredLoss} - \text{Retention})$$
   $$\text{Layer1Ceded} = \min(\text{Excess}_1, \text{Layer1Limit}), \quad \text{Layer2Ceded} = \min(\max(0, \text{Excess}_1 - \text{Layer1Limit}), \text{Layer2Limit})$$
2. **Jaro-Winkler String Similarity (Prefix Scaling $p = 0.1$):**
   * Compare `beneficiaryName` against every name in the GraphQL SIU watchlist. If $\text{JW}(s_1, s_2) \ge 0.88$, flag `SIU_WATCHLIST_MATCH`.
3. **Catastrophe Bounding-Box Verification:** Confirm `minLat <= lat <= maxLat` and `minLon <= lon <= maxLon`.
4. **Claimant Contact Hygiene:** Normalize phone to `+E.164` and validate RFC 5322 email.

#### 🚦 Phase 6 & 7: Mandatory Senior Adjuster HITL Gate
* If `net_insured_loss >= 5000000` ($50,000+) OR `siu_jaro_winkler_score >= 0.88`: trigger HITL approval gate before reserving or ceding funds.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method Claims/Reinsurance REST CRUD
* Maintain Reinsurance Portal OAuth2 token in `$getWorkflowStaticData('global').treatyToken` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs:
  1. `POST /v1/claims/reserves` — Post statutory reserve entry.
  2. `PUT /v1/treaties/{{ $json.treatyId }}/cessions/{{ $json.claimId }}` — Idempotently upsert Layer-1/Layer-2 cession amounts.
  3. `PATCH /v1/claims/{{ $json.claimId }}/adjudication` — Update adjudication status to `CEDED`.
  4. `DELETE /v1/claims/{{ $json.claimId }}/holds/{{ $json.intakeHoldId }}` — Clear intake hold lock.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate historical loss bordereaux (`GET /v2/treaties/bordereaux`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (FNOL + GraphQL Treaty + PDF Loss Report) via **Merge Node** on composite key `claimId + policyNumber`.
* Enforce error taxonomy (`HTTP 400` immediate `POISON_PILL_400` DLQ; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Backup Reinsurance Gateway, then `claims_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound FNOL Catastrophe Payload (`POST /v1/claims/cat-fnol`)
```json
{
  "claimId": "CLM-CAT-2026-3091",
  "policyNumber": "POL-FL-889120",
  "catEventCode": "HURR-HELENE-2026",
  "intakeHoldId": "HOLD-44019",
  "beneficiaryName": "Jonathon Smyth",
  "propertyLat": 27.9506,
  "propertyLon": -82.4572,
  "claimantPhone": "(813) 555-0172",
  "claimantEmail": "j.smyth@tampa-properties.com"
}
```
*Shared Secret for HMAC-SHA256:* `CAT_CLAIM_GW_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "policyTreaty": {
      "treatyId": "XOL-CAT-2026-FL",
      "deductibleCents": 1000000,
      "primaryRetentionCents": 10000000,
      "layer1LimitCents": 15000000,
      "layer2LimitCents": 25000000,
      "catZoneBox": { "minLat": 24.5, "maxLat": 31.0, "minLon": -87.6, "maxLon": -80.0 },
      "siuWatchlist": ["Jonathan Smith", "Marcus Vance"]
    }
  }
}
```

#### 6.3 Synthetic Binary Adjuster Loss Report PDF Text
```text
======================================================================
             INDEPENDENT CATASTROPHE ADJUSTER LOSS REPORT
======================================================================
Report ID     : ADJ-CAT-309144
Policy Number : POL-FL-889120
Loss Date     : 14/11/2026
Roof Damage       : 12000000 cents
Structural Frame  : 14500000 cents
Interior Contents :  5500000 cents
VERIFIED_GROSS_LOSS_CENTS: 32000000
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.reinsure-clearing.internal/v2/bordereaux?cursor=Ym9yZGVyZWF1eF9wMg==>; rel="next"`, `X-RateLimit-Remaining: 4`, `X-RateLimit-Reset: 1795000180`
* **Page 2 (Terminal):** No `Link` header; returns remaining aggregate catastrophe treaty utilization.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path Multi-Layer XoL Cession** | Valid HMAC, Gross Loss $320k, Deductible $10k, Adjuster approves. | Net $310k $\rightarrow$ Primary $100k, Layer1 $150k, Layer2 $60k; Jaro-Winkler flagged & reviewed; CRUD executed; Postgres updated. | Execution ID, `catastrophe_claims` row, `reinsurance_api_telemetry` rows. |
| **TC-02** | **HMAC Forgery Rejection** | Tampered `x-claim-signature-sha256` header. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 12 minutes stale (`now - 720,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift calculation. |
| **TC-04** | **Duplicate FNOL Deduplication** | Identical claim payload submitted twice in 10 seconds. | Second submission dropped by `$getWorkflowStaticData` mutex. | Second Execution ID stopping at Phase 2. |
| **TC-05** | **Out-of-Zone Catastrophe Rejection** | Property coordinates `(40.71, -74.00)` outside Florida box. | `in_cat_zone = FALSE`; treaty cession bypassed and routed to standard claim queue. | PostgreSQL row showing `in_cat_zone = FALSE`. |
| **TC-06** | **Primary Reinsurer 503 Failover** | Primary Reinsurance API returns HTTP 503. | Seamlessly routes to Secondary Backup Gateway; logs `failover_used = TRUE`. | Telemetry row + execution branch proof. |
| **TC-07** | **Treaty 400 Poison Pill Non-Retry** | Invalid treaty ID returns HTTP 400. | Zero retries; immediately quarantined to `claims_dead_letter_queue` as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 immediate intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL policy/treaty query + native PDF loss report extraction with Luxon UTC date and gross-loss checksum.
- [ ] **Phase 5:** Exact XoL multi-layer cession waterfall math, Jaro-Winkler SIU similarity algorithm, bounding-box check, and `+E.164` hygiene.
- [ ] **Phase 6 & 7:** Senior Adjuster HITL approval gate for losses $\ge \$50,000$ or SIU matches.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why does Jaro-Winkler outperform classic Levenshtein for SIU beneficiary watchlist screening?"*
  * **Expected Answer:** Jaro-Winkler specifically boosts similarity scores when strings share a matching prefix (`Jonath...`) and tolerates minor phonetic character swaps (`Smith` vs `Smyth`), giving a score above `0.90` on short personal names where Levenshtein might dilute the match across varying name lengths.
* **Question 2:** *"Walk me through the Excess-of-Loss waterfall for a $320,000 gross loss with a $10,000 deductible, $100,000 primary retention, and $150,000 Layer-1 limit."*
  * **Expected Answer:** Subtracting the $10,000 policyholder deductible leaves $310,000 net insured loss. The primary carrier retains the first $100,000, leaving $210,000 excess. Layer 1 absorbs its full $150,000 limit, and the remaining $60,000 spills cleanly into Layer 2.
* **Question 3:** *"Why do we check `in_cat_zone` before posting a treaty cession?"*
  * **Expected Answer:** Catastrophe XoL treaties strictly cover losses inside the geographically declared peril zone; ceding an out-of-zone claim violates the reinsurance contract and causes bordereaux rejection during quarterly audits.
