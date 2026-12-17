# Requirement Document: n8n Hands-On Level 2 (Intermediate) Assessment
## Midterm Practical Assessment: Unified Financial Settlement & Multi-Source Reconciliation Gateway (Topics 1 to 8)

### 🗺️ Document Navigation
[Master Course Hub](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/README.md) | **Midterm Assessment Requirement Document** | [Full Assessment Suite](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Assessment/04_N8N_Level_2_Intermediate_8_Projects_Assessment_Requirements.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Unified Financial Settlement & Multi-Source Reconciliation Gateway |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Assessment Code** | **N8N-L2-MIDTERM-01** (Cumulative Topics 1 to 8) |
| **Target Audience** | Enterprise Automation Engineers, Integration Developers, Systems Architects |
| **Version** | 2.0 (Official Assessment Specification) |
| **Status** | Approved for Learner Evaluation |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **3.5 Hours** (Time-boxed practical assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |

---

### 2. Executive Overview & Problem Statement

#### 2.1 The Business Problem
Global e-commerce platforms and fintech operators process thousands of daily merchant settlement payouts. However, the existing infrastructure suffers from three critical vulnerabilities:
1. **Financial Double-Payouts & Ingestion Bottlenecks:** Synchronous HTTP endpoints choke during flash sales, and lack of cryptographic idempotency tokens leads to duplicate settlement payouts when upstream systems retry timed-out requests.
2. **Unstructured Data Silos:** Itemized merchant fee deductions and warehouse expense invoices are delivered as binary PDF attachments, requiring tedious manual data entry to extract line-item totals and dates.
3. **Fragile Downstream Integrations:** Direct calls to external core banking and foreign exchange (FX) APIs crash when encountering rate limits (HTTP 429), expired OAuth2 tokens, or downstream server outages (HTTP 503).

#### 2.2 The Automation Solution
Candidates must architect, build, configure, test, and document an enterprise-grade **Unified Financial Settlement & Reconciliation Gateway** in n8n synthesizing the foundational capabilities acquired across **Topics 1 through 8**:
* **Asynchronous Webhook Ingestion (Topic 1):** Immediate HTTP 202 Accepted response with SHA-256 idempotency key verification to guarantee zero duplicate payouts.
* **Intelligent Document Processing (Topic 2):** Native binary PDF text parsing and JavaScript regular expressions to extract line-item expense charges and convert dates to Luxon ISO 8601 UTC timestamps without external paid OCR APIs.
* **Data Hygiene & Quarantine (Topic 3):** Phone sanitization into standard international `+E.164` format, RFC email validation, disposable email blacklisting, and quarantine routing for tainted records.
* **Dynamic SLA & Urgency Routing (Topic 4):** Multi-rule Switch routing based on transaction tier (`Critical VIP` vs `Standard`) with dynamic calculation of resolution SLA deadlines.
* **Rate-Limited Catalog Harvester (Topic 5):** Looping pagination to retrieve currency exchange rates, partitioned into batches with a controlled 2.0-second delay between chunks to respect downstream API quotas.
* **Multi-Source Synchronization (Topic 6):** Multi-stage `Merge Node` joining merchant transactions, operational order balances, and PDF invoice expense lines using composite key `merchantId`.
* **Zero-Downtime OAuth2 Authentication (Topic 7):** Automated OAuth2 Client Credentials token exchange, proactive token expiry caching (60-second safety buffer), and inline re-authentication.
* **Fault-Tolerant Reliability & Dead Letter Queue (Topic 8):** Node-level `Continue on Fail`, HTTP status classification, 429 dynamic pause-and-retry, 503 automated failover to secondary banking gateway, and Dead Letter Queue (DLQ) logging for unhandled exceptions.

---

### 3. Objectives & Scope

#### 3.1 Course Objectives
* Demonstrate end-to-end fluency with n8n workflow design patterns, expression syntax, and data architecture.
* Build resilient pipelines that isolate failures and prevent workflow crashes.
* Implement production-grade security, credential management, and cryptographic deduplication.

#### 3.2 Learning Scope
* **In Scope:**
  * Configuring n8n Webhook node in `Respond Immediately` mode (HTTP 202).
  * Stateful idempotency hashing using SHA-256 (`merchantId + invoiceNo + amount`).
  * Binary PDF ingestion and extraction using `Extract from File (PDF)` node.
  * RegEx string parsing and Luxon date transformations in n8n Code nodes.
  * Multi-branch Switch node routing with a dedicated fallback triage port.
  * Paginated HTTP harvesting loops with `Split in Batches` and `Wait` nodes.
  * Multi-stream merging with `Merge` nodes (mode: `Merge By Key`).
  * OAuth2 Client Credentials grant simulation with expiration timestamp calculation.
  * Error taxonomy handling: HTTP 429 pause-and-retry, HTTP 503 gateway failover, and Dead Letter Queue (DLQ) buffering.
* **Out of Scope:**
  * Live banking SWIFT/Fedwire network connections.
  * Paid OCR cloud APIs (native n8n PDF extraction must be utilized).

---

### 4. Technical Architecture & Component Flow Diagram

```
                                      [ INGESTION & IDEMPOTENCY (Topic 1) ]
                                                        │
                                                        ▼
                                     [ Webhook: POST /v1/settlements ] ──> Immediate HTTP 202
                                                        │
                                                        ▼
                                     [ Code: SHA-256 Idempotency Filter ]
                                            ├── Duplicate ──> [ Drop & Log Replay Warning ]
                                            └── Unique    ──> [ Cache Token ]
                                                        │
                                                        ▼
                                      [ DATA HYGIENE & SANITIZATION (Topic 3) ]
                                     [ Code: Clean Phone to E.164 & RFC Email ]
                                            ├── Invalid / Disposable ──> [ Quarantine Store ]
                                            └── Valid Clean Profile  ──┐
                                                                       │
                                ┌──────────────────────────────────────┴──────────────────────────────────────┐
                                │                                                                             │
                                ▼                                                                             ▼
              [ INTELLIGENT DOCUMENT PROCESSING (Topic 2) ]                                  [ PAGINATED FX HARVESTER (Topic 5) ]
               [ Extract from File: PDF Invoice Stream ]                                       [ HTTP Request: Fetch FX Rates Page ]
                                │                                                                             │
                                ▼                                                                             ▼
               [ Code: RegEx Extraction Engine ]                                              [ Split in Batches: 5 Items/Chunk ]
               - Extract Invoice #, Items, Date                                                               │
               - Luxon Date Conversion to UTC ISO 8601                                                        ▼
                                │                                                             [ Wait Node: 2s Rate-Limit Pacing ]
                                └──────────────────────────────────────┬──────────────────────────────────────┘
                                                                       │
                                                                       ▼
                                                [ MULTI-SOURCE RECONCILIATION (Topic 6) ]
                                                [ Merge Node 1: Join Orders & Merchant on 'merchantId' ]
                                                                       │
                                                                       ▼
                                                [ Merge Node 2: Append Extracted PDF Expenses ]
                                                                       │
                                                                       ▼
                                                [ Code: Net Settlement Calculation Engine ]
                                                - Net Settlement = Order Total - PDF Expenses
                                                - Converted Payout = Net Settlement * FX Rate
                                                                       │
                                                                       ▼
                                                [ DYNAMIC SLA & PRIORITY ROUTING (Topic 4) ]
                                                [ Switch Node: Evaluate Settlement Tier ]
                                                    ├── Critical VIP (> $100k) ──> [ +1h SLA Deadline & On-Call Alert ]
                                                    ├── Standard (<= $100k)   ──> [ +24h SLA Deadline ]
                                                    └── Fallback Route        ──> [ Triage Queue ]
                                                                       │
                                                                       ▼
                                                [ OAUTH2 TOKEN LIFECYCLE MANAGER (Topic 7) ]
                                                [ Code: Check Cached Token & 60s Expiration Buffer ]
                                                    ├── Expired / Missing ──> [ POST /oauth/token ] ──> [ Cache Token ]
                                                    └── Valid Active Token ──┐
                                                                             │
                                                                             ▼
                                                [ RELIABLE DISPATCH & FAULT ISOLATION (Topic 8) ]
                                                [ HTTP Request: Primary Core Banking API ]
                                                  (Continue on Fail = true)
                                                                             │
                                                                             ▼
                                                [ Switch Node: HTTP Status Taxonomy Classifier ]
                                                    ├── Port 0 (200 OK)  ──> [ Commit to Settled Ledger & Alert ]
                                                    ├── Port 1 (429 Rate)──> [ Read 'Retry-After' ──> Wait ──> Retry Primary ]
                                                    ├── Port 2 (503 Down)──> [ Failover: Post to Secondary Banking Gateway ]
                                                    └── Port 3 (Fatal)   ──> [ Dead Letter Queue (DLQ) & Incident Pager ]
```

---

### 5. Detailed Functional Requirements (FR)

| Requirement ID | Module / Competency | Requirement Description | Priority |
| :--- | :--- | :--- | :---: |
| **FR-SET-001** | **Ingestion (Topic 1)** | The workflow must expose an HTTP POST webhook `/v1/settlements` configured in `Respond Immediately` mode returning HTTP 202 Accepted with a unique `trackingId`. | Critical |
| **FR-SET-002** | **Idempotency (Topic 1)** | Compute a SHA-256 fingerprint from `merchantId + invoiceNumber + grossAmount`. If the hash exists in the local idempotency store, bypass execution and return a duplicate log. | Critical |
| **FR-SET-003** | **PDF Extraction (Topic 2)** | Ingest binary vendor invoice PDFs using `Extract from File (PDF)`. Extract raw text without third-party OCR API dependencies. | High |
| **FR-SET-004** | **RegEx & Luxon (Topic 2)** | Parse extracted PDF text using JavaScript regular expressions for Invoice Number, Line Items, and Dates. Normalize all dates to UTC ISO 8601 (`yyyy-MM-dd'T'HH:mm:ss'Z'`) via Luxon. | High |
| **FR-SET-005** | **Data Hygiene (Topic 3)** | Sanitize merchant phone numbers to international `+E.164` format. Validate email formatting against RFC regex standards. | High |
| **FR-SET-006** | **Spam Quarantine (Topic 3)** | Intercept disposable email domains (`mailinator.com`, `tempmail.com`, etc.) and route defective records to an isolated Quarantine Store with error reason tags. | High |
| **FR-SET-007** | **Dynamic SLA (Topic 4)** | Evaluate payout volume in a Switch node. Payouts $> \$100,000$ receive `Priority = "Critical"` and a 1-hour SLA deadline; standard payouts receive a 24-hour SLA. Unclassified priorities must route to the Fallback port. | Medium |
| **FR-SET-008** | **Paginated Harvest (Topic 5)**| Implement a looping pagination fetch that retrieves FX rates from a mock API until all pages are retrieved. | High |
| **FR-SET-009** | **Batch Throttling (Topic 5)** | Chunk harvested currency items using `Split in Batches` (chunk size = 5) and enforce a 2.0-second pause via the `Wait Node` between iterations to prevent 429 rate violations. | High |
| **FR-SET-010** | **Multi-Stream Merge (Topic 6)**| Use `Merge Nodes` in `Merge By Key` mode joining merchant records, SQL balances, and extracted PDF expenses on composite key `merchantId`. | High |
| **FR-SET-011** | **Net Margin Math (Topic 6)** | Calculate `netPayout = grossAmount - extractedPdfExpenses`, apply currency exchange multiplier, and tag accounts with low margins as `Financial_Risk`. | High |
| **FR-SET-012** | **OAuth2 Lifecycle (Topic 7)** | Implement OAuth2 Client Credentials token retrieval (`POST /oauth/token`). Cache token expiration timestamp and proactively refresh if within 60 seconds of expiry. | Critical |
| **FR-SET-013** | **Fault Isolation (Topic 8)** | Enable `Continue on Fail` on the primary banking HTTP call to intercept errors without aborting the workflow. | Critical |
| **FR-SET-014** | **429 Pause & Retry (Topic 8)**| On HTTP 429, extract `Retry-After` header value (default 3s), pause via `Wait Node`, and re-execute the primary request. | High |
| **FR-SET-015** | **503 Failover (Topic 8)** | On HTTP 503 or network timeout, automatically reroute the payload to the Secondary Backup Banking Gateway. | High |
| **FR-SET-016** | **Dead Letter Queue (Topic 8)**| Route exhausted retries or fatal client errors (HTTP 400) to a Dead Letter Queue (DLQ) containing stack trace, timestamp, and original payload. | High |

---

### 6. Technical Requirements & Node Configurations (TR)

| ID | Parameter | Configuration Specification |
| :--- | :--- | :--- |
| **TR-001** | **Webhook Configuration** | Method: `POST`, Path: `v1/settlements`, Response Mode: `Immediately`, Response Code: `202`. |
| **TR-002** | **PDF Extraction** | Node: `Extract from File`, Operation: `Extract from PDF`, Output Property: `text`. |
| **TR-003** | **Date Conversion** | Expression: `DateTime.fromFormat($json.rawDate, 'MM/dd/yyyy').toUTC().toISO()`. |
| **TR-004** | **Phone Sanitization** | RegEx: `'+' + $json.phone.replace(/[^0-9]/g, '')`. Validated for 10–15 digits. |
| **TR-005** | **Batching & Throttling** | `Split in Batches` batch size: `5`. `Wait Node`: `2 seconds` (`2000 ms`). |
| **TR-006** | **Merge Node Configuration**| Mode: `Combine`, Combination Mode: `Merge By Key`, Key: `merchantId`. |
| **TR-007** | **OAuth2 Grant** | Method: `POST`, Grant Type: `client_credentials`, Header: `Authorization: Bearer <token>`. |
| **TR-008** | **HTTP Node Resilience** | Settings: `Continue on Fail: true`, `Retry on Fail: false` (managed via custom Switch taxonomy). |

---

### 7. Test Execution Verification Matrix (Test Cases)

Every candidate must execute and document the following 5 mandatory verification test cases:

#### TC-001: Happy Path End-to-End Financial Settlement
* **Description:** Ingest a valid settlement transaction with clean merchant data, a standard PDF expense invoice, and valid foreign exchange conversion.
* **Preconditions:** Mock APIs active, valid OAuth2 credentials, token cache empty.
* **Input Payload:**
  ```json
  {
    "merchantId": "MERC-9821",
    "merchantName": "Acrobat Logistics LLC",
    "contactEmail": "billing@acrobatlogistics.com",
    "contactPhone": "(555) 789-1234",
    "grossAmount": 85000.00,
    "currency": "EUR",
    "invoicePdfUrl": "https://dummyjson.com/c/sample-invoice.pdf"
  }
  ```
* **Execution Steps:**
  1. Dispatch HTTP POST to `/v1/settlements`.
  2. Inspect HTTP 202 response and execution start.
  3. Verify phone sanitized to `+15557891234`.
  4. Verify PDF extracted expense: `$5,000.00`.
  5. Verify net settlement calculated: `$80,000.00`.
  6. Verify OAuth2 token fetched and cached.
  7. Verify primary banking API returns HTTP 200 and ledger record marked `Settled`.
* **Expected Result:** Workflow finishes with Status `Success`, zero errors in canvas, settlement committed to ledger.
* **Priority:** High

#### TC-002: Cryptographic Idempotency & Replay Defense
* **Description:** Submit the exact same transaction payload twice within 30 seconds to simulate a network retry or double-click.
* **Preconditions:** TC-001 executed successfully with hash cached in memory.
* **Execution Steps:**
  1. Re-post TC-001 payload with identical `merchantId`, `invoiceNumber`, and `grossAmount`.
  2. Observe Webhook node acknowledgment.
  3. Inspect Code Node idempotency evaluator.
* **Expected Result:** Second run is intercepted by the idempotency filter. Downstream PDF extraction, OAuth2 calls, and banking dispatches are completely bypassed. Log records `Status: Duplicate_Skipped`.
* **Priority:** High

#### TC-003: Data Hygiene Quarantine Barrier
* **Description:** Submit a settlement request with a disposable spam email domain (`merchant@mailinator.com`) and an invalid phone number (`12345`).
* **Preconditions:** Gateway active.
* **Input Payload:**
  ```json
  {
    "merchantId": "MERC-FRAUD-01",
    "contactEmail": "payouts@mailinator.com",
    "contactPhone": "12345",
    "grossAmount": 12000.00,
    "currency": "USD"
  }
  ```
* **Expected Result:** Sanitization node intercepts payload; validates email as blacklisted and phone as malformed. Execution diverts immediately to `Quarantine Store` with tag `DISPOSABLE_EMAIL | MALFORMED_PHONE`. Zero banking calls dispatched.
* **Priority:** High

#### TC-004: Automated Secondary Gateway Failover on HTTP 503
* **Description:** Simulate an outage on the Primary Core Banking API (HTTP 503 Service Unavailable).
* **Preconditions:** Primary mock configured to return HTTP 503; secondary backup gateway active.
* **Execution Steps:**
  1. Submit valid settlement payload.
  2. Primary HTTP node encounters HTTP 503.
  3. Since `Continue on Fail` is active, error passes to Status Taxonomy Switch node.
  4. Port 2 routes execution to Secondary Backup Banking Gateway.
* **Expected Result:** Backup gateway executes successfully (HTTP 200); transaction is committed to ledger with audit tag `Settled_Via_Backup_Gateway`.
* **Priority:** Critical

#### TC-005: Unrecoverable Client Error to Dead Letter Queue (DLQ)
* **Description:** Submit an invalid payload containing a corrupt bank routing number that causes downstream HTTP 400 Bad Request.
* **Preconditions:** Mock banking API configured to reject routing number `000000000`.
* **Execution Steps:**
  1. Submit settlement payload with corrupt routing number.
  2. HTTP Request receives HTTP 400.
  3. Status Taxonomy routes response to Dead Letter Queue (DLQ) handler.
  4. DLQ records payload, error stack trace, and execution ID; triggers on-call pager notification.
* **Expected Result:** Transaction is safely buffered in the DLQ store; zero unhandled workflow crashes; incident alert received with matching Execution ID.
* **Priority:** High

---

### 8. Official 100-Point Assessment Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **1. Functional Architecture & Ingestion** | **25** | Immediate HTTP 202 webhook acknowledgment, SHA-256 idempotency deduplication, and zero duplicate replays. |
| **2. Document AI & Transformations** | **20** | Native PDF extraction, regex multi-line parsing, Luxon ISO 8601 UTC date formatting, and phone E.164 normalization. |
| **3. Looping, Throttling & Merging** | **20** | Looping pagination harvest, Split in Batches chunking with 2s Wait throttling, and multi-stream Merge nodes joined by key. |
| **4. OAuth2 & Reliable Resilience** | **20** | Encrypted OAuth2 Client Credentials lifecycle with 60s buffer, 429 pause-and-retry, 503 automated failover, and DLQ capture. |
| **5. Test Execution Evidence** | **10** | Documented verification of TC-001 through TC-005 with live n8n execution IDs and audit ledger records. |
| **6. Canvas Hygiene & Oral Defense** | **5** | Clean node labeling (`Action_TargetName`), canvas sticky notes, and confident technical defense with Deepesh Jain. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

---

### 9. Submission Bundle Checklist

Candidates must submit the following package to **Deepesh Jain**:
* [ ] **`unified_settlement_gateway_workflow.json`**: Complete n8n workflow export with clean node names and sticky-note annotations.
* [ ] **`test_execution_matrix.md`**: Complete report documenting test runs for TC-001 to TC-005 with n8n execution IDs, timestamps, and screenshots.
* [ ] **`test_assets.zip`**: Sample invoice PDF, mock endpoints configuration, and test JSON payloads.
* [ ] **`walkthrough_video.mp4`**: 7–10 minute narrated walkthrough demonstrating live execution of TC-001 (Happy Path), TC-002 (Idempotency Replay), TC-004 (503 Failover), and TC-005 (DLQ Capture).

---

*Authored and Approved for the Enterprise Automation Assessment Program under the Direction of **Deepesh Jain**.*
