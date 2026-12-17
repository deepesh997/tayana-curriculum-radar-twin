# n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative)
# Master Assessment Charter, Governance & Evaluator Defense Guide
### Comprehensive Practical Certification Framework
### *Integrating API Integration Knowledge Universe (Topics 1–11) & API Integration Hands On (Topics 1–10)*

---

### 📋 Executive Overview & Assessment Charter

This document establishes the official enterprise examination framework, technical governance standards, required toolchains, and defense evaluation protocol for the **n8n Full-Stack API Integration Engineering Assessment**.

This assessment is specifically designed for candidates who have completed the cumulative curriculum spanning:
1. **API Integration Knowledge Universe for n8n (Topics 1 to 11):** HTTP fundamentals, REST/SOAP/GraphQL architectures, query/path parameters, JSON nesting, authentication mechanisms (API Keys, Basic Auth, Bearer Tokens, OAuth 2.0, JWT, HMAC), Postman/Swagger tooling, HTTP status code error taxonomies, webhooks, rate limits, cursor pagination, and enterprise security.
2. **API Integration Hands On for n8n (Topics 1 to 10):** Configuring Postman workspaces, executing GET/POST/PUT/PATCH/DELETE calls, parsing and transforming JSON in n8n, secure credential separation, dynamic HTTP Request node chains, rate-limit pacing, webhook signature verification, multi-API orchestration, execution history debugging, and production packaging.
3. **n8n Level 1 & Level 2 Hands On:** Foundational canvas workflows (Triggers, Set/Edit Fields, IF/Switch routing, Batch looping, Google Sheets / PostgreSQL storage, and alerts) combined with Level 2 enterprise architecture (Asynchronous HTTP 202 patterns, native binary PDF extraction, Luxon UTC ISO 8601 timestamps, `+E.164` phone & RFC email hygiene, multi-stream composite key joins, zero-downtime OAuth2 client credentials lifecycles with 60s safety buffer, and Dead Letter Queue failover routing).

This is a **high-difficulty, enterprise-grade assessment**. The requirements incorporate rigorous mathematical formulas, cryptographic payload verification, stateful concurrency locks, and distributed error recovery. 

Only candidates who possess genuine, hands-on mastery of API mechanics, HTTP protocols, JavaScript execution contexts, and n8n internal lifecycles will be capable of achieving a passing mark.

The assessment program and technical defense are governed and evaluated under the direct leadership of **Deepesh Jain** (Course Lead / Lead Evaluator).

---

### ⏱️ Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Assessment Title** | Comprehensive API Integration Engineering Certification (L1 & L2 Cumulative) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Target Audience** | Enterprise Automation Engineers, API Integration Developers, Cloud Architects |
| **Curriculum Scope** | **API Knowledge Universe (Topics 1–11)** + **API Hands On (Topics 1–10)** + **n8n Level 1 & Level 2** |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Timebox for Hands-On Build, Test & Evidence) |
| **Oral Architecture Defense** | **15 Minutes** (Mandatory Live Code Walkthrough & Evaluator Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (with 100% compliance across all 5 Zero-Tolerance Gates) |
| **Primary Tools Required** | **n8n (v1.40+)**, **Postman Desktop**, **PostgreSQL / Supabase**, and **Node.js Crypto** |

---

### 🎯 Cumulative Competency Mapping (Curriculum Synthesis)

The assessment evaluates the candidate's end-to-end capability by synthesizing all 21 learning topics into a single distributed enterprise architecture:

```
========================================================================================================================
                                       CUMULATIVE COMPETENCY SYNTHESIS MATRIX
========================================================================================================================
 API KNOWLEDGE UNIVERSE (TOPICS 1–11)     API HANDS-ON (TOPICS 1–10)               N8N LEVEL 1 & LEVEL 2 HANDS-ON
 ------------------------------------     --------------------------               ------------------------------
 • Topic 1: API & System Integration      • Topic 1: Dev Environment (Postman+n8n) • L1: Webhook & Scheduled Triggers
 • Topic 2: HTTP Protocols & Methods      • Topic 2: Multi-Method Calls (CRUD)     • L1: Dynamic Expressions ($json)
 • Topic 3: REST, GraphQL, Webhooks       • Topic 3: JSON Querying & Flattening    • L1: IF & Multi-Branch Switch Routing
 • Topic 4: Headers, Query & Path Params  • Topic 4: Secure Credentials & Auth     • L1: Split in Batches Looping
 • Topic 5: JSON Schema & Nesting         • Topic 5: Chained HTTP Request Flows    • L1: Google Sheets / PostgreSQL Ledger
 • Topic 6: Basic, Bearer, OAuth2, JWT    • Topic 6: Pacing, Errors & Retries      • L2: Asynchronous HTTP 202 Ingestion
 • Topic 7: Postman & Swagger OpenAPI     • Topic 7: Webhook Ingest & Signatures   • L2: Native PDF Extraction (Extract File)
 • Topic 8: Status Codes & Error Taxonomy • Topic 8: Multi-API Orchestration       • L2: Luxon UTC ISO 8601 Timestamps
 • Topic 9: Event-Driven Webhooks         • Topic 9: Automated Test Collections    • L2: International Hygiene (+E.164, RFC)
 • Topic 10: Rate Limits & Pagination     • Topic 10: Production Deployment & DLQ  • L2: Composite Key Merge Join
 • Topic 11: Enterprise API Security                                               • L2: OAuth2 60s Buffer & DLQ Failover
========================================================================================================================
```

---

### 🛠️ Upfront Mandatory Toolchain Requirements

Candidates must configure and connect the following tools upfront before beginning the assessment. No project may be delivered with mocked static text where an active API or tool integration is specified:

1. **n8n Workflow Engine (v1.40+):** Local instance (Desktop / Docker) or n8n Cloud. Must have access to Webhook nodes, HTTP Request nodes, Code nodes, Merge nodes, Split in Batches, and native File nodes.
2. **Postman Desktop Client:** Installed and configured with a dedicated workspace. Candidates must supply an exported Postman Collection (`collection.json`) containing parameterized test requests for all endpoints.
3. **PostgreSQL Database:** Supabase, Neon, Railway, or local Docker container. Used for atomic state caching, transaction ledgers, and Dead Letter Queue (DLQ) tables.
4. **Node.js Runtime Crypto:** Native Node.js `crypto` module inside n8n Code nodes (for HMAC-SHA256, `crypto.timingSafeEqual`, and AES-256-GCM symmetric decryption).
5. **Mock Server / API Sandboxes:** Public free endpoints ([DummyJSON](https://dummyjson.com/c/custom-response), [httpstat.us](https://httpstat.us), or Postman Mock Server). Zero paid API subscriptions are required.

---

### 🛑 Zero-Tolerance Quality Gates (Instant Disqualification: 0 / 100)

Failure in any single gate below results in an **immediate failing grade of 0 / 100**, requiring a formal re-examination:

* **Gate 1: Exposed Plaintext Secrets:** Storing plaintext client secrets, private keys, HMAC tokens, or database passwords directly within canvas nodes or Code nodes rather than using n8n Credentials or Environment Variables (`$env`).
* **Gate 2: Silent API Failures:** Allowing external HTTP 4xx/5xx errors, network drops, or payload parsing exceptions to crash the workflow silently without capturing error telemetry, routing to the Dead Letter Queue (DLQ), and alerting operations.
* **Gate 3: Fabricated Execution Proof:** Submitting test reports without verifiable, system-generated live n8n Execution IDs matching database timestamps and Postman response headers.
* **Gate 4: Unbounded Infinite Looping:** Implementing pagination loops, batch loops, or retry handlers without deterministic termination boundaries and maximum cycle safeguards.
* **Gate 5: Timing-Vulnerable Cryptographic Bypass:** Disabling or skipping HMAC signature verification, using naive non-constant-time string comparison (`===`) for security hashes, or omitting bi-directional replay window validation.

---

### 📊 Official 100-Point Assessment Scoring Rubric

| Evaluation Dimension | Points | Rigorous Technical Scoring Criteria |
| :--- | :---: | :--- |
| **1. Asynchronous Ingestion & Cryptographic Shield** | **20** | Immediate HTTP 202 intake; HMAC-SHA256 signature verification over raw request body buffer; constant-time byte comparison using `crypto.timingSafeEqual`; bi-directional RFC 3339 replay clock drift validation ($\le \pm 300\text{s}$). |
| **2. Multi-Protocol Ingestion (GraphQL, REST & PDF Extraction)** | **15** | Upstream GraphQL query execution with variable binding; native binary PDF text extraction (`Extract from File`) with JavaScript regular expression table tokenizers and Luxon UTC ISO 8601 normalization. |
| **3. Complex Algorithmic Reshaping & Data Hygiene** | **15** | Flattening hierarchical parent-child JSON arrays in Code nodes; international telephone normalization to `+E.164`; RFC 5322 email regex verification; disposable email domain blacklist filtering and risk scoring. |
| **4. Header-Based Pagination & Rate-Limited Batching** | **15** | Traversal of RFC 5988 `Link` response headers; opaque Base64 cursor decoding (`Buffer.from(...)`); token-bucket rate-limiting using `X-RateLimit-Reset` and `Wait` nodes; multi-stream `Merge` join on composite keys. |
| **5. OAuth2 Lifecycle, Error Taxonomy & DLQ Resilience** | **20** | Stateful OAuth2 client credentials caching with proactive 60-second safety buffer; error taxonomy classification (400 Poison Pill vs 401 Re-Auth vs 429 Jittered Backoff vs 503 Gateway Failover); canonical Dead Letter Queue (DLQ) buffering. |
| **6. Postman Test Suite, Evidence & Oral Defense** | **15** | Complete Postman collection provided; live execution matrix with genuine n8n Execution IDs across 7 rigorous test vectors; articulate oral defense during grilling with Lead Evaluator Deepesh Jain. |
| **Total** | **100** | **Passing Minimum Threshold: 75.0 / 100.0** |

---

### 📦 Mandatory Candidate Submission Package

Prior to scheduling their oral defense with **Deepesh Jain**, candidates must package and submit the following four core deliverables:

```
========================================================================================
                          CANDIDATE SUBMISSION ARTIFACTS
========================================================================================
  [1] N8N WORKFLOW JSON (.json)          --> Complete deployable, exportable workflow.
  [2] POSTMAN TEST COLLECTION (.json)    --> Exported Postman v2.1 collection with tests.
  [3] POSTGRESQL DDL SCRIPT (.sql)       --> Complete database migration schema.
  [4] TEST EXECUTION MATRIX (.pdf / .md) --> Live execution IDs, timestamps & payload logs.
  [5] NARRATED DEFENSE VIDEO (.mp4)      --> 8 to 12 min live walkthrough & code explanation.
========================================================================================
```

---

### 🕵️ Evaluator's Secret Grilling & Oral Defense Guide
*(For the exclusive use of Lead Evaluator **Deepesh Jain** during the 15-minute viva)*

Candidates are encouraged to be resourceful problem solvers during the 4:30-hour practical build. However, during the technical defense, the evaluator must verify that the associate genuinely understands the inner mechanics of HTTP protocols, cryptographic algorithms, and distributed systems architecture:

#### Probing Category A: Cryptographic HMAC, Raw Buffers & Constant-Time Security
* **Question to Candidate:** *"In your Webhook validation Code node, why did you have to use `crypto.timingSafeEqual` rather than standard JavaScript `===` to compare the computed HMAC with the `x-signature-sha256` header? What vulnerability does this prevent?"*
  * **Expected Answer:** Standard string comparison operators (`===`) compare strings character-by-character and terminate early at the first mismatched byte. This introduces measurable latency differences (timing attacks), allowing an attacker to deduce the correct HMAC hash one character at a time. `crypto.timingSafeEqual` performs a constant-time comparison across the entire byte buffer regardless of mismatches, eliminating side-channel timing leaks.
  * 🚩 **Red Flag:** Candidate claims `===` is fine or does not know what a side-channel timing attack is.

* **Question to Candidate:** *"Why must the HMAC signature be calculated over the raw, unparsed request body string rather than `JSON.stringify($json)`?"*
  * **Expected Answer:** In JavaScript, `JSON.stringify()` does not guarantee deterministic key order, whitespace formatting, or identical unicode escaping compared to the raw inbound byte stream. Re-stringifying parsed JSON alters the payload string, resulting in a completely different SHA-256 hash digest and causing valid signatures to fail.
  * 🚩 **Red Flag:** Candidate claims they used `JSON.stringify($json)` and cannot explain why JSON key ordering affects cryptographic hashes.

#### Probing Category B: Multi-Protocol Orchestration (GraphQL vs REST)
* **Question to Candidate:** *"Walk me through how your workflow queried the upstream GraphQL endpoint using n8n's HTTP Request node. How does GraphQL differ over HTTP from a standard REST GET request?"*
  * **Expected Answer:** While REST GET queries use URL path parameters and query strings, GraphQL queries over HTTP are transmitted as HTTP `POST` requests with a `Content-Type: application/json` header. The request body must contain a JSON payload with a `query` string property (containing the GraphQL document) and an optional `variables` object. The response always returns HTTP 200 with data nested inside `response.data`.
  * 🚩 **Red Flag:** Candidate thinks GraphQL uses GET query parameters or doesn't know why POST is used.

#### Probing Category C: Header-Based Pagination & Base64 Token Decoupling
* **Question to Candidate:** *"How did your loop detect the end of paginated catalog pages? Why did you extract the cursor from the RFC 5988 `Link` header rather than the JSON response body?"*
  * **Expected Answer:** Modern enterprise APIs (GitHub, Shopify, Stripe) comply with RFC 5988, embedding relation links in the HTTP `Link` response header. The Code node parses the header using regex `/<([^>]+)>;\s*rel="next"/`. It extracts the `cursor` query parameter and decodes the Base64 token (`Buffer.from(cursor, 'base64').toString('utf8')`) to inspect the checkpoint. When the `Link` header omits `rel="next"`, the loop condition breaks.
  * 🚩 **Red Flag:** Candidate looks for cursor in the JSON body, showing they failed to implement header-based pagination.

#### Probing Category D: Stateful In-Memory Concurrency & Token Mutex
* **Question to Candidate:** *"In Phase 8, you implemented an in-memory token mutex lock in `$getWorkflowStaticData('global')`. What problem does this solve when multiple concurrent webhooks fire during a flash sale?"*
  * **Expected Answer:** If multiple workflow executions trigger simultaneously when the OAuth2 token expires, all workers would simultaneously detect an expired token and bombard the identity server with token exchange requests (the Thundering Herd problem). The mutex lock (`isRefreshing = true`) forces concurrent executions to pause in an n8n Wait node while the first worker refreshes the token, allowing subsequent workers to reuse the cached token.
  * 🚩 **Red Flag:** Candidate doesn't know what a mutex lock or race condition is.

#### Probing Category E: Error Taxonomy, Circuit Breaker & Dead Letter Queue (DLQ)
* **Question to Candidate:** *"Why does your workflow treat HTTP 400 Bad Request differently from HTTP 503 Service Unavailable? Why must an HTTP 400 never be retried?"*
  * **Expected Answer:** HTTP 503 is a transient infrastructure outage that can recover upon retrying or failing over to a secondary gateway. HTTP 400 Bad Request is a client-side semantic or schema defect (a Poison Pill). Retrying a Poison Pill will perpetually fail, wasting API rate-limit quotas and blocking worker threads. It must immediately be quarantined to the Dead Letter Queue (DLQ).
  * 🚩 **Red Flag:** Candidate retries all errors blindly without status code taxonomy classification.

---

### 📋 Candidate Evaluation Scorecard Template

```
========================================================================================
                 OFFICIAL CANDIDATE PRACTICAL ASSESSMENT SCORECARD
========================================================================================
 Candidate Name       : _________________________________________________
 Evaluator Name       : Deepesh Jain (Lead Evaluator)
 Assessment Date      : ______________________
 Workflow File Name   : _________________________________________________
 Live Execution ID(s) : _________________________________________________
========================================================================================

 SCORE BREAKDOWN:
  [1] Asynchronous Ingestion & Cryptographic Shield   (Max: 20 pts) : _____ pts
  [2] Multi-Protocol Ingestion (GraphQL + REST + PDF) (Max: 15 pts) : _____ pts
  [3] Algorithmic Reshaping & Contact Hygiene         (Max: 15 pts) : _____ pts
  [4] Header-Based Pagination & Token-Bucket Pacing   (Max: 15 pts) : _____ pts
  [5] OAuth2 Lifecycle, Error Taxonomy & DLQ          (Max: 20 pts) : _____ pts
  [6] Postman Collection & Oral Defense Execution     (Max: 15 pts) : _____ pts
 ---------------------------------------------------------------------------------------
  TOTAL SCORE                                         (Max: 100 pts): _____ pts
 ---------------------------------------------------------------------------------------

 ZERO-TOLERANCE GATE VERIFICATION:
  [ ] Gate 1: Zero Plaintext Secrets in Canvas Nodes           --> [ PASS / FAIL ]
  [ ] Gate 2: Zero Silent Failures (All Errors Audited)        --> [ PASS / FAIL ]
  [ ] Gate 3: Live n8n Execution IDs Verified                  --> [ PASS / FAIL ]
  [ ] Gate 4: Deterministic Loop Exit Conditions Validated     --> [ PASS / FAIL ]
  [ ] Gate 5: Timing-Safe HMAC Cryptography Active             --> [ PASS / FAIL ]

 FINAL RESULT: [ ] CERTIFIED (>= 75.0 & All Gates Passed)   [ ] RE-EXAMINATION REQUIRED
 Evaluator Signature: ___________________________________ Date: ________________________
========================================================================================
```

