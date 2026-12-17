# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Global HRIS Onboarding, Multi-Country Payroll & EOR Sync Hub (Global-Pay-Mesh)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 08: Grid-Pulse](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_08_Smart_Grid_Energy_Telemetry_and_Demand_Response_Bridge.md) | **Project 09: Global-Pay-Mesh** | [Project 10: Aero-MRO-Sync](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_10_Aviation_MRO_Flight_Operations_and_AOG_Dispatch_Mesh.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Global HRIS Onboarding, Multi-Country Payroll & EOR Sync Hub (Global-Pay-Mesh) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-HRTC-PRJ-09** |
| **Industry Domain** | Enterprise HR Tech, Global Payroll, Employer-of-Record (EOR) & IAM Lifecycle |
| **Difficulty Level** | Very Hard (IBAN Mod-97, AES-256-GCM PII Encryption, Progressive Marginal Tax & Payroll CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | HRIS Integration Developers, Payroll API Engineers, Identity & Automation Architects |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN SPECIFICATION
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, HTTP Request, Code, Merge, Split in Batches, Wait
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or local Docker) with full DDL schema
 [3] API TESTING SUITE : Postman Desktop Client (Exported Collection v2.1 with parameterized tests)
 [4] CRYPTOGRAPHIC LIB : Node.js "crypto" module (HMAC, timingSafeEqual, AES-256-GCM encryption)
 [5] MULTI-PROTOCOL    : GraphQL Org/Tax-Bracket Mock + Payroll/IAM REST Mock + HRIS Hire Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF Signed Offer & Tax Declaration)
 [7] OPS ALERTS        : Slack Webhook (#global-payroll-ops) & Gmail SMTP (Payroll Audit Receipts)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Payroll Director Bonus Gate > $10k)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Multinational enterprises onboard remote employees across 30+ countries using HRIS platforms (Workday), Employer-of-Record (EOR) payroll providers (Deel/Remote), and Identity Providers (Okta):
1. **Ghost-Employee Injection & Duplicate Payroll Webhooks:** HRIS hire/off-cycle bonus webhooks fire across public bridges. Without constant-time HMAC-SHA256 validation and stateful deduplication, spoofed or replayed events disburse duplicate sign-on bonuses.
2. **Multi-Protocol HR/Payroll Silos (GraphQL + REST + Binary PDF):** Cost centers and statutory country tax brackets live in a **GraphQL Finance Directory**, payroll runs and IAM group updates require full **REST CRUD** calls, and countersigned employment offers arrive as **binary PDF contracts**.
3. **Invalid IBAN Routing, Marginal Tax Math & PII Exposure:** A single mistyped EU IBAN bounces international SEPA payroll wires ($45 penalty + delayed pay). Computing mid-month prorated pay across progressive marginal tax brackets demands deterministic integer-cent arithmetic, and storing raw employee Tax IDs / IBANs in plaintext violates GDPR Art. 32—requiring **AES-256-GCM authenticated encryption**.
4. **Payroll API Rate Quotas & OAuth2 Expiry:** Month-end payroll cutoff bursts trigger HTTP 429 throttling and OAuth2 token stampedes.
5. **Unilateral Off-Cycle Bonus Risk:** Disbursing off-cycle sign-on bonuses exceeding $10,000 without Payroll Director HITL sign-off breaches SOX financial controls.

#### 2.2 The Automation Solution
Candidates must engineer **Global-Pay-Mesh** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **ISO 13616 IBAN Modulo-97 Checksum Validator** (rearrange first 4 chars to end, map `A=10..Z=35`, BigInt modulo 97 === 1).
  3. **AES-256-GCM Authenticated Encryption** inside n8n Code node (random 12-byte IV + 16-byte AuthTag) encrypting IBAN & Tax ID before PostgreSQL persistence.
  4. **Prorated Mid-Month Salary & Progressive Marginal Tax-Bracket Engine** in integer cents.
  5. **RFC 5988 `Link` Header Cursor Pagination** harvesting global contractor timesheets with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Backup Payroll Processor + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: HRIS Hire & Payroll Webhook POST /v1/hris/payroll-sync] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Cycle| X3[Drop Duplicate & Log Audit]
    E -->|Unique Cycle| F[Phase 3: Upstream GraphQL Cost-Center & Tax-Bracket Query]
    F --> G[Phase 4: Binary PDF Signed Offer Letter Extraction + Salary Checksum]
    G --> H[Phase 5: IBAN Mod-97, Marginal Tax Math, AES-256-GCM PII & +E.164 Hygiene]
    H --> I{Phase 6: SOX Financial Control Matrix}
    I -->|Sign-On Bonus > $10,000| J[Phase 7: Mandatory Payroll Director HITL Gate]
    I -->|Standard Payroll Run| K[Phase 8: RFC 5988 Paginated Global Timesheet Loop]
    J -->|Director Approves Bonus| L[Phase 9: Coordinated Payroll & Okta IAM REST CRUD]
    J -->|Director Rejects| M[Log Rejection to PostgreSQL]
    L -->|POST /payroll/runs| L1[POST Create EOR Payroll Disbursement]
    L -->|PUT /employees/bank| L2[PUT Upsert Verified Bank Account]
    L -->|PATCH /okta/users/groups| L3[PATCH Assign Cost-Center IAM Groups]
    L -->|DELETE /iam/temp-tokens| L4[DELETE Revoke Onboarding Temp Token]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup EOR Failover]
    O -->|200 OK| P[Persist Encrypted Record to PostgreSQL & Alert #global-payroll-ops]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to payroll_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS global_payroll_runs (
    payroll_run_id          VARCHAR(64) PRIMARY KEY,
    employee_id             VARCHAR(64) NOT NULL,
    country_iso2            CHAR(2) NOT NULL,
    iban_mod97_valid        BOOLEAN NOT NULL,
    encrypted_iban_gcm      TEXT NOT NULL,
    prorated_gross_cents    BIGINT NOT NULL,
    sign_on_bonus_cents     BIGINT NOT NULL,
    marginal_tax_cents      BIGINT NOT NULL,
    net_disbursement_cents  BIGINT NOT NULL,
    employee_phone_e164     VARCHAR(20) NOT NULL,
    employee_email          VARCHAR(128) NOT NULL,
    payroll_status          VARCHAR(32) NOT NULL CHECK (payroll_status IN ('DISBURSED', 'PENDING_HITL', 'REJECTED', 'IBAN_INVALID')),
    start_date_utc          TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS eor_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    payroll_run_id          VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS payroll_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    payroll_run_id          VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_payroll_emp ON global_payroll_runs (employee_id);
CREATE INDEX idx_payroll_dlq_class ON payroll_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/hris/payroll-sync` verifies `x-hris-signature-sha256` via `crypto.timingSafeEqual` and checks `|now - x-hris-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `payrollRunId + employeeId` inside `$getWorkflowStaticData('global').seenPayrollRuns`.

#### 🌍 Phase 3: Upstream GraphQL Cost-Center & Statutory Tax-Bracket Query
* Issue `POST /graphql` with variables `{"countryIso2": "{{ $json.countryIso2 }}", "department": "{{ $json.department }}"}` retrieving progressive monthly tax brackets `[{upToCents, rate}]`, `oktaGroupId`, and `costCenterCode`.

#### 📄 Phase 4: Binary PDF Signed Offer Letter Extraction & Checksum
* Ingest `signed_offer_letter.pdf` via native `Extract from File (PDF)`.
* Extract Offer ID (`OFR-EUR-[0-9]{6}`), Start Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), Monthly Base Salary Cents, Sign-On Bonus Cents, and validate total equals `TOTAL_FIRST_MONTH_COMP_CENTS`.

#### 🧠 Phase 5: IBAN Mod-97, Progressive Marginal Tax, AES-256-GCM PII & Contact Hygiene
1. **ISO 13616 IBAN Modulo-97 Validator (BigInt):**
   * Strip spaces, move first 4 characters to end, convert letters `A=10..Z=35`, evaluate `BigInt(numericString) % 97n === 1n`. Valid test German IBAN: `DE89370400440532013000`.
2. **Mid-Month Proration & Progressive Marginal Tax Engine (Integer Cents):**
   * Prorate base salary by working days (`Math.round(monthlyBaseCents * (workedDays / totalMonthDays))`), add sign-on bonus, and compute marginal tax slice-by-slice across GraphQL brackets (e.g., 0–$2,000 @ 10%, $2,000–$8,000 @ 25%, >$8,000 @ 40%).
3. **AES-256-GCM Field-Level Encryption (`crypto.createCipheriv`):**
   * Encrypt raw `iban` using `$env.PAYROLL_AES256_KEY` (32 bytes) and random 12-byte IV (`crypto.randomBytes(12)`), storing `ivHex:authTagHex:cipherHex` in `encrypted_iban_gcm` so raw IBAN never sits unencrypted in PostgreSQL.
4. **Employee Contact Hygiene:** Normalize phone to `+E.164` and validate corporate email via RFC 5322 regex.

#### 🚦 Phase 6 & 7: Mandatory Payroll Director HITL Gate (SOX Control)
* If `sign_on_bonus_cents > 1000000` ($10,000+): pause for Payroll Director HITL approval before creating EOR disbursement runs.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method Payroll/IAM REST CRUD
* Maintain EOR OAuth2 Bearer token in `$getWorkflowStaticData('global').eorToken` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs:
  1. `POST /v1/eor/payroll-runs` — Create net salary & bonus disbursement batch.
  2. `PUT /v1/employees/{{ $json.employeeId }}/bank-accounts` — Idempotently upsert verified SEPA IBAN.
  3. `PATCH /v1/okta/users/{{ $json.employeeId }}/groups` — Provision department IAM group entitlements.
  4. `DELETE /v1/iam/temp-tokens/{{ $json.onboardingTokenId }}` — Revoke temporary pre-hire onboarding token.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate global timesheet logs (`GET /v2/eor/timesheets`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (HRIS Webhook + GraphQL Tax Brackets + PDF Signed Offer) via **Merge Node** on composite key `payrollRunId + employeeId`.
* Enforce error taxonomy (`HTTP 400` immediate `POISON_PILL_400` DLQ; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Secondary EOR Processor, then `payroll_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound HRIS Payroll Sync Payload (`POST /v1/hris/payroll-sync`)
```json
{
  "payrollRunId": "PAY-2026-11-4402",
  "employeeId": "EMP-DE-8831",
  "countryIso2": "DE",
  "department": "PLATFORM_ENG",
  "onboardingTokenId": "TMP-TOK-9921",
  "iban": "DE89 3704 0044 0532 0130 00",
  "workedDays": 15,
  "totalMonthDays": 30,
  "employeePhone": "+49 (0) 30 901820",
  "employeeEmail": "lukas.weber@global-corp.de",
  "startDate": "2026-11-16T00:00:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `GLOBAL_PAY_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "countryPayrollConfig": {
      "countryIso2": "DE",
      "costCenterCode": "CC-ENG-EU01",
      "oktaGroupId": "GRP-OKTA-PLAT-44",
      "monthlyTaxBrackets": [
        { "minCents": 0, "maxCents": 200000, "rate": 0.10 },
        { "minCents": 200000, "maxCents": 800000, "rate": 0.25 },
        { "minCents": 800000, "maxCents": null, "rate": 0.40 }
      ]
    }
  }
}
```

#### 6.3 Synthetic Binary Signed Offer Letter PDF Text
```text
======================================================================
             GLOBAL CORP EMPLOYMENT OFFER & COMP SCHEDULE
======================================================================
Offer ID         : OFR-EUR-883104
Employee ID      : EMP-DE-8831
Start Date       : 16/11/2026
Monthly Base     :  800000 cents
Sign-On Bonus    : 1200000 cents
TOTAL_FIRST_MONTH_COMP_CENTS: 2000000
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.eor-payroll.internal/v2/timesheets?cursor=dGltZXNoZWV0X3Ay>; rel="next"`, `X-RateLimit-Remaining: 5`, `X-RateLimit-Reset: 1795000360`
* **Page 2 (Terminal):** No `Link` header; returns final approved contractor timesheet entries.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path Mid-Month Hire + Bonus** | Valid HMAC, valid IBAN `DE89...`, 15/30 proration ($4,000) + $12,000 bonus, Director approves. | Taxable $16k $\rightarrow$ marginal tax $4,900, net $11,100; IBAN encrypted AES-256-GCM; CRUD executed; Postgres updated. | Execution ID, `global_payroll_runs` row showing ciphertext IBAN. |
| **TC-02** | **HMAC Forgery Rejection** | Corrupted `x-hris-signature-sha256`. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 8 minutes stale (`now - 480,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift check. |
| **TC-04** | **Duplicate Payroll Disbursement Block** | Same `payrollRunId + employeeId` sent twice. | Dropped by `$getWorkflowStaticData` mutex cache (preventing double salary payout). | Second Execution ID stopping at Phase 2. |
| **TC-05** | **Invalid IBAN Mod-97 Checksum** | Corrupted IBAN `DE89370400440532013099`. | Fails `BigInt % 97n === 1n`; quarantined to `payroll_dead_letter_queue` as `INVALID_IBAN_MOD97`. | DLQ row showing `iban_mod97_valid = FALSE`. |
| **TC-06** | **Primary EOR 503 Hot Failover** | Primary Payroll API returns HTTP 503. | Seamlessly fails over to Secondary EOR Processor; logs `failover_used = TRUE`. | Telemetry row + execution branch proof. |
| **TC-07** | **Payroll 400 Poison Pill Non-Retry** | Unknown cost center returns HTTP 400. | Zero retries; quarantined immediately as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL tax-bracket query + native PDF offer letter extraction with Luxon UTC date and compensation checksum.
- [ ] **Phase 5:** ISO 13616 BigInt IBAN Mod-97 validator, progressive marginal tax engine, AES-256-GCM authenticated encryption, and `+E.164` hygiene.
- [ ] **Phase 6 & 7:** Mandatory Payroll Director HITL gate for bonuses $> \$10,000$.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why must the ISO 13616 IBAN Modulo-97 check use JavaScript `BigInt` instead of standard `Number`?"*
  * **Expected Answer:** A converted 22-character German IBAN produces a 24-digit integer, far exceeding `Number.MAX_SAFE_INTEGER` ($9 \times 10^{15}$, 16 digits). Using standard JS `Number` silently rounds off the least significant digits, corrupting the modulo-97 remainder and letting invalid bank accounts pass.
* **Question 2:** *"Why did you choose `AES-256-GCM` with a random 12-byte IV over `AES-256-ECB` or `AES-256-CBC` for encrypting employee IBANs?"*
  * **Expected Answer:** `AES-256-GCM` provides authenticated encryption (confidentiality + integrity via the 16-byte authentication tag), preventing ciphertext tampering and padding-oracle attacks, while a unique 12-byte random IV ensures identical bank accounts produce completely distinct ciphertexts.
* **Question 3:** *"Verify the progressive marginal tax calculation on $16,000 taxable gross using the GraphQL brackets (0–$2k @ 10%, $2k–$8k @ 25%, >$8k @ 40%)."*
  * **Expected Answer:** Slice 1: `$2,000 * 10% = $200`. Slice 2: `$6,000 * 25% = $1,500`. Slice 3: `$8,000 * 40% = $3,200`. Total marginal tax = `$200 + $1,500 + $3,200 = $4,900` (`490000 cents`), leaving `$11,100` net disbursement.
