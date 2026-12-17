# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Open Banking PSD2 Multi-Bank Treasury & Liquidity Sweeper (Treasury-Sweep)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 10: Aero-MRO-Sync](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_10_Aviation_MRO_Flight_Operations_and_AOG_Dispatch_Mesh.md) | **Project 11: Treasury-Sweep** | [Project 12: RevOps-Core](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_12_B2B_SaaS_Usage_Metering_Billing_and_RevOps_Engine.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Open Banking PSD2 Multi-Bank Treasury & Liquidity Sweeper (Treasury-Sweep) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-BANK-PRJ-11** |
| **Industry Domain** | Corporate Treasury, Open Banking (PSD2 / OBIE), ISO 20022 Reconciliation & Cash Sweeping |
| **Difficulty Level** | Very Hard (SWIFT/BIC + IBAN Mod-97, Intraday Net Liquidity Math, Yield Spread & PIS CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | Treasury Integration Engineers, Open Banking API Developers, FinTech Automation Architects |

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
 [5] MULTI-PROTOCOL    : GraphQL Multi-Bank FX/Balance Mock + PSD2 PIS/AIS REST Mock + Bank Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF End-of-Day Nostro Bank Statement)
 [7] OPS ALERTS        : Slack Webhook (#corporate-treasury) & Gmail SMTP (Daily Cash Position Brief)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Corporate Treasurer Sweep Gate > $250k)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Multinational corporate treasuries hold idle working capital fragmented across dozens of regional commercial bank accounts in EUR, GBP, and USD:
1. **Payment Initiation Replay & Tampering Risks:** Open Banking PSD2 webhook notifications (`camt.054` intraday credit notices) traverse third-party aggregator networks. Without timing-safe HMAC-SHA256 verification and idempotency keys, replayed balance events trigger double cash sweeps that overdraw operating accounts.
2. **Multi-Protocol Banking Silos (GraphQL + REST + Binary PDF):** Multi-bank FX forward curves and money-market yield rates live in a **GraphQL Treasury Hub**, PSD2 Payment Initiation Services (PIS) and consent lifecycles require **REST CRUD** calls (`POST`, `PUT`, `PATCH`, `DELETE`), and official end-of-day Nostro bank statements arrive as **binary PDF reconciliation ledgers**.
3. **Invalid SWIFT/IBAN Routing & Net-Yield Sweep Math:** Sweeping idle cash to an overnight money-market account only creates value if overnight interest spread minus wire fees is strictly positive, and every counterparty IBAN and ISO 9362 SWIFT/BIC must pass mathematical validation before initiating irrevocable rails.
4. **PSD2 FAPI Rate Quotas & Short-Lived OAuth2 Tokens:** European banks enforce strict 4-calls/day AIS caps (HTTP 429) and 5-minute FAPI access tokens; concurrent treasury jobs cause OAuth2 token stampedes.
5. **Dual-Control Treasury Governance:** Initiating inter-bank liquidity sweeps exceeding $250,000 without Corporate Treasurer HITL dual-control approval violates corporate treasury policy.

#### 2.2 The Automation Solution
Candidates must engineer **Treasury-Sweep** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **Dual Counterparty Validator:** ISO 13616 **IBAN Modulo-97 (`BigInt`)** + ISO 9362 **SWIFT/BIC 8/11-Character Structural Validator**.
  3. **Intraday Net Liquidity Sweep & Overnight Yield-Spread Optimizer** (comparing overnight basis-point yield net of wire fees against target peg buffer in integer cents).
  4. **Binary PDF Nostro Statement Opening/Closing Balance Reconciliation** (`Opening + Credits - Debits === Closing`).
  5. **RFC 5988 `Link` Header Cursor Pagination** harvesting multi-bank AIS transaction ledgers with Base64 cursor decoding and adaptive Wait pacing.
  6. **FAPI OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Secondary Bank Rail + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Open Banking Balance Webhook POST /v1/treasury/cash-event] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Notice| X3[Drop Duplicate & Log Audit]
    E -->|Unique Notice| F[Phase 3: Upstream GraphQL Multi-Bank FX & Money-Market Yield Query]
    F --> G[Phase 4: Binary PDF Nostro Statement Extraction + Balance Reconciliation]
    G --> H[Phase 5: IBAN Mod-97, SWIFT/BIC, Yield-Spread Math & +E.164 Hygiene]
    H --> I{Phase 6: Sweep Threshold & Dual-Control Matrix}
    I -->|Sweep > $250,000 & Positive Net Yield| J[Phase 7: Mandatory Corporate Treasurer HITL Gate]
    I -->|Below Threshold / Hold| K[Phase 8: RFC 5988 Paginated AIS Statement Harvester]
    J -->|Treasurer Authorizes Sweep| L[Phase 9: Coordinated PSD2 PIS & Consent REST CRUD]
    J -->|Treasurer Declines| M[Log Cash Hold to PostgreSQL]
    L -->|POST /pis/domestic-payments| L1[POST Initiate Liquidity Sweep Payment]
    L -->|PUT /treasury/sweep-rules| L2[PUT Upsert Target Peg Liquidity Rule]
    L -->|PATCH /consents/limits| L3[PATCH Update Remaining Daily Consent Cap]
    L -->|DELETE /consents/expired| L4[DELETE Revoke Stale Single-Use Consent]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 FAPI Mutex & Hot 503 Secondary Rail Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #corporate-treasury]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to treasury_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS treasury_liquidity_sweeps (
    sweep_id                VARCHAR(64) PRIMARY KEY,
    source_iban             VARCHAR(34) NOT NULL,
    target_iban             VARCHAR(34) NOT NULL,
    target_bic              VARCHAR(11) NOT NULL,
    routing_valid           BOOLEAN NOT NULL,
    sweep_amount_cents      BIGINT NOT NULL,
    fx_converted_usd_cents  BIGINT NOT NULL,
    projected_overnight_bps NUMERIC(6, 2) NOT NULL,
    net_yield_cents         BIGINT NOT NULL,
    treasurer_phone_e164    VARCHAR(20) NOT NULL,
    treasurer_email         VARCHAR(128) NOT NULL,
    sweep_status            VARCHAR(32) NOT NULL CHECK (sweep_status IN ('SWEPT_SETTLED', 'HELD_NEGATIVE_YIELD', 'TREASURER_DECLINED', 'RECON_FAILED')),
    value_date_utc          TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS open_banking_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    sweep_id                VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS treasury_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    sweep_id                VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_treasury_status ON treasury_liquidity_sweeps (sweep_status);
CREATE INDEX idx_treasury_dlq_class ON treasury_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/treasury/cash-event` verifies `x-psd2-signature-sha256` via `crypto.timingSafeEqual` and checks `|now - x-psd2-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `sweepId + sourceIban + valueDate` inside `$getWorkflowStaticData('global').seenSweeps`.

#### 🏦 Phase 3: Upstream GraphQL Multi-Bank FX & Money-Market Yield Query
* Execute `POST /graphql` with variables `{"currency": "{{ $json.currency }}", "sourceIban": "{{ $json.sourceIban }}"}` retrieving `targetPegBalanceCents`, `fxRateToUsd`, `sourceAccountYieldBps`, `targetMmYieldBps`, `wireFeeCents`, and `staleConsentId`.

#### 📄 Phase 4: Binary PDF End-of-Day Nostro Bank Statement Extraction & Reconciliation
* Ingest `nostro_bank_statement.pdf` via native `Extract from File (PDF)`.
* Extract Statement ID (`CAMT-053-[0-9]{6}`), Value Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), `OpeningBalanceCents`, `TotalCreditsCents`, `TotalDebitsCents`, and `ClosingBalanceCents`. Verify strictly that `Opening + Credits - Debits === Closing`; abort to DLQ on reconciliation mismatch.

#### 🧠 Phase 5: IBAN Mod-97, SWIFT/BIC Validator, Yield-Spread Math & Contact Hygiene
1. **IBAN Modulo-97 (`BigInt`) & ISO 9362 SWIFT/BIC Regex (`^[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?$`):** Validate both `sourceIban`, `targetIban`, and `targetBic`.
2. **Intraday Liquidity Sweep & Overnight Yield-Spread Optimizer (Integer Cents):**
   $$\text{ExcessCash} = \max(0, \text{ClosingBalance} - \text{TargetPeg})$$
   $$\text{GrossOvernightInterest} = \operatorname{round}\left(\text{ExcessCash} \times \frac{\text{TargetBps} - \text{SourceBps}}{10000 \times 360}\right), \quad \text{NetYield} = \text{GrossOvernightInterest} - \text{WireFee}$$
   * Only authorize sweep when `ExcessCash > 0` AND `NetYield > 0`.
3. **Treasurer Contact Hygiene:** Normalize phone to `+E.164` and validate RFC 5322 email.

#### 🚦 Phase 6 & 7: Mandatory Corporate Treasurer Dual-Control HITL Gate
* If `fx_converted_usd_cents > 25000000` ($250,000+) AND `net_yield_cents > 0`: pause for Corporate Treasurer HITL sign-off before calling PSD2 Payment Initiation.

#### 🛠️ Phase 8 & 9: FAPI OAuth2 Mutex & Multi-Method PSD2 REST CRUD
* Maintain FAPI OAuth2 token in `$getWorkflowStaticData('global').psd2Token` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs:
  1. `POST /v1/pis/domestic-payments` — Initiate SEPA/Fedwire cash sweep with `x-idempotency-key`.
  2. `PUT /v1/treasury/sweep-rules/{{ $json.sourceIban }}` — Upsert updated target peg buffer.
  3. `PATCH /v1/consents/{{ $json.activeConsentId }}/limits` — Decrement remaining daily transaction allowance.
  4. `DELETE /v1/consents/{{ $json.staleConsentId }}` — Revoke expired single-use PIS consent.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate multi-bank AIS transactions (`GET /v2/ais/accounts/{{ $json.sourceIban }}/transactions`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (Balance Webhook + GraphQL FX/Yield + PDF Nostro Statement) via **Merge Node** on composite key `sweepId + sourceIban`.
* Enforce error taxonomy (`HTTP 400` immediate `POISON_PILL_400` DLQ; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Secondary Bank Payment Rail, then `treasury_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound Open Banking Balance Payload (`POST /v1/treasury/cash-event`)
```json
{
  "sweepId": "SWP-2026-11-7041",
  "currency": "EUR",
  "sourceIban": "DE89370400440532013000",
  "targetIban": "NL91ABNA0417164300",
  "targetBic": "ABNANL2AXXX",
  "activeConsentId": "CONS-PSD2-8812",
  "treasurerPhone": "+41 44 555 01 99",
  "treasurerEmail": "c.lindner@global-treasury.ch",
  "valueDate": "2026-11-18T15:00:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `TREASURY_SWEEP_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "treasuryRates": {
      "targetPegBalanceCents": 50000000,
      "fxRateToUsd": 1.0850,
      "sourceAccountYieldBps": 25,
      "targetMmYieldBps": 385,
      "wireFeeCents": 1500,
      "staleConsentId": "CONS-PSD2-OLD-1102"
    }
  }
}
```

#### 6.3 Synthetic Binary Nostro Bank Statement PDF Text
```text
======================================================================
             EUROPEAN NOSTRO EOD STATEMENT (ISO 20022 CAMT.053)
======================================================================
Statement ID    : CAMT-053-704188
Account IBAN    : DE89370400440532013000
Value Date      : 18/11/2026
Opening Balance : 120000000 cents
Total Credits   :  85000000 cents
Total Debits    :  15000000 cents
Closing Balance : 190000000 cents
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.psd2-hub.internal/v2/ais/transactions?cursor=YWlzX3BhZ2VfMg==>; rel="next"`, `X-RateLimit-Remaining: 2`, `X-RateLimit-Reset: 1795000480`
* **Page 2 (Terminal):** No `Link` header; returns final intraday Nostro settlement entries.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path Overnight Cash Sweep** | Valid HMAC, valid IBAN/BIC, Closing €1.9M vs Peg €500k (Sweep €1.4M), Treasurer approves. | Net yield $= +12,500\text{ cents}$ (€125/night); HITL approved; POST/PUT/PATCH/DELETE succeed; Postgres updated. | Execution ID, `treasury_liquidity_sweeps` row, telemetry rows. |
| **TC-02** | **HMAC Forgery Rejection** | Corrupted `x-psd2-signature-sha256` header. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 11 minutes stale (`now - 660,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift check. |
| **TC-04** | **Duplicate Sweep Prevention** | Identical `sweepId + sourceIban` sent twice. | Dropped by `$getWorkflowStaticData` mutex cache (preventing overdraft). | Second Execution ID stopping at Phase 2. |
| **TC-05** | **PDF Balance Reconciliation Break** | Statement Closing differs from `Opening + Credits - Debits`. | Caught in Phase 4; marked `RECON_FAILED` and quarantined to DLQ without initiating payment. | DLQ row showing `NOSTRO_RECON_MISMATCH`. |
| **TC-06** | **Primary Bank Rail 503 Failover** | Primary PSD2 PIS gateway returns HTTP 503. | Seamlessly routes to Secondary Bank Rail; logs `failover_used = TRUE`. | Telemetry row + execution branch proof. |
| **TC-07** | **PIS 400 Poison Pill Non-Retry** | Rejected beneficiary currency returns HTTP 400. | Zero retries; quarantined immediately as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL FX/yield query + native PDF Nostro statement extraction with Luxon UTC date and exact balance reconciliation.
- [ ] **Phase 5:** BigInt IBAN Mod-97 + ISO 9362 SWIFT/BIC validation, overnight net-yield spread math, and `+E.164` hygiene.
- [ ] **Phase 6 & 7:** Mandatory Corporate Treasurer HITL dual-control gate for sweeps $> \$250,000$.
- [ ] **Phase 8 & 9:** FAPI OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why does your overnight yield formula divide basis points by `10,000 * 360` instead of `100 * 365`?"*
  * **Expected Answer:** One basis point is `0.01%` (`1 / 10,000`), and European EUR money-market instruments follow the standard `ACT/360` day-count convention. For a €1,400,000 sweep at a 360 bps spread (`385 - 25`), overnight gross interest is exactly `140,000,000 * 360 / 3,600,000 = 14,000 cents` (€140), leaving `12,500 cents` (€125) net after the €15 wire fee.
* **Question 2:** *"Why must the `POST /pis/domestic-payments` call include an explicit `x-idempotency-key` header in addition to your n8n static-data cache?"*
  * **Expected Answer:** If a network drop occurs *after* the bank debits the Nostro account but *before* n8n receives the HTTP 200 response, a retry without a bank-side idempotency key would wire €1.4M twice. Combining client-side mutex deduplication with bank-side `x-idempotency-key` guarantees end-to-end exactly-once money movement.
* **Question 3:** *"Why do we revoke expired consents via `DELETE /v1/consents/{staleConsentId}`?"*
  * **Expected Answer:** Under PSD2 Open Banking security standards, leaving stale payment consents active expands the attack surface if an aggregator credential is later compromised; active lifecycle revocation enforces least-privilege access.
