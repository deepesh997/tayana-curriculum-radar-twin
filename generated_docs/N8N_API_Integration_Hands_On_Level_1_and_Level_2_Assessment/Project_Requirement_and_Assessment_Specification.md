# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Global Multi-Cloud Enterprise API Clearinghouse & Asynchronous Webhook Settlement Gateway (GEC-Gateway)
### Cumulative Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | **GEC-Gateway Specification**

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Global Multi-Cloud Enterprise API Clearinghouse & Asynchronous Webhook Settlement Gateway (GEC-Gateway) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-L1L2-PRJ** |
| **Difficulty Level** | Very Hard (Enterprise Multi-Protocol Clearinghouse & Distributed Systems Architecture) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Architecture Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all Zero-Tolerance Gates) |
| **Target Audience** | Enterprise Automation Engineers, API Integration Developers, Cloud Solutions Architects |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

Candidates must configure and connect the following tools upfront before beginning their build. No project may be delivered with mocked static text where an active API or tool integration is specified:

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN SPECIFICATION
====================================================================================================
 [1] WORKFLOW ENGINE       : n8n (v1.40+) — Webhook, HTTP Request, Code, Merge, Wait, File nodes
 [2] RELATIONAL DATABASE   : PostgreSQL (Supabase, Neon, Railway, or local Docker)
 [3] API TESTING & CLIENT  : Postman Desktop Client (Exported Collection v2.1 required)
 [4] CRYPTOGRAPHIC RUNTIME : Node.js "crypto" module inside n8n Code Nodes (HMAC, timingSafeEqual, AES)
 [5] MULTI-PROTOCOL MOCKS  : GraphQL Mock Endpoint + REST Currency API Mock + Banking Gateway Mock
 [6] DOCUMENT PARSER       : n8n native "Extract from File" (PDF Text Extraction)
 [7] AUDITING & NOTICES    : Gmail SMTP / SendGrid (HTML settlement digests) & Slack Webhook (DLQ alerts)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Global multi-cloud e-commerce marketplaces and cross-border SaaS aggregators process millions of dollars daily in merchant settlement disbursements. The clearinghouse engineering operations team faces severe vulnerabilities:
1. **Replay Inundation & Timing-Attack Vulnerabilities:** Upstream checkout engines experience network blips and retry webhook deliveries. Traditional systems compare incoming cryptographic signatures using standard string equality (`===`), making them vulnerable to side-channel timing attacks. Furthermore, missing bi-directional timestamp drift checks allow replay attacks days later.
2. **Multi-Protocol Silos (REST + GraphQL + Binary PDFs):** Merchant metadata is exposed via an upstream **GraphQL API**, live foreign exchange rates are served by a paginated **REST API** with opaque headers, and third-party warehouse deduction charges are delivered as unstructured **binary PDF invoices**. Disparate data protocols cause pipeline crashes and manual data keying delays.
3. **API Rate-Limit Quota Brownouts (HTTP 429):** Downstream currency exchange APIs enforce aggressive rate limits. Static wait delays either run too slow or crash the API quota, while unhandled 429 responses fail workflows without retrying.
4. **The Concurrency Thundering Herd (OAuth2 Outages):** When a shared banking OAuth2 Bearer token expires during a flash-sale burst, dozens of concurrent n8n workers fire simultaneous token refresh requests, causing the banking identity server to flag a brute-force attack and lock out the clearinghouse.
5. **Silent Banking Outages & Dropped Funds:** Primary banking gateways experience transient 503 brownouts. Basic workflows fail silently without logging transactions into a persistent Dead Letter Queue (DLQ) or activating hot secondary failovers.

#### 2.2 The Automation Solution
Candidates must architect, build, configure, test, and document an end-to-end **Global Multi-Cloud Enterprise API Clearinghouse & Asynchronous Webhook Settlement Gateway (GEC-Gateway)** in n8n. 

The system synthesizes all topics from the **API Integration Knowledge Universe (Topics 1–11)**, the **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**:
* **Phase 1 (Immediate Ingestion & Timing-Safe HMAC):** Asynchronous Webhook intake returning immediate HTTP 202 Accepted. Validates hex-encoded HMAC-SHA256 signatures over raw request body buffers using Node.js `crypto.timingSafeEqual`.
* **Phase 2 (Replay Window & Stateful Deduplication):** Enforces bi-directional RFC 3339 clock drift validation ($\le \pm 300\text{s}$) and in-memory idempotency deduplication via `$getWorkflowStaticData('global')`.
* **Phase 3 (GraphQL API Orchestration):** Dispatches an authenticated GraphQL POST query to fetch merchant organizational tier metadata.
* **Phase 4 (Unstructured Binary PDF Extraction):** Ingests binary PDF invoices, extracts itemized deductions via regular expression tokenizers, and verifies checksum math against stated invoice totals.
* **Phase 5 (Ragged Array Flattening & Data Hygiene):** Flattens deeply nested parent-child ERP structures in a JavaScript Code node while sanitizing contact telephone numbers to international `+E.164` format and validating RFC 5322 emails against disposable domain blacklists.
* **Phase 6 (Header-Based RFC 5988 Cursor Pagination):** Traverses paginated REST API responses by extracting cursor URLs from `Link` HTTP response headers and decoding Base64 tokens.
* **Phase 7 (Adaptive Token-Bucket Rate Limiter):** Dynamically calculates sleep intervals based on `X-RateLimit-Reset` and `X-RateLimit-Remaining` headers, feeding an n8n Wait node.
* **Phase 8 (Multi-Stream Composite Key Join):** Consolidates GraphQL metadata, paginated FX rates, and binary PDF deductions using an n8n `Merge` node in `Merge By Key` mode on composite key `merchantId + '_' + currencyPair`.
* **Phase 9 (Zero-Downtime OAuth2 Token Mutex):** Manages OAuth2 client credentials lifecycles with an in-memory concurrency mutex lock and a proactive 60-second safety buffer.
* **Phase 10 (Fault Tolerance, Hot Failover & Dead Letter Queue):** Dispatches payouts with exponential backoff and randomized jitter, switches to a Secondary Banking Gateway on HTTP 503, and buffers unrecoverable errors into a canonical PostgreSQL Dead Letter Queue (DLQ).

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Inbound Webhook POST /v1/clearinghouse/ingest] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid / Mismatch| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window Check +/- 300s]
    
    C -->|Clock Drift > 300s| X2[HTTP 403 Forbidden: REPLAY_ATTACK & Terminate]
    C -->|Fresh Timestamp| D[Phase 1: Return Immediate HTTP 202 Accepted]
    
    D --> E[Phase 2: In-Memory Static Idempotency Mutex Cache]
    E -->|Duplicate Hash Exists| X3[Drop Duplicate & Record Replay Warning]
    E -->|Unique Transaction| F[Phase 3: Dispatch GraphQL Query for Merchant Profile]
    
    F -->|Merchant GraphQL Response| G[Phase 4: Ingest Binary PDF & Extract Deductions Table]
    G -->|Extracted Deductions JSON| H[Phase 5: Recursive Ragged Array Flattening Code Node]
    
    H --> I[Phase 5: International Contact Hygiene +E.164 & Disposable Email Filter]
    I -->|Disposable Burner Domain| X4[Route to Fraud Quarantine Table]
    I -->|Sanitized Profile| J[Phase 6: Paginated FX Rate Harvester Loop with RFC 5988 Link Headers]
    
    J --> K[Phase 7: Adaptive Token-Bucket Wait Node Pacing]
    K --> J
    J -->|Terminal Page Reached| L[Phase 8: Multi-Stream Composite Key Merge Node Triangulation]
    
    L --> M[Phase 9: Inspect OAuth2 Token Cache with 60s Proactive Safety Buffer]
    M -->|Token Expired / Missing| N[Phase 9: Acquire Mutex & Execute POST /oauth/token]
    M -->|Token Valid| O[Inject Cached Bearer Token]
    N --> O
    
    O --> P[Phase 10: Dispatch Primary Banking Payout Continue on Fail]
    P -->|200 Success| Q[Write to Master Settlement Ledger & Send HTML Summary Email]
    P -->|429 Rate Limited| R[Parse Retry-After & Apply Full-Jitter Exponential Backoff]
    R --> P
    P -->|503 Service Unavailable| S[Phase 10: Hot Failover to Secondary Banking Gateway]
    S -->|Secondary 200 OK| Q
    S -->|Secondary Failed / Poison Pill 400| T[Phase 10: Canonical Dead Letter Queue DLQ Buffering & Critical Slack Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

Candidates must execute this PostgreSQL schema and connect n8n to it:

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Master Merchant Directory Table
CREATE TABLE merchants (
    merchant_id VARCHAR(50) PRIMARY KEY,
    legal_business_name VARCHAR(255) NOT NULL,
    account_tier VARCHAR(50) NOT NULL, -- TIER_1_VIP, TIER_2_ENTERPRISE, TIER_3_STANDARD
    contact_phone_e164 VARCHAR(50) NOT NULL,
    contact_email VARCHAR(255) NOT NULL,
    settlement_currency VARCHAR(10) NOT NULL,
    bank_account_iban_masked VARCHAR(50) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. Settlement Transactions Master Ledger
CREATE TABLE settlement_transactions (
    transaction_id VARCHAR(100) PRIMARY KEY,
    merchant_id VARCHAR(50) REFERENCES merchants(merchant_id),
    gross_amount NUMERIC(12, 2) NOT NULL,
    currency VARCHAR(10) NOT NULL,
    target_currency VARCHAR(10) NOT NULL,
    exchange_rate_applied NUMERIC(10, 6) NOT NULL,
    total_deductions_amount NUMERIC(12, 2) NOT NULL,
    net_payable_amount NUMERIC(12, 2) NOT NULL,
    idempotency_hash VARCHAR(64) UNIQUE NOT NULL,
    disbursement_status VARCHAR(50) NOT NULL, -- SETTLED_PRIMARY, SETTLED_SECONDARY, FAILED_DLQ
    gateway_reference VARCHAR(100),
    n8n_execution_id VARCHAR(50) NOT NULL,
    settled_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Live FX Rates Cache Table
CREATE TABLE fx_rates_cache (
    currency_pair VARCHAR(20) PRIMARY KEY, -- e.g. USD_EUR, USD_GBP
    exchange_rate NUMERIC(10, 6) NOT NULL,
    page_cursor_checkpoint VARCHAR(100),
    last_harvested_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Enterprise Dead Letter Queue (DLQ) Table
CREATE TABLE dead_letter_queue (
    dlq_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    transaction_id VARCHAR(100) NOT NULL,
    merchant_id VARCHAR(50),
    error_classification VARCHAR(100) NOT NULL, -- POISON_PILL_400, GATEWAY_TIMEOUT_503, DLQ_SECONDARY_EXHAUSTED
    primary_gateway_status INT,
    secondary_gateway_status INT,
    retry_attempts_count INT NOT NULL,
    raw_payload JSONB NOT NULL,
    stack_trace TEXT NOT NULL,
    escalation_priority VARCHAR(50) DEFAULT 'P1_CRITICAL',
    remediation_status VARCHAR(50) DEFAULT 'UNRESOLVED',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 5. Execution Audit Telemetry Log
CREATE TABLE api_execution_audit (
    audit_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    n8n_execution_id VARCHAR(50) NOT NULL,
    event_phase VARCHAR(100) NOT NULL,
    status_code INT NOT NULL,
    latency_ms INT NOT NULL,
    details JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### 🔐 Phase 1: Asynchronous Ingestion & Timing-Safe HMAC-SHA256 Shield
* **Webhook Trigger Configuration:**
  * Endpoint: `POST /v1/clearinghouse/ingest`.
  * Response Mode: Set `Respond Immediately` with status `202 Accepted` returning:
    `{"status": "ACCEPTED", "transactionId": "{{ $json.transactionId }}", "receivedAt": "{{ $now.toISO() }}"}`.
* **Mandatory HTTP Headers:**
  * `x-signature-sha256`: Hex-encoded HMAC-SHA256 signature.
  * `x-request-timestamp`: RFC 3339 timestamp string or epoch in milliseconds.
* **Timing-Safe Cryptographic Code Node:**
  * Extract the raw request body string.
  * Compute HMAC-SHA256 using Node.js `crypto` with Shared Secret: `CLEARINGHOUSE_SECRET_KEY_8899`.
  * **Zero-Tolerance Timing Defense:** Compare the computed hash with incoming `x-signature-sha256` using constant-time byte comparison:
    ```javascript
    const crypto = require('crypto');
    const secret = 'CLEARINGHOUSE_SECRET_KEY_8899';
    const computedHash = crypto.createHmac('sha256', secret).update(rawBody).digest('hex');
    const computedBuf = Buffer.from(computedHash, 'utf8');
    const headerBuf = Buffer.from(headerSignature, 'utf8');

    if (computedBuf.length !== headerBuf.length || !crypto.timingSafeEqual(computedBuf, headerBuf)) {
      throw new Error('UNAUTHORIZED_HMAC_SIGNATURE_MISMATCH');
    }
    ```
  * If signatures mismatch, abort workflow immediately and return HTTP 401 Unauthorized.

---

#### ⏱️ Phase 2: Bi-Directional Replay Window & In-Memory Idempotency Mutex
* **Bi-Directional Replay Protection:**
  * Parse `x-request-timestamp`. Convert to milliseconds epoch.
  * Calculate delta: `const driftMs = Math.abs(Date.now() - timestampMs);`.
  * If `driftMs > 300000` (greater than 5 minutes past age or future clock skew), reject with `REPLAY_WINDOW_EXCEEDED` and terminate.
* **Stateful Deduplication via Global Static Storage:**
  * Compute transaction fingerprint: `const fingerprint = crypto.createHash('sha256').update(merchantId + transactionId + grossAmount).digest('hex');`.
  * Access `$getWorkflowStaticData('global')`:
    * Check if `staticData.processedHashes[fingerprint]` exists and was recorded within the last 3,600,000 ms (1 hour).
    * If duplicate detected: Set `isDuplicate = true`, log warning, and terminate flow without downstream calls.
    * If unique: Record `staticData.processedHashes[fingerprint] = Date.now()`.
    * **Memory Hygiene:** Delete entries older than 3,600,000 ms to prevent memory bloat.

---

#### 🌐 Phase 3: Upstream GraphQL Query Orchestration
* **API Architecture Alignment:**
  * Upstream merchant profile data is hosted on an enterprise GraphQL endpoint (`POST /graphql`).
* **HTTP Request Node Setup:**
  * Method: `POST`, Header: `Content-Type: application/json`.
  * Request Body:
    ```json
    {
      "query": "query GetMerchantMetadata($id: ID!) { merchant(id: $id) { legalBusinessName accountTier creditLimit settlementCurrency } }",
      "variables": {
        "id": "{{ $json.merchantId }}"
      }
    }
    ```
  * Parse response object from `data.merchant`. Extract `accountTier` and `settlementCurrency`.

---

#### 📄 Phase 4: Binary PDF Ingestion & RegEx Table Tokenizer
* **Document Processing:**
  * Ingest binary deduction attachment (`deductions.pdf`) using native `Extract from File (PDF)` node.
* **Extraction Code Node:**
  * Extract **Invoice Number**: RegEx pattern `INV-[0-9]{5,8}`.
  * Extract **Invoice Issue Date**: Pattern `DD/MM/YYYY` and normalize to **Luxon UTC ISO 8601** (`DateTime.fromFormat(date, 'dd/MM/yyyy', { zone: 'UTC' }).toISO()`).
  * Extract **Itemized Deductions Table**: Parse repeating line items (Description, Quantity, Rate, Amount).
  * **Mathematical Checksum Gate:** Sum all line-item amounts. Extract `INVOICE_TOTAL_AMOUNT` from the footer. If `Math.abs(calculatedSum - statedTotal) > 0.05`, flag record as `AUDIT_DISCREPANCY_DETECTED`.

---

#### 🌲 Phase 5: Ragged ERP Tree Flattening & Contact Hygiene Firewall
* **Algorithmic Flattening Code Node (`Run Once for All Items`):**
  * The inbound payload contains an uneven 4-level ragged JSON tree:
    `merchants[] -> departments[] -> costCenters[] -> lineItems[]`.
  * Implement defensive recursive traversal propagating top-level metadata (`transactionId`, `merchantId`, `departmentCode`, `costCenterCode`) to every output line item.
  * Return flat array wrapped strictly in compliant n8n format: `return flattened.map(item => ({ json: item }));`.
* **Contact Hygiene Firewall:**
  * Normalize `contactPhone` to international `+E.164` format (`^\+[1-9]\d{6,14}$`).
  * Validate `contactEmail` against RFC 5322 regex.
  * Check domain against disposable blacklist: `["mailinator.com", "throwawaymail.com", "tempmail.org", "10minutemail.com"]`. If disposable, quarantine record to PostgreSQL and halt settlement.

---

#### 🔄 Phase 6: Header-Based RFC 5988 Cursor Pagination Loop
* **API Pagination Engine:**
  * Target currency exchange rates API (`GET /v2/exchange-rates`).
  * Enable `Include Response Headers: True` on the HTTP Request node.
* **Header Extraction Code Node:**
  * Inspect `response.headers['link']`:
    `Link: <https://api.clearinghouse.internal/v2/exchange-rates?cursor=ZXhwX3BhZ2Uy>; rel="next"`
  * Use regular expression to extract the URL: `/<([^>]+)>;\s*rel="next"/`.
  * Extract the `cursor` query parameter.
  * Decode opaque Base64 cursor: `Buffer.from(cursor, 'base64').toString('utf8')` to log checkpoint telemetry.
  * **Loop Exit Condition:** If the `Link` header is absent or lacks `rel="next"`, or if HTTP status is 204 No Content, break the pagination loop. Include circuit breaker of 5 maximum pages.

---

#### ⏳ Phase 7: Adaptive Token-Bucket Rate Limiter & Wait Pacing
* **Header-Driven Throttling:**
  * Inspect upstream response headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`.
  * In a JavaScript **Code Node**, calculate dynamic sleep delay:
    $$\text{sleepMs} = \max\left(500, \frac{(\text{resetEpoch} \times 1000) - \text{Date.now()}}{\max(1, \text{remainingQuota})}\right)$$
  * Feed `sleepMs` into an n8n **Wait Node** between pagination calls to eliminate HTTP 429 rate limit violations.

---

#### 🔗 Phase 8: Multi-Stream Composite Key Join (`Merge` Node)
* **Data Consolidation:**
  * Configure an n8n **Merge Node** in `Merge By Key` mode.
  * Stream 1: Flattened line items & cleaned merchant profile.
  * Stream 2: Paginated live currency rates.
  * Stream 3: Extracted PDF deduction totals.
  * Composite Primary Key: `compositeKey = merchantId + '_' + targetCurrency`.
* **Settlement Math Code Node:**
  * `convertedGross = grossAmount * exchangeRate`
  * `netPayable = convertedGross - totalDeductions`
  * `reconciliationChecksum = SHA256(merchantId + netPayable.toFixed(2))`

---

#### 🔑 Phase 9: Zero-Downtime OAuth2 Token Mutex & 60s Proactive Buffer
* **Concurrency Locking in `$getWorkflowStaticData('global')`:**
  * Structure: `staticData.accessToken`, `staticData.tokenExpiresAt`, `staticData.isRefreshing`, `staticData.refreshStartedAt`.
* **Proactive Expiration Check:**
  * If `staticData.accessToken && (staticData.tokenExpiresAt - 60000 > Date.now())`:
    * Re-use token immediately (Cache Hit).
  * If expired or missing:
    * Check `staticData.isRefreshing`:
      * If `true` and `Date.now() - staticData.refreshStartedAt < 8000`:
        * Concurrency lock active! Pause in a **Wait Node (1.5 seconds)**, then loop back to read the refreshed token (Spin-Lock).
      * If `false`:
        * Set `staticData.isRefreshing = true; staticData.refreshStartedAt = Date.now();`.
        * Call OAuth2 Token endpoint `POST /v1/oauth/token` with Client Credentials.
        * Save new token, set `tokenExpiresAt = Date.now() + (expiresIn * 1000)`, and release lock (`isRefreshing = false`).

---

#### 🛡️ Phase 10: Downstream Disbursal, Error Taxonomy, Hot Failover & DLQ
* **Primary Banking Dispatch:**
  * Call Primary Banking API (`POST /v1/banking/disburse`) passing Bearer token with `Continue on Fail: True`.
* **Status Code Taxonomy & Resilience:**
  * **HTTP 200 / 201 (Success):** Record settlement in PostgreSQL `settlement_transactions` and dispatch HTML confirmation email to merchant.
  * **HTTP 400 Bad Request (Poison Pill):** Do NOT retry. Route immediately to Dead Letter Queue (DLQ) with tag `POISON_PILL_400`.
  * **HTTP 429 Rate Limited:** Extract `Retry-After` header. If missing, apply exponential backoff with full randomized jitter:
    $$\text{backoffMs} = \min\left(30000, 2000 \times 2^{\text{attempt}}\right) + (\text{Math.random()} \times 1000)$$
    Wait and retry up to 3 times.
  * **HTTP 500 / 503 (Server Down):** Trigger **Hot Failover** to Secondary Banking Gateway (`POST /v2/backup-banking/disburse`).
    * If Secondary succeeds: Mark `SETTLED_SECONDARY` and log failover event.
    * If Secondary also returns 5xx: Construct canonical Dead Letter Queue payload, append to PostgreSQL `dead_letter_queue` table, and dispatch P1 incident alert to Slack.

---

### 6. Synthetic Mock Payloads, Schemas & Free Mock Endpoints

#### 6.1 Inbound Webhook Payload (`POST /v1/clearinghouse/ingest`)
```json
{
  "transactionId": "TXN-GEC-2026-99120",
  "merchantId": "MERCH-APAC-4091",
  "contactPhone": "(555) 774-8819",
  "contactEmail": "settlements@apac-enterprises.com",
  "grossAmount": 84500.00,
  "currency": "USD",
  "targetCurrency": "EUR",
  "submittedAt": "2026-10-31T12:00:00Z",
  "departments": [
    {
      "deptCode": "DEP-GLOBAL-LOGISTICS",
      "costCenters": [
        {
          "centerCode": "CC-SINGAPORE-WH",
          "lineItems": [
            { "itemId": "ITEM-01", "description": "Port handling pallet retention", "rawAmount": 1400.00 },
            { "itemId": "ITEM-02", "description": "Customs clearance inspection", "rawAmount": 600.00 }
          ]
        }
      ]
    }
  ]
}
```

#### 6.2 Mandatory Inbound HTTP Headers
```http
Content-Type: application/json
x-request-timestamp: 1793448000000
x-signature-sha256: d91a45bf8901e4a3b2c156904128f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4
```
*(Note: Candidates must generate the dynamic signature matching their raw body string using Shared Secret: `CLEARINGHOUSE_SECRET_KEY_8899`).*

#### 6.3 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "merchant": {
      "legalBusinessName": "APAC Enterprises International Pte Ltd",
      "accountTier": "TIER_1_VIP",
      "creditLimit": 500000.00,
      "settlementCurrency": "EUR"
    }
  }
}
```

#### 6.4 Synthetic PDF Deduction Text (For `Extract from File (PDF)`)
```text
======================================================================
               CLEARINGHOUSE LOGISTICS DEDUCTION INVOICE
======================================================================
Invoice Number : INV-884190
Merchant ID    : MERCH-APAC-4091
Issue Date     : 31/10/2026
Currency       : EUR

ITEMIZED CHARGES:
Item 1: Bonded Warehouse Storage Pallet    Qty: 1   Rate: 1400.00   Total: 1400.00
Item 2: Singapore Harbor Port Surcharge    Qty: 1   Rate:  600.00   Total:  600.00
----------------------------------------------------------------------
SUBTOTAL AMOUNT     : 2000.00
ADMIN TAX (5%)      :  100.00
INVOICE_TOTAL_AMOUNT: 2100.00
======================================================================
```

#### 6.5 Mock FX Pagination API Headers (RFC 5988)
* **Page 1 Headers:**
  ```http
  HTTP/1.1 200 OK
  Content-Type: application/json
  Link: <https://api.clearinghouse.internal/v2/exchange-rates?cursor=ZXhwX3BhZ2UyX2NoZWNrcG9pbnQ=>; rel="next"
  X-RateLimit-Limit: 60
  X-RateLimit-Remaining: 8
  X-RateLimit-Reset: 1793448060
  ```
  *Page 1 Body:* `{"rates": [{"currencyPair": "USD_EUR", "rate": 0.925}, {"currencyPair": "USD_GBP", "rate": 0.790}]}`
* **Page 2 Headers (Terminal Page):**
  ```http
  HTTP/1.1 200 OK
  Content-Type: application/json
  X-RateLimit-Limit: 60
  X-RateLimit-Remaining: 55
  X-RateLimit-Reset: 1793448120
  ```
  *(No Link header returned; signals end of pagination).*
  *Page 2 Body:* `{"rates": [{"currencyPair": "USD_JPY", "rate": 154.20}, {"currencyPair": "USD_CAD", "rate": 1.365}]}`

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

Candidates must execute, record, and verify live execution logs across all 7 scenarios:

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path VIP Settlement** | Valid HMAC signature, fresh timestamp, valid PDF, clean contact, TIER_1_VIP. | Immediate HTTP 202 returned; GraphQL metadata fetched; PDF parsed & checksum verified; ragged tree flattened; FX catalog harvested (2 pages); disburse succeeds; PostgreSQL ledger updated; HTML email sent. | Live Execution ID, PostgreSQL `settlement_transactions` row, and Postman 202 response. |
| **TC-02** | **Timing-Safe Cryptographic Forgery** | Inbound payload sent with corrupted or tampered `x-signature-sha256` header. | `crypto.timingSafeEqual` detects signature mismatch; execution aborts with HTTP 401 Unauthorized; zero downstream network calls. | Live Execution ID showing early termination at Phase 1. |
| **TC-03** | **Bi-Directional Replay Attack** | Valid signature, but `x-request-timestamp` is 12 minutes in the past (`now - 720,000ms`). | Drift > 300,000ms detected; execution halts immediately with HTTP 403 `REPLAY_WINDOW_EXCEEDED`. | Execution log showing time delta calculation and rejection. |
| **TC-04** | **In-Memory Duplicate Deduplication** | Identical payload sent twice within 30 seconds. | First request processes normally; second request is caught by `$getWorkflowStaticData` fingerprint cache; logs `DUPLICATE_REPLAY_IGNORED` and terminates. | Execution proof of second run terminating at Phase 2. |
| **TC-05** | **Disposable Email Fraud Quarantine** | Inbound payload with phone `(555) 774-8819` and email `fraud@throwawaymail.com`. | Phase 5 firewall catches blacklisted disposable domain; routes transaction to Quarantine; halts downstream disbursement. | PostgreSQL `dead_letter_queue` row showing reason `BURNER_EMAIL`. |
| **TC-06** | **Downstream 503 Hot Failover** | Primary Banking Gateway returns HTTP 503 Service Unavailable. | Continue on Fail catches 503; switches seamlessly to Secondary Banking Gateway; records `SETTLED_SECONDARY` in PostgreSQL ledger. | Execution canvas showing secondary branch activation. |
| **TC-07** | **Terminal Failure & DLQ Buffering** | Both Primary and Secondary Banking Gateways return HTTP 500 / 503 after 3 retries. | Workflow classifies unrecoverable failure; builds complete Dead Letter Queue payload; appends to PostgreSQL `dead_letter_queue` table; dispatches P1 Slack incident escalation. | PostgreSQL `dead_letter_queue` record with full error stack trace and raw payload dump. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1:** Webhook node is set to `Respond Immediately` (HTTP 202) and code node verifies HMAC-SHA256 signature using `crypto.timingSafeEqual`.
- [ ] **Phase 2:** Bi-directional replay window checks `|now - timestamp| <= 300,000ms`, and `$getWorkflowStaticData('global')` prevents duplicate transaction hashes.
- [ ] **Phase 3:** HTTP Request node executes GraphQL POST query with variable binding and extracts merchant tier.
- [ ] **Phase 4:** Native `Extract from File (PDF)` extracts text; regex captures line items and verifies calculated sum equals stated invoice total.
- [ ] **Phase 5:** Code node recursively flattens the 4-level ragged array (`departments[].costCenters[].lineItems[]`), phone is normalized to `+E.164`, and disposable emails are quarantined.
- [ ] **Phase 6:** Pagination loop parses RFC 5988 `Link` headers, decodes Base64 cursor tokens, and terminates deterministically.
- [ ] **Phase 7:** Adaptive token-bucket limiter calculates sleep delay from `X-RateLimit-Reset` and paces requests via an n8n Wait node.
- [ ] **Phase 8:** Multi-stream Merge node joins GraphQL data, exchange rates, and PDF deductions on composite key `merchantId + '_' + targetCurrency`.
- [ ] **Phase 9:** In-memory token mutex lock prevents thundering-herd token stampedes, and a 60-second proactive safety buffer refreshes expired OAuth2 tokens.
- [ ] **Phase 10:** Downstream disbursal classifies HTTP errors, executes jittered exponential backoff on 429, hot failovers to Secondary Gateway on 503, and buffers unrecoverable errors into PostgreSQL Dead Letter Queue.
- [ ] **Zero-Tolerance Quality Gates:** Verified zero plaintext secrets; zero silent failures; genuine live n8n Execution IDs; bounded loops; active timing-safe cryptography.

