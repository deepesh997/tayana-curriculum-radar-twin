# Requirement Document: n8n Full-Stack Automation Engineering
## Comprehensive Capstone Project: Autonomous Settlement, Fraud Firewall & Resilient Clearinghouse Gateway (ASFC-Gateway)
### Cumulative Hands-On Assessment: Levels 1 & 2 Combined

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | **Comprehensive Capstone Specification**

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Autonomous Settlement, Fraud Firewall & Resilient Clearinghouse Gateway (ASFC-Gateway) |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CAPSTONE-LVL1-LVL2-PRJ** |
| **Architecture Level** | Enterprise Distributed Architecture (High Complexity / Full-Stack Synthesis) |
| **Assessment Status** | Approved for Candidate Practical Evaluation |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4.0 Hours** (Time-Boxed Hands-On Build, Test & Evidence Generation) |
| **Mandatory Oral Defense** | **15 Minutes** (Live Code Walkthrough & Architectural Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Prerequisites** | Successful completion of n8n Hands-On Level 1 and n8n Hands-On Level 2 Curricula |

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Global fintech clearinghouses and merchant marketplaces process tens of millions of dollars daily across cross-border settlement rails. High-volume operations teams encounter critical engineering vulnerabilities when automating settlement pipelines:
1. **Replay Attacks & Double Settlements (Security & Idempotency):** Upstream checkout systems experience network timeouts and retry identical webhook payloads. Without cryptographic payload authentication and microsecond-level state deduplication, identical settlements are processed multiple times, causing financial leakage.
2. **Unstructured Deduction Bottlenecks (Unstructured Data Processing):** Warehouse storage charges, customs duties, and return penalties arrive as binary PDF invoices. Manual keying of multi-line items causes multi-day settlement backlogs.
3. **Dirty Contact Profiles & Fraud Exposure (Data Hygiene & Security):** Merchant registration profiles contain unformatted phone numbers, invalid emails, and burner domains. Transactions sent to unverified entities expose clearinghouses to regulatory non-compliance.
4. **Hierarchical Ragged Payloads (Algorithmic Data Reshaping):** Upstream ERP systems emit deeply nested, ragged parent-child structures (e.g. *Merchant → Operating Entities → Cost Centers → Itemized Line Items*). Standard flat automation nodes fail, dropping nested items or creating memory leaks.
5. **API Quota Crashes & Cascading Outages (Resilience & Lifecycle Management):** Downstream foreign exchange rate APIs enforce strict rate limits (HTTP 429), OAuth2 tokens expire unexpectedly during long batches, and core banking gateways experience temporary brownouts (HTTP 503), crashing unresilient pipelines.

#### 2.2 The Automation Solution
Candidates must build an end-to-end, production-hardened **Autonomous Settlement, Fraud Firewall & Resilient Clearinghouse Gateway (ASFC-Gateway)** on the n8n canvas. The system synthesizes foundational capabilities from **Level 1** (Webhooks, HTTP nodes, Edit Fields, IF/Switch routing, Batching, Storage, and Alerts) with advanced engineering from **Level 2** (Asynchronous HTTP 202 patterns, binary PDF parsing, Luxon UTC dates, +E.164 regex hygiene, cursor pagination loops, composite key merging, OAuth2 token lifecycles, and Dead Letter Queues).

In addition, candidates are tested against realistic enterprise constraints that require advanced problem-solving, deep JavaScript execution context mastery, and resilient systems design.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Inbound Webhook POST /v1/clearinghouse/ingest] -->|Raw Payload & Headers| B[Phase 1: Cryptographic HMAC-SHA256 & Replay Window Filter]
    B -->|Invalid Signature or Expired Window| X1[HTTP 401 / 403 Response & Terminate Flow]
    B -->|Valid Signature & Fresh Timestamp| C[Phase 1: Immediate HTTP 202 Accepted Response]
    
    C --> D[Phase 2: In-Memory Static State Mutex & Deduplication via Global Storage]
    D -->|Duplicate Hash Detected| X2[Log Duplicate Replay Audit & Terminate]
    D -->|Unique Transaction Hash| E[Phase 3: Binary PDF Extraction & Regex Math Audit Engine]
    
    E --> F[Phase 4: Recursive Ragged Array Flattening Code Node]
    F --> G[Phase 5: Contact Hygiene Firewall: +E.164, RFC 5322 & Burner Domain Filter]
    
    G -->|Tainted / Fraud Contact| X3[Quarantine Holding Store & High-Risk Alert]
    G -->|Sanitized Profile| H{Phase 6: Multi-Branch Priority Switch & Luxon SLA Router}
    
    H -->|Tier 1 VIP Instant| I1[Set SLA Window: 2 Hours]
    H -->|Tier 2 Enterprise Express| I2[Set SLA Window: 6 Hours]
    H -->|Tier 3 Standard Batch| I3[Set SLA Window: 24 Hours]
    H -->|Fallback Unclassified| I4[Set SLA Window: 48 Hours & Flag Review]
    
    I1 --> J[Phase 7: Paginated FX Rate Harvester Loop with RFC 5988 Link Header & Wait Pacing]
    I2 --> J
    I3 --> J
    I4 --> J
    
    J --> K[Phase 8: Multi-Stream Composite Key Merge Node Triangulation]
    K --> L[Phase 9: Enterprise OAuth2 Client Credentials Lifecycle with 60s Proactive Expiration Buffer]
    
    L --> M[Phase 10: Downstream Core Banking Dispatch with Exponential Backoff & Jitter]
    M -->|200 Success| N[Ledger Persistence: Google Sheets / DB & Executive Email Alert]
    M -->|429 Rate Limited| M1[Parse Retry-After & Token-Bucket Pause]
    M1 --> M
    M -->|503 Primary Server Down| P[Hot Failover: Secondary Banking Gateway Node]
    P -->|Secondary 200 Success| N
    P -->|Secondary Failure / Circuit Breaker OPEN| Q[Phase 10: Dead Letter Queue DLQ Buffered Dispatch & Critical Incident Escalation]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

The assessment is structured into **10 interlinked functional phases**. Candidates must satisfy all functional requirements and technical constraints within each phase.

---

#### 🔐 Phase 1: Asynchronous Ingestion, RFC Timestamp Drift & Cryptographic HMAC-SHA256 Verification
* **Trigger Configuration:**
  * Configure an n8n Webhook node listening on `POST /v1/clearinghouse/ingest`.
  * Response Mode: Configure to return an immediate **HTTP 202 Accepted** acknowledgment with a JSON payload: `{"status": "ACCEPTED", "trackingId": "{{ $json.transactionId }}", "receivedAt": "{{ $now.toISO() }}"}`.
* **Security & Authentication Requirements:**
  * Upstream clients provide two mandatory HTTP headers:
    1. `x-signature-sha256`: A hex-encoded HMAC-SHA256 digest computed over the raw incoming request payload using a shared pre-shared secret key (Secret Key: `CLEANING_HOUSE_SECRET_KEY_99`).
    2. `x-request-timestamp`: An ISO 8601 UTC timestamp (or Unix epoch in milliseconds) representing the client's transmission time.
  * Candidates must implement an authentication and validation filter in a JavaScript **Code Node** (operating prior to business processing):
    * **Cryptographic Verification:** Compute the HMAC-SHA256 hash of the raw inbound payload string using the Node.js `crypto` module (`crypto.createHmac('sha256', secret).update(rawBody).digest('hex')`). Compare the computed hash with the incoming `x-signature-sha256` header.
    * **Replay Window Protection:** Parse `x-request-timestamp` and compare it against current server time (`Date.now()`). If `Math.abs(Date.now() - timestampMs) > 300,000` (i.e. more than 5 minutes clock drift / packet age), reject the transaction immediately as a Replay Attack / Expired Request.
    * In case of invalid signature or expired timestamp, the workflow must halt execution and log a security violation event.

---

#### 🧠 Phase 2: In-Memory Static State Mutex & Deduplication via Global Storage
* **Business Requirement:**
  * In high-throughput settlement systems, upstream retries can arrive milliseconds apart. Standard database queries suffer from race conditions (Time-of-Check to Time-of-Use).
* **Technical Implementation:**
  * Candidates must construct a unique settlement fingerprint: `SHA256(merchantId + invoiceNumber + grossAmount)`.
  * Candidate must utilize n8n's workflow static memory (`const staticData = $getWorkflowStaticData('global');`) to maintain an active in-memory cache of processed transaction fingerprints:
    * Check if the fingerprint exists in `staticData.processedHashes`.
    * If the fingerprint exists and has an entry timestamp less than 3,600 seconds old, reject the transaction as a duplicate replay, set a flow flag `isDuplicate = true`, and route to an audit logger without downstream execution.
    * If the fingerprint is unique, register `staticData.processedHashes[fingerprint] = Date.now()`.
    * **Memory Leak Safeguard:** Implement memory hygiene by pruning any hash entries from `staticData.processedHashes` that are older than 1 hour (3,600,000 ms).

---

#### 📄 Phase 3: Binary PDF Ingestion, Multi-Line Regex Tokenization & Checksum Audit
* **Business Requirement:**
  * Each settlement includes a binary PDF attachment representing the vendor's third-party deductions and warehouse adjustment invoice.
* **Technical Implementation:**
  * Ingest the binary PDF invoice using n8n's native `Extract from File` node (Operation: `Extract text from PDF`).
  * Process the extracted text using an advanced JavaScript **Code Node** implementing regex tokenizers:
    * Extract **Invoice Number**: Target regex pattern matching `INV-[0-9]{5,8}`.
    * Extract **Issue Date**: Extract format `DD/MM/YYYY` or `YYYY-MM-DD` and normalize strictly into a **Luxon UTC ISO 8601** string (`YYYY-MM-DDTHH:mm:ss.000Z`).
    * Extract **Line Items Table**: Parse multiple deduction rows containing `Description`, `Quantity`, `UnitPrice`, and `TotalAmount`.
    * **Financial Checksum Verification:** Compute the mathematical sum of all extracted line-item total amounts. Extract the stated `INVOICE_TOTAL_AMOUNT` from the document footer.
    * Enforce validation: If `Math.abs(calculatedTotal - statedTotal) > 0.02`, flag the record with `auditStatus: "DISCREPANCY_DETECTED"` and append the calculated variance to the metadata.

---

#### 🌲 Phase 4: Recursive Ragged Array Flattening & Schema Reshaping
* **Business Requirement:**
  * The inbound settlement payload carries an enterprise hierarchical tree structure containing uneven, ragged sub-departments and itemized cost centers:
    ```
    merchants[]
      └── departments[]
            └── costCenters[]
                  └── lineItems[]
    ```
* **Technical Implementation:**
  * Implement an algorithmic transformation in a JavaScript **Code Node** (`Run Once for All Items`):
    * Traverse the multi-level ragged array recursively or via nested iterators.
    * Flatten the structure into a clean, 1-dimensional tabular array of atomic ledger items where each output item contains:
      * `transactionId`: Inherited from top-level request
      * `merchantId`: Inherited from merchant object
      * `departmentCode`: Inherited from department level
      * `costCenterCode`: Inherited from cost center level
      * `itemId`: Item identifier
      * `description`: Item description
      * `rawAmount`: Monetary value
      * `taxApportionment`: Calculated proportional tax (`rawAmount * 0.18`)
      * `netLineAmount`: Calculated (`rawAmount + taxApportionment`)
    * **n8n Item Integrity:** The Code node must return an array of compliant n8n objects formatted strictly as `return flattenedItems.map(item => ({ json: item }));`.

---

#### 🛡️ Phase 5: Contact Hygiene Firewall & Fraud Risk Scoring Engine
* **Business Requirement:**
  * Before routing transactions to downstream banking networks, merchant contact profiles must be validated to eliminate dirty CRM entries, bad phone numbers, and fraudulent burner domains.
* **Technical Implementation:**
  * Implement rigorous validation in a Code node or Edit Fields node:
    1. **Telephone Sanitization to `+E.164`:**
       * Strip all whitespace, parentheses, dashes, and periods.
       * Validate against international telephone syntax: must start with `+` followed by country code (1 to 3 digits) and 7 to 14 subscriber digits (Regex: `^\+[1-9]\d{6,14}$`).
       * Transform standard 10-digit North American numbers (e.g., `(555) 234-5678`) into canonical `+15552345678`.
    2. **RFC 5322 Compliant Email Validation:**
       * Enforce strict regex validation rejecting malformed structures, missing `@`, or unquoted special characters.
    3. **Burner & Disposable Domain Blacklist Filter:**
       * Extract the domain component of the email address (case-insensitive).
       * Check against a blacklist array of known disposable email domains: `["mailinator.com", "tempmail.org", "10minutemail.com", "throwawaymail.com", "sharklasers.com", "guerrillamail.com"]`.
    4. **Fraud Routing Gate:**
       * If phone is invalid OR email is invalid OR domain is in the blacklist, route the transaction to a **Quarantine Holding Store** (Google Sheets / Supabase) and trigger a high-risk security alert. Halt downstream processing for this merchant.

---

#### 🚦 Phase 6: Multi-Branch Priority Switch & Dynamic SLA Operating-Schedule Router
* **Business Requirement:**
  * Settlements must be prioritized dynamically based on customer tier and monetary thresholds.
* **Technical Implementation:**
  * Configure an n8n **Switch Node** with 4 distinct routing outputs:
    * **Output 0 (VIP Instant):** `accountTier == "TIER_1_VIP"` OR `netTotalAmount >= 100000.00`
    * **Output 1 (Enterprise Express):** `accountTier == "TIER_2_ENTERPRISE"` AND `netTotalAmount < 100000.00`
    * **Output 2 (Standard Batch):** `accountTier == "TIER_3_STANDARD"`
    * **Output 3 (Fallback Triage):** All unclassified or missing tiers.
  * **Dynamic Luxon SLA Mathematics:**
    * In a Code or Set node following each branch, calculate the targeted `slaDeadlineUtc` timestamp using **Luxon** (`DateTime.now().setZone('UTC')`):
      * VIP Instant: `+2 Hours` from execution timestamp.
      * Enterprise Express: `+6 Hours` from execution timestamp.
      * Standard Batch: `+24 Hours` from execution timestamp.
      * Fallback Triage: `+48 Hours` from execution timestamp, with a flag `manualReviewRequired = true`.
    * **Operating Schedule Window Calculation:** If the calculated `slaDeadlineUtc` falls on a weekend (Saturday or Sunday), calculate the rollover to the subsequent Monday at `09:00:00.000Z` UTC.

---

#### 🔄 Phase 7: Paginated Partner Catalog Harvester with RFC 5988 Link Header & Wait Pacing
* **Business Requirement:**
  * The settlement gateway must fetch the latest live currency exchange rates from an upstream clearinghouse catalog API. The API uses enterprise cursor-based pagination delivered via HTTP headers.
* **Technical Implementation:**
  * Build a resilient pagination loop:
    1. **HTTP Request Node:** Target exchange rate endpoint (or mock server), configured to output full response data including headers.
    2. **Header-Based Cursor Parsing:**
       * In the response, inspect the HTTP `Link` header (RFC 5988 standard), which contains next-page information in the format:
         `Link: <https://api.mockclearinghouse.internal/v2/rates?cursor=ZXhwXzIwMjYxMDI4X3BhZ2Uy>; rel="next"`
       * Use a Code node with regular expressions to extract the cursor URL and isolate the `cursor` query parameter.
       * Decode the opaque base64 cursor token (`Buffer.from(cursor, 'base64').toString('utf8')`) to extract and log the internal page checkpoint.
    3. **Token-Bucket Rate Limiting:**
       * Insert an n8n **Wait Node** set to **1.5 seconds** between consecutive page requests to guarantee compliance with the upstream rate limit quota (max 40 requests/minute).
    4. **Loop Termination Criteria:**
       * If the HTTP response lacks a `Link` header with `rel="next"`, OR if the API returns HTTP 204 No Content, break the loop and pass the accumulated array of rates to downstream nodes.
       * Include a safety circuit breaker: maximum 5 iterations to eliminate any risk of an infinite loop.

---

#### 🔗 Phase 8: Multi-Stream Composite Key Consolidation & Data Synchronization
* **Business Requirement:**
  * The workflow must join three asynchronous data streams into a unified canonical settlement record:
    1. Cleaned Merchant Profile & Flattened Line Items (from Phase 4 & 5).
    2. Harvested Exchange Rates (from Phase 7).
    3. Stored Historical Balance Ledger (from Google Sheets or Mock Datastore).
* **Technical Implementation:**
  * Configure an n8n **Merge Node**:
    * Mode: `Merge By Key` (or custom Code node join if multi-stream composite matching is required).
    * Primary Match Key: `merchantId`.
    * Secondary Correlation Key: `currencyPair` (e.g., `USD_EUR`).
  * **Calculated Financial Settlement Output:**
    * In a subsequent Code node, calculate:
      * `convertedGrossAmount = grossAmount * exchangeRate`
      * `totalDeductions = sum(itemizedDeductions)`
      * `finalPayableAmount = convertedGrossAmount - totalDeductions`
      * `reconciliationChecksum = SHA256(merchantId + finalPayableAmount.toFixed(2))`

---

#### 🔑 Phase 9: Enterprise OAuth2 Client Credentials Lifecycle with 60s Proactive Expiration Buffer
* **Business Requirement:**
  * External banking APIs require a valid Bearer Token obtained via the OAuth2 `client_credentials` grant. Tokens have an expiration time (`expires_in = 300` seconds).
* **Technical Implementation:**
  * Manage the token lifecycle programmatically:
    * Store the token and expiration state in global static workflow memory (`$getWorkflowStaticData('global')`).
    * **Proactive Expiry Inspection:**
      * Calculate `const now = Date.now();`
      * Check if `staticData.oauthToken` exists AND `staticData.tokenExpiresAt - 60000 > now` (enforcing a strict **60-second proactive safety buffer**).
      * **Cache Hit:** If valid, reuse `staticData.oauthToken` directly without an external HTTP call.
      * **Cache Miss / Expired:** If missing or within 60s of expiration, execute an HTTP Request node `POST /v1/oauth/token` with `grant_type: client_credentials`, update `staticData.oauthToken = response.access_token`, and compute `staticData.tokenExpiresAt = Date.now() + (response.expires_in * 1000)`.

---

#### 🛡️ Phase 10: Downstream Bank Dispatch with Exponential Backoff, Hot Failover & Dead Letter Queue (DLQ)
* **Business Requirement:**
  * The final payment dispatch must guarantee zero lost transactions during downstream network failures, rate limiting, or cloud provider outages.
* **Technical Implementation:**
  1. **Primary Banking Gateway HTTP Dispatch:**
     * Dispatch payload with Bearer token: `POST /v1/banking/disburse`.
     * Enable `Continue on Fail: True` on the HTTP Request node.
  2. **Error Taxonomy Classification & Dynamic Retries:**
     * Inspect `$json.error` or HTTP status code in a Switch/Code node:
       * **HTTP 200 / 201 (Success):** Route to Phase 10.3 (Success Ledger & Notifications).
       * **HTTP 429 (Rate Limited):** Extract `Retry-After` header (or apply exponential backoff with full jitter: `delay = Math.min(30000, 2000 * Math.pow(2, attempt)) + Math.random() * 1000`), execute an n8n Wait node, and retry up to 3 times.
       * **HTTP 500 / 503 (Server Down):** Trigger **Hot Failover** to Secondary Banking Gateway (`POST /v2/backup-banking/disburse`).
  3. **Secondary Failover & Dead Letter Queue (DLQ):**
     * If the Secondary Gateway also returns an error (or primary fails with unrecoverable 400 Bad Request):
       * Construct a canonical **Dead Letter Queue (DLQ)** schema object:
         ```json
         {
           "dlqId": "DLQ-ERR-9921",
           "transactionId": "TXN-884920",
           "merchantId": "MERCH-4091",
           "failedAt": "2026-10-28T11:45:00.000Z",
           "primaryGatewayStatus": 503,
           "secondaryGatewayStatus": 500,
           "retryAttemptsExhausted": 3,
           "errorMessage": "Secondary banking gateway connection refused (ETIMEDOUT)",
           "rawPayload": { ... },
           "escalationPriority": "P1_CRITICAL"
         }
         ```
       * Persist the DLQ record into the **Incident Dead Letter Queue** (Google Sheets DLQ tab or Database table).
       * Dispatch an urgent P1 incident alert via Email / Slack to the on-call engineer.
  4. **Happy Path Ledger Persistence & Communication:**
     * When disbursement succeeds:
       * Append transaction record to **Settlement Master Ledger** (Google Sheets / Supabase) with timestamp, execution ID, transaction hash, and final payout total.
       * Dispatch a formatted **HTML Settlement Summary Report** to the merchant's sanitized email with line-item deductions, net payout, and exchange rate applied.

---

### 5. Synthetic Mock Payloads, Schemas & Free Assets

All testing must be completed without paid subscriptions. Candidates can utilize n8n's built-in **Respond to Webhook** / Webhook nodes, local mock servers, or public mock endpoints ([DummyJSON](https://dummyjson.com/c/custom-response) / Postman Mock Server).

#### 5.1 Inbound Webhook Test Payload (`POST /v1/clearinghouse/ingest`)
```json
{
  "transactionId": "TXN-2026-X8829",
  "merchantId": "MERCH-EAST-8841",
  "merchantName": "Acrobat Logistics & Electronics",
  "accountTier": "TIER_1_VIP",
  "contactPhone": "(555) 438-9921",
  "contactEmail": "settlements@acrobatlogistics.com",
  "grossAmount": 128500.00,
  "currency": "USD",
  "targetCurrency": "EUR",
  "submittedAt": "2026-10-28T11:00:00Z",
  "departments": [
    {
      "deptCode": "DEP-LOGISTICS",
      "costCenters": [
        {
          "centerCode": "CC-WAREHOUSE-01",
          "lineItems": [
            { "itemId": "ITEM-01", "description": "Long-term cold storage pallet", "rawAmount": 1500.00 },
            { "itemId": "ITEM-02", "description": "Forklift maintenance surcharge", "rawAmount": 350.00 }
          ]
        },
        {
          "centerCode": "CC-DOCK-NORTH",
          "lineItems": [
            { "itemId": "ITEM-03", "description": "Overnight container demurrage fee", "rawAmount": 2100.00 }
          ]
        }
      ]
    },
    {
      "deptCode": "DEP-CUSTOMS",
      "costCenters": [
        {
          "centerCode": "CC-IMPORT-DUTY",
          "lineItems": [
            { "itemId": "ITEM-04", "description": "Harbor clearance tax", "rawAmount": 1250.00 }
          ]
        }
      ]
    }
  ]
}
```

#### 5.2 Mandatory Inbound HTTP Headers
```http
Content-Type: application/json
x-request-timestamp: 1793185200000
x-signature-sha256: 4f9e1208a0d4c7b88934177b96057a6e11894a45f9e9d68297bdf51cf571d4bf
```
*(Note: Candidate must calculate the dynamic signature matching their test payload string using Secret Key: `CLEANING_HOUSE_SECRET_KEY_99`).*

#### 5.3 Synthetic PDF Invoice Text (For Mocking `Extract from File (PDF)`)
```text
======================================================================
                     GLOBAL CLEARINGHOUSE LOGISTICS INVOICE
======================================================================
Invoice Number : INV-882910
Merchant ID    : MERCH-EAST-8841
Issue Date     : 28/10/2026
Currency       : USD

ITEMIZED DEDUCTIONS:
Item 1: Cold Storage Pallet Retention         Qty: 1    Rate: 1500.00   Total: 1500.00
Item 2: Heavy Equipment Forklift Service       Qty: 1    Rate:  350.00   Total:  350.00
Item 3: Harbor Dock North Demurrage Surcharge Qty: 1    Rate: 2100.00   Total: 2100.00
Item 4: Regulatory Import Customs Clearance   Qty: 1    Rate: 1250.00   Total: 1250.00

----------------------------------------------------------------------
SUBTOTAL AMOUNT          : 5200.00
ADMIN PROCESSING TAX (5%):  260.00
INVOICE_TOTAL_AMOUNT     : 5460.00
======================================================================
```

#### 5.4 Mock FX Catalog API Pagination Headers (Phase 7)
* **Page 1 Headers:**
  ```http
  HTTP/1.1 200 OK
  Content-Type: application/json
  Link: <https://api.clearinghouse.internal/v2/rates?cursor=ZXhwX3BhZ2Uy>; rel="next"
  ```
  *Page 1 Body:* `{"rates": [{"currencyPair": "USD_EUR", "rate": 0.925}, {"currencyPair": "USD_GBP", "rate": 0.790}]}`
* **Page 2 Headers (Terminal Page):**
  ```http
  HTTP/1.1 200 OK
  Content-Type: application/json
  ```
  *(No Link header present, indicating end of catalog).*
  *Page 2 Body:* `{"rates": [{"currencyPair": "USD_JPY", "rate": 154.20}, {"currencyPair": "USD_CAD", "rate": 1.365}]}`

---

### 6. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

Candidates must execute, record, and document live execution proofs for all 7 scenarios:

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path VIP Settlement** | Valid HMAC signature, fresh timestamp, valid PDF, clean contact, TIER_1_VIP tier. | HTTP 202 returned immediately; PDF math verified; 4 ragged items flattened; VIP 2h SLA calculated; FX catalog harvested (2 pages); payout dispatched; Sheet ledger updated; merchant email sent. | Live Execution ID, Sheet row timestamp, and merchant notification screenshot. |
| **TC-02** | **Cryptographic Forgery Rejection** | Inbound payload sent with corrupted `x-signature-sha256` header. | Code node detects signature mismatch; logs `UNAUTHORIZED_HMAC_SIGNATURE`; execution terminates without downstream processing. | Live Execution ID showing early termination at Phase 1. |
| **TC-03** | **Replay Attack / Stale Timestamp** | Valid signature, but `x-request-timestamp` set to 15 minutes in the past (`now - 900,000ms`). | Code node detects `REPLAY_ATTACK_WINDOW_EXCEEDED` (> 300s); drops execution immediately. | Execution log showing time delta calculation and rejection. |
| **TC-04** | **In-Memory Duplicate Deduplication** | Identical payload sent twice within 30 seconds. | First request processes normally; second request is caught by `$getWorkflowStaticData` fingerprint cache; logs `DUPLICATE_REPLAY_IGNORED` and terminates. | Execution proof of second run terminating at Phase 2. |
| **TC-05** | **Dirty Contact Fraud Quarantine** | Inbound payload with phone `12345` and email `fraud@throwawaymail.com`. | Phase 5 firewall catches invalid phone format and blacklisted disposable domain; routes transaction to Quarantine Sheet; sends high-risk security alert. | Quarantine Sheet row screenshot and alert log. |
| **TC-06** | **Downstream 503 Hot Failover** | Primary Banking Gateway mock returns HTTP 503 Service Unavailable. | Continue on Fail catches 503; switches seamlessly to Secondary Banking Gateway; records failover event in audit log; completes settlement. | Execution canvas showing secondary branch activation. |
| **TC-07** | **Terminal Failure & DLQ Buffering** | Both Primary and Secondary Banking Gateways return HTTP 500 / 503 after 3 retries. | Workflow classifies unrecoverable failure; builds complete Dead Letter Queue payload; appends to DLQ Sheet; dispatches P1 incident escalation. | DLQ Sheet record with error stack trace and raw payload dump. |

---

### 7. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1:** Webhook node is set to `Respond Immediately` (HTTP 202) and code node verifies HMAC-SHA256 signature and timestamp drift <= 300s.
- [ ] **Phase 2:** Global static data (`$getWorkflowStaticData('global')`) is configured to store SHA-256 fingerprint with timestamp and prunes entries older than 3600s.
- [ ] **Phase 3:** Native `Extract from File (PDF)` extracts text; regex captures line items and compares computed sum against stated invoice total.
- [ ] **Phase 4:** Code node recursively flattens the 3-level ragged array (`departments[].costCenters[].lineItems[]`) into individual n8n JSON items while maintaining parent context.
- [ ] **Phase 5:** Phone number is normalized to `+E.164`, email is validated against RFC 5322 regex, and disposable domains are routed to Quarantine.
- [ ] **Phase 6:** Switch node branches by tier with dedicated fallback, and Luxon calculates SLA deadlines with weekend rollover.
- [ ] **Phase 7:** Pagination loop parses RFC 5988 `Link` headers, decodes base64 cursor tokens, paces requests with a 1.5s Wait node, and terminates safely.
- [ ] **Phase 8:** Multi-stream Merge node merges CRM profile, exchange rates, and line items on composite keys.
- [ ] **Phase 9:** OAuth2 token cache inspects expiration with a 60-second proactive safety buffer before invoking re-authentication.
- [ ] **Phase 10:** Primary banking dispatch handles HTTP 429 backoff, 503 secondary gateway failover, and routes persistent failures to Dead Letter Queue (DLQ).
- [ ] **Zero-Tolerance Gates:** Zero plaintext credentials; zero silent failures; verified live Execution IDs; deterministic loops; active HMAC cryptography.

