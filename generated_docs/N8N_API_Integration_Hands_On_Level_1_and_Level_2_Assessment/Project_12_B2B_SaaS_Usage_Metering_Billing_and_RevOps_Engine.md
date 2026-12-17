# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: B2B SaaS Usage Metering, ASC 606 Revenue & Entitlement Engine (RevOps-Core)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 11: Treasury-Sweep](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_11_Open_Banking_PSD2_Treasury_and_Liquidity_Sweeper.md) | **Project 12: RevOps-Core**

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: B2B SaaS Usage Metering, ASC 606 Revenue & Entitlement Engine (RevOps-Core) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-SAAS-PRJ-12** |
| **Industry Domain** | B2B Enterprise SaaS, Usage-Based Billing, ASC 606 Revenue Recognition & FinOps |
| **Difficulty Level** | Very Hard (Graduated Tier Rating, ASC 606 Daily Amortization, NDR Math & Billing CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | RevOps Integration Engineers, SaaS Billing API Developers, Enterprise Automation Architects |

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
 [5] MULTI-PROTOCOL    : GraphQL Contract/Pricing Mock + Stripe/CRM/Entitlement REST Mock + Meter Hook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF Executed Enterprise Order Form)
 [7] OPS ALERTS        : Slack Webhook (#revops-billing-desk) & Gmail SMTP (Invoice/ASC 606 Briefs)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (Deal-Desk Credit/Overage Gate > $15k)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
High-growth B2B AI/API SaaS platforms monetize enterprise accounts through hybrid annual platform commitments plus metered consumption overages (API tokens, compute-hours):
1. **Double-Metered Usage Events & Webhook Spoofing:** API gateway metering collectors push high-volume hourly rollups to billing pipelines. Without timing-safe HMAC-SHA256 verification and idempotent event deduplication, duplicate rollups double-charge enterprise customers and trigger executive escalations.
2. **Multi-Protocol RevOps Silos (GraphQL + REST + Binary PDF):** Custom graduated pricing tiers and active tenant feature flags live in a **GraphQL Contract Hub**, invoice drafting and API-key entitlement updates require **REST CRUD** endpoints (`POST`, `PUT`, `PATCH`, `DELETE`), and legally binding enterprise discounts arrive as **binary PDF Executed Order Forms (MSA Schedule A)**.
3. **Graduated Usage Rating, ASC 606 Amortization & Net Dollar Retention (NDR):** Enterprise CFO audits fail when billing scripts misapply graduated vs volume tiers or recognize annual upfront cash immediately rather than computing exact **ASC 606 daily deferred-revenue amortization** in integer cents.
4. **Billing Gateway Rate Quotas & OAuth2 Expiry:** Month-end billing runs simultaneously close thousands of tenant cycles, triggering Stripe/ERP HTTP 429 rate throttling and OAuth2 token stampedes.
5. **High-Value Overage/Credit Governance:** Issuing surprise overage invoices or manual credit memos exceeding $15,000 without Deal-Desk Finance HITL sign-off damages strategic enterprise renewals.

#### 2.2 The Automation Solution
Candidates must engineer **RevOps-Core** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **Graduated Tiered Usage Rating Engine** calculating exact overage charges slice-by-slice across multi-tier brackets in integer cents.
  3. **ASC 606 Daily Deferred-Revenue Amortization & Net Dollar Retention (NDR%) Calculator** computing exact recognized vs deferred revenue based on elapsed contract days.
  4. **Binary PDF Executed Enterprise Order Form Parser & TCV Checksum Validator** reconciling signed annual commitment against GraphQL CRM records.
  5. **RFC 5988 `Link` Header Cursor Pagination** harvesting raw metered usage pages with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Backup Billing Ledger + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Usage Meter Rollup Webhook POST /v1/revops/meter-rollup] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Rollup| X3[Drop Duplicate & Log Audit]
    E -->|Unique Rollup| F[Phase 3: Upstream GraphQL Contract Tiers & Entitlements Query]
    F --> G[Phase 4: Binary PDF Enterprise Order Form Extraction + TCV Checksum]
    G --> H[Phase 5: Graduated Tier Rating, ASC 606 Amortization, NDR% & +E.164 Hygiene]
    H --> I{Phase 6: Overage Governance Matrix}
    I -->|Overage Invoice > $15,000| J[Phase 7: Mandatory Deal-Desk Finance HITL Gate]
    I -->|Standard Metered Cycle| K[Phase 8: RFC 5988 Paginated Raw Meter Event Loop]
    J -->|Finance Approves Invoice| L[Phase 9: Coordinated Billing & Entitlement REST CRUD]
    J -->|Finance Grants Grace Credit| M[Log Credit Waiver to PostgreSQL]
    L -->|POST /invoices/drafts| L1[POST Create Draft Overage Invoice]
    L -->|PUT /entitlements/tenant| L2[PUT Upsert Expanded Quota Entitlements]
    L -->|PATCH /subscriptions/plan| L3[PATCH Update Enterprise Tier Flag]
    L -->|DELETE /api-keys/overage-block| L4[DELETE Lift Temporary Rate-Throttle Lock]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup Ledger Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #revops-billing-desk]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to revops_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS saas_usage_billing_ledger (
    rollup_id               VARCHAR(64) PRIMARY KEY,
    tenant_id               VARCHAR(64) NOT NULL,
    contract_id             VARCHAR(64) NOT NULL,
    metered_units           BIGINT NOT NULL,
    overage_charge_cents    BIGINT NOT NULL,
    asc606_recognized_cents BIGINT NOT NULL,
    asc606_deferred_cents   BIGINT NOT NULL,
    ndr_percentage          NUMERIC(6, 2) NOT NULL,
    billing_phone_e164      VARCHAR(20) NOT NULL,
    billing_email           VARCHAR(128) NOT NULL,
    billing_status          VARCHAR(32) NOT NULL CHECK (billing_status IN ('INVOICED', 'PENDING_HITL', 'CREDIT_WAIVED', 'CONTRACT_MISMATCH')),
    billing_period_utc      TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS revops_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    rollup_id               VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS revops_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    rollup_id               VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_revops_tenant ON saas_usage_billing_ledger (tenant_id);
CREATE INDEX idx_revops_dlq_class ON revops_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/revops/meter-rollup` verifies `x-revops-signature-sha256` via `crypto.timingSafeEqual` and checks `|now - x-revops-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `rollupId + tenantId + billingPeriod` inside `$getWorkflowStaticData('global').seenRollups`.

#### 📊 Phase 3: Upstream GraphQL Contract Tiers & Entitlements Query
* Execute `POST /graphql` with variables `{"tenantId": "{{ $json.tenantId }}"}` retrieving `contractId`, `includedUnits`, `graduatedTiers` (`[{upToUnits, centsPerUnit}]`), `priorPeriodArrCents`, `subscriptionId`, and `activeThrottleBlockId`.

#### 📄 Phase 4: Binary PDF Executed Order Form Extraction & TCV Checksum
* Ingest `executed_order_form.pdf` via native `Extract from File (PDF)`.
* Extract Order Form ID (`ORD-MSA-[0-9]{6}`), Effective Start Date (`DD/MM/YYYY` normalized to Luxon UTC ISO 8601), Annual Platform Fee Cents, Contract Term Days (`365`), and validate that `AnnualFee + SetupFee === TOTAL_CONTRACT_VALUE_CENTS`.

#### 🧠 Phase 5: Graduated Usage Rating, ASC 606 Amortization, NDR% & Contact Hygiene
1. **Graduated Tiered Usage Rating Engine (Integer Cents):**
   * Subtract `includedUnits` from `meteredUnits` to obtain `billableOverageUnits`. Slice billable units across graduated brackets (e.g., first 100k units @ 12¢/unit, next 200k units @ 8¢/unit, >300k units @ 5¢/unit) to compute exact `overageChargeCents`.
2. **ASC 606 Daily Deferred-Revenue Amortization Math:**
   $$\text{RecognizedCents} = \operatorname{round}\left(\text{AnnualPlatformFeeCents} \times \frac{\text{ElapsedDays}}{\text{ContractTermDays}}\right), \quad \text{DeferredCents} = \text{AnnualPlatformFeeCents} - \text{RecognizedCents}$$
3. **Net Dollar Retention (NDR%) Formula:**
   $$\text{NDR}\% = \frac{\text{CurrentAnnualizedRunRate}}{\text{PriorPeriodArr}} \times 100$$
4. **Billing Admin Hygiene:** Format phone to `+E.164` and validate RFC 5322 email.

#### 🚦 Phase 6 & 7: Mandatory Deal-Desk Finance HITL Gate
* If `overage_charge_cents > 1500000` ($15,000+): pause for Deal-Desk Finance HITL review before generating final invoice draft.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method Billing/Entitlement REST CRUD
* Maintain Billing/CRM OAuth2 token in `$getWorkflowStaticData('global').revopsToken` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs:
  1. `POST /v1/billing/invoices/drafts` — Draft itemized overage invoice + ASC 606 schedule line.
  2. `PUT /v1/entitlements/{{ $json.tenantId }}` — Upsert expanded burst quota policy.
  3. `PATCH /v1/subscriptions/{{ $json.subscriptionId }}` — Update subscription expansion tier flag.
  4. `DELETE /v1/api-keys/blocks/{{ $json.activeThrottleBlockId }}` — Lift temporary overage rate-throttle block once invoice is approved.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate raw tenant meter events (`GET /v2/metering/events?tenant={{ $json.tenantId }}`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (Meter Webhook + GraphQL Contract + PDF Order Form) via **Merge Node** on composite key `rollupId + tenantId`.
* Enforce error taxonomy (`HTTP 400` immediate `POISON_PILL_400` DLQ; `HTTP 429` jittered exponential backoff; `HTTP 500/503` Hot Failover to Secondary Billing Ledger, then `revops_dead_letter_queue`).

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound Meter Rollup Payload (`POST /v1/revops/meter-rollup`)
```json
{
  "rollupId": "MTR-2026-11-9051",
  "tenantId": "TEN-ACME-GLOBAL",
  "meteredUnits": 350000,
  "elapsedContractDays": 180,
  "billingPhone": "+1 (650) 555-0124",
  "billingEmail": "ap-finance@acme-enterprise.io",
  "billingPeriodUtc": "2026-11-18T00:00:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `REVOPS_CORE_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "enterpriseContract": {
      "contractId": "CNT-ENT-2026-441",
      "subscriptionId": "SUB-STR-99102",
      "activeThrottleBlockId": "BLK-API-4402",
      "includedUnits": 100000,
      "priorPeriodArrCents": 12000000,
      "graduatedTiers": [
        { "minUnits": 0, "maxUnits": 100000, "centsPerUnit": 12 },
        { "minUnits": 100000, "maxUnits": 300000, "centsPerUnit": 8 },
        { "minUnits": 300000, "maxUnits": null, "centsPerUnit": 5 }
      ]
    }
  }
}
```

#### 6.3 Synthetic Binary Executed Order Form PDF Text
```text
======================================================================
             ENTERPRISE SAAS ORDER FORM — MSA SCHEDULE A
======================================================================
Order Form ID   : ORD-MSA-905122
Tenant ID       : TEN-ACME-GLOBAL
Effective Date  : 22/05/2026
Contract Term   : 365 days
Annual Fee      : 14600000 cents
Onboarding Fee  :   400000 cents
TOTAL_CONTRACT_VALUE_CENTS: 15000000
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.metering-hub.internal/v2/events?cursor=bWV0ZXJfcGFnZV8y>; rel="next"`, `X-RateLimit-Remaining: 5`, `X-RateLimit-Reset: 1795000540`
* **Page 2 (Terminal):** No `Link` header; returns final hourly compute consumption records.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path High-Usage Overage + ASC 606** | Valid HMAC, 350k units (250k overage), 180/365 elapsed days, Finance approves. | Graduated overage $= 2,400,000\text{ cents}$ ($24,000); ASC 606 recognized $= 7,200,000\text{ cents}$; CRUD executed; Postgres updated. | Execution ID, `saas_usage_billing_ledger` row, telemetry rows. |
| **TC-02** | **HMAC Forgery Rejection** | Corrupted `x-revops-signature-sha256` header. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log terminating at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 8 minutes stale (`now - 480,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift check. |
| **TC-04** | **Duplicate Meter Rollup Block** | Identical `rollupId + tenantId` sent twice. | Dropped by `$getWorkflowStaticData` mutex cache (zero double-billing). | Second Execution ID stopping at Phase 2. |
| **TC-05** | **PDF Order Form TCV Mismatch** | `AnnualFee + OnboardingFee` disagrees with `TOTAL_CONTRACT_VALUE_CENTS`. | Caught in Phase 4; marked `CONTRACT_MISMATCH` and quarantined to DLQ without invoicing. | DLQ row showing `PDF_TCV_MISMATCH`. |
| **TC-06** | **Primary Billing API 503 Failover** | Primary Billing API returns HTTP 503. | Seamlessly routes to Secondary Billing Ledger; logs `failover_used = TRUE`. | Telemetry row + execution branch proof. |
| **TC-07** | **Billing 400 Poison Pill Non-Retry** | Closed subscription ID returns HTTP 400. | Zero retries; quarantined immediately as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL contract/tier query + native PDF Order Form extraction with Luxon UTC date and TCV checksum.
- [ ] **Phase 5:** Graduated slice-by-slice rating math, ASC 606 daily amortization, NDR% formula, and `+E.164` hygiene.
- [ ] **Phase 6 & 7:** Mandatory Deal-Desk Finance HITL gate for overage invoices $> \$15,000$.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Explain the difference between Graduated Tiered Pricing and Volume Tiered Pricing using the 250,000 overage units in TC-01."*
  * **Expected Answer:** Under **Graduated** pricing, each slice is rated independently: the first 100,000 overage units cost `100,000 * 12¢ = 1,200,000 cents` ($12,000), and the remaining 150,000 units cost `150,000 * 8¢ = 1,200,000 cents` ($12,000), totaling **$24,000**. Under **Volume** pricing, all 250,000 units would drop to 8¢ ($20,000). Confusing the two creates a $4,000 billing dispute per enterprise customer.
* **Question 2:** *"Under ASC 606, why is `recognized + deferred` guaranteed to equal `AnnualPlatformFeeCents` (`14,600,000 cents`) to the exact cent?"*
  * **Expected Answer:** By computing `recognized = Math.round(annualFee * (180 / 365))` (`7,200,000 cents`) and deriving `deferred = annualFee - recognized` (`7,400,000 cents`), both sides always balance exactly to the penny with zero rounding drift on the balance sheet.
* **Question 3:** *"Why must `DELETE /api-keys/blocks/{activeThrottleBlockId}` execute only after `POST /invoices/drafts` and `PUT /entitlements/{tenantId}` succeed?"*
  * **Expected Answer:** Lifting the API rate-throttle block before expanding the tenant's entitlement quota or drafting the approved overage invoice allows unmonitored traffic spikes to re-trigger the throttle immediately or consume unpaid compute.
