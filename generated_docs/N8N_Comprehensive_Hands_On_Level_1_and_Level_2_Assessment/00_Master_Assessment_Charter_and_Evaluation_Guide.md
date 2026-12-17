# n8n Full-Stack Automation Engineering (Level 1 & Level 2 Cumulative)
# Master Assessment Charter, Governance & Evaluator Defense Guide
### Comprehensive Practical Certification Framework (Projects 01 to 08 + Midterm Capstone)

---

### 📋 Executive Overview & Assessment Charter

This document establishes the official enterprise examination framework, governance standards, evaluation criteria, and candidate defense protocol for the **n8n Full-Stack Automation Engineering Assessment Suite (Level 1 & Level 2 Cumulative)**.

This assessment suite is specifically calibrated for associates who have undergone rigorous hands-on training across both **n8n Level 1 (Foundational Workflow Automation)** and **n8n Level 2 (Advanced Production Integration & Distributed Architecture)**. 

The assessment program evaluates a candidate's ability to architect, build, configure, test, and defend production-grade, distributed business automation workflows. Every project incorporates authentic enterprise constraints, mathematical formulas, cryptographic protections, and distributed resilience patterns:
* **Level 1 Competencies:** Webhook & Cron triggers, Set/Edit Fields normalization, dynamic variable interpolation (`{{ $json.fieldName }}`), IF conditional branching, multi-branch Switch routing, Split in Batches looping, Google Sheets database updates, automated Gmail/Slack notifications, and node-level error handling.
* **Level 2 Competencies:** Asynchronous HTTP 202 patterns, native binary PDF extraction (`Extract from File`), custom JavaScript regex tokenizers, Luxon UTC ISO 8601 timestamps, international data hygiene (`+E.164`, RFC 5322 regex, burner domain blacklists), multi-stream composite key joins (`Merge` node), zero-downtime OAuth2 Client Credentials lifecycles (60s proactive buffer), HTTP error taxonomy classification (400 vs 401 vs 429 vs 503), secondary gateway hot failovers, and Dead Letter Queue (DLQ) exception buffering.
* **The Advanced Problem-Solving Elements (Not Hand-Held in Tutorials):** Dual HMAC-SHA256 & AES-256-GCM cryptography, Levenshtein fuzzy string distance reconciliation, Shannon entropy bot detection, bitwise CIDR subnet evaluation, exact business working-hours SLA engines (skipping weekends & holidays), RFC 5988 `Link` response header cursor pagination, recursive ragged tree flattening, atomic token concurrency mutex locking, and finite state machine (FSM) circuit breakers.

All assessments are governed and reviewed under the direct evaluation of **Deepesh Jain** (Course Lead / Lead Evaluator).

---

### ⏱️ Master Project Matrix (Projects 01 to 08 + Capstone)

| Project # | Project Code | Industry Domain & Project Title | Core Cumulative Tech Stack | Allocated Time | Specification Link |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **Project 01** | `N8N-CUMULATIVE-PRJ-01` | **Multi-Tenant B2B Webhook & Cryptographic Shield** | HMAC-SHA256 Raw Body, AES-256-GCM PII Decryption, Replay Window (±300s), Idempotency | 2.5 Hours | [Open Project 01 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_01_Multi_Tenant_B2B_Webhook_and_Cryptographic_Shield.md) |
| **Project 02** | `N8N-CUMULATIVE-PRJ-02` | **Logistics PDF Manifest & Fuzzy Discrepancy Engine** | Native PDF Extraction, Regex Line Parsing, Levenshtein Distance SKU Matching, IATA Volumetric Math | 2.5 Hours | [Open Project 02 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_02_Unstructured_Logistics_PDF_Manifest_and_Fuzzy_Reconciliation.md) |
| **Project 03** | `N8N-CUMULATIVE-PRJ-03` | **Real-Time Fraud Quarantine & Graph Risk Pipeline** | Shannon Entropy Bot Detection, Bitwise CIDR Subnet Parsing, `$getWorkflowStaticData` Velocity Window | 2.5 Hours | [Open Project 03 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_03_Real_Time_Fraud_Quarantine_and_Graph_Risk_Pipeline.md) |
| **Project 04** | `N8N-CUMULATIVE-PRJ-04` | **ITSM Multi-Tier Service Desk & Business-Hours SLA** | Multi-Branch Switch, Sentiment Regex, Exact 09:00-17:00 EST Business Hours SLA Algorithm | 2.5 Hours | [Open Project 04 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_04_Intelligent_ITSM_Service_Desk_and_Working_Hours_SLA_Router.md) |
| **Project 05** | `N8N-CUMULATIVE-PRJ-05` | **High-Throughput Catalog Harvester & Adaptive Limiter** | RFC 5988 `Link` Header Cursor, Base64 Decoder, Adaptive PID-Style Token Bucket Wait Pacing | 2.5 Hours | [Open Project 05 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_05_High_Throughput_Catalog_Harvester_and_Adaptive_Rate_Limiter.md) |
| **Project 06** | `N8N-CUMULATIVE-PRJ-06` | **Enterprise Customer 360 & Ragged Tree Normalizer** | Recursive 4-Level Ragged Array Walker, Composite Key Left Join (`Merge`), Delta SHA-256 Hashing | 2.5 Hours | [Open Project 06 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_06_Enterprise_Customer_360_and_Ragged_Tree_Normalizer.md) |
| **Project 07** | `N8N-CUMULATIVE-PRJ-07` | **Zero-Downtime OAuth2 Token Mutex & Signed JWT** | In-Memory Mutex Lock, RFC 7523 Signed JWT Client Assertion, 60s Proactive Expiration Buffer | 2.5 Hours | [Open Project 07 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_07_Zero_Downtime_OAuth2_Token_Mutex_and_JWT_Lifecycle.md) |
| **Project 08** | `N8N-CUMULATIVE-PRJ-08` | **Incident Remediation & Circuit Breaker Engine** | Finite State Machine (CLOSED/OPEN/HALF-OPEN), Poison Pill Quarantine, Full-Jitter Backoff | 2.5 Hours | [Open Project 08 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_08_Autonomous_Incident_Remediation_and_Circuit_Breaker_Engine.md) |
| **Capstone** | `N8N-CAPSTONE-LVL1-LVL2-PRJ` | **Autonomous Settlement, Fraud Firewall & Gateway** | End-to-End Synthesis: HMAC Webhook, Mutex Deduplication, PDF Audit, Ragged Trees, OAuth2 & DLQ | 4.0 Hours | [Open Capstone Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/N8N_Comprehensive_Capstone_Assessment_Specification.md) |

---

### 🏛️ Assessment Governance & Submission Rules

| Parameter | Specification |
| :--- | :--- |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** per project (100% compliance on Zero-Tolerance Gates required) |
| **Practical Examination Mode** | Hands-on build on local n8n instance (Desktop or Docker) |
| **External Dependencies** | Zero Paid APIs. All projects operate using built-in n8n nodes, local Node.js crypto, or free mock endpoints ([DummyJSON](https://dummyjson.com/c/custom-response) / Postman Mock Server). |

---

### 📦 Mandatory Candidate Submission Package

Every candidate must bundle and submit the following four mandatory deliverables prior to technical defense sign-off:

```
========================================================================================
                          CANDIDATE SUBMISSION DELIVERABLES
========================================================================================
  [1] N8N WORKFLOW JSON (.json)          --> Complete deployable workflow export
  [2] TEST EXECUTION EVIDENCE (.pdf/.md) --> Payloads, live n8n execution IDs, output logs
  [3] SYNTHETIC MOCK ASSET PACK (.zip)   --> Test PDF documents, mock JSON data schemas
  [4] NARRATED DEFENSE VIDEO (.mp4)      --> 8 to 12 min live execution, error demo & defense
========================================================================================
```

---

### 🛑 Zero-Tolerance Quality Gates (Immediate Failure: 0 / 100)
* **Gate 1: Exposed Plaintext Secrets:** Storing plaintext client secrets, passwords, or private keys directly in canvas nodes rather than using n8n Credentials or Environment Variables (`$env`).
* **Gate 2: Silent Flow Failures:** Allowing unexpected API faults or network drops to crash without recording an audit event or routing to the Dead Letter Queue (DLQ).
* **Gate 3: Fabricated Execution Evidence:** Submitting mock run summaries without verifiable live n8n execution IDs and timestamped execution records.
* **Gate 4: Unbounded Infinite Loops:** Implementing batch looping, cursor pagination, or retry routines without deterministic termination boundaries and maximum iteration safeguards.
* **Gate 5: Cryptographic & Security Bypass:** Disabling or skipping cryptographic webhook signature verification, replay timestamp validation, or data hygiene firewalls under any test condition.

---

### 📊 Official 100-Point Assessment Scoring Rubric

| Evaluation Dimension | Points | Rigorous Evaluation Criteria |
| :--- | :---: | :--- |
| **1. Functional Architecture & Trigger Integrity** | **25** | Workflow executes end-to-end without unhandled interruptions; webhook ingestion, immediate acknowledgments (HTTP 202/200), conditional routing, and downstream API calls function precisely as specified. |
| **2. Data Transformation & Code Node Algorithmic Precision** | **20** | Flawless JavaScript execution in Code nodes; advanced regex tokenization, mathematical formulas (IATA volumetric, Shannon entropy, Levenshtein distance, working-hours calendar, tree flattening) execute cleanly with zero null pointer errors. |
| **3. Reliability, Error Handling & DLQ Management** | **20** | Rigorous use of `Continue on Fail`, error taxonomy classification (400 vs 401 vs 429 vs 503), full-jitter exponential backoff, circuit breaker state transitions, and canonical Dead Letter Queue (DLQ) buffering. |
| **4. Security, Cryptography & State Management** | **15** | HMAC-SHA256 raw body validation, AES-256-GCM PII decryption, RFC 3339 replay window checks (±300s), in-memory concurrency mutex caching via `$getWorkflowStaticData('global')`. |
| **5. Testing Evidence & Verification** | **10** | Verifiable test execution matrix submitted with genuine live n8n execution IDs covering happy path, corrupted security vectors, edge-case structural mismatches, and recovery. |
| **6. Technical Defense & Code Hygiene** | **10** | Clean, descriptive `Action_TargetName` node naming, color-coded Sticky Notes demarcating workflow zones, and articulate oral defense with Deepesh Jain. |
| **Total** | **100** | **Passing Minimum: 75.0 / 100.0** |

---

### 🕵️ Evaluator's Cross-Project Oral Defense Guide
*(For the exclusive use of Lead Evaluator **Deepesh Jain** during candidate viva evaluations)*

Use these project-specific probing questions to verify whether candidates genuinely understand their implementations:

#### Project 01: Cryptographic Shield & AES-GCM
* **Question:** *"Why does AES-256-GCM require an `authTag`? What specific attack occurs if you use AES-256-CBC without an integrity tag?"*
  * **Expected Answer:** GCM is an authenticated encryption mode that provides both secrecy and message integrity. CBC only encrypts; without an auth tag or HMAC, an attacker can manipulate ciphertext bits (bit-flipping attack) to alter plaintext values without detection.

#### Project 02: Logistics Manifest & Levenshtein Matching
* **Question:** *"What is the time complexity of the Levenshtein algorithm in your Code node, and how did you prevent it from slowing down the workflow when processing hundreds of line items?"*
  * **Expected Answer:** Time complexity is $O(m \times n)$ where $m$ and $n$ are string lengths. Performance is maintained by first checking exact matches ($O(1)$ lookup in a Set), restricting fuzzy comparison only to strings with matching length prefixes ($\pm 2$ characters), and breaking early if minimum distance exceeds the threshold.

#### Project 03: Fraud Quarantine & Shannon Entropy
* **Question:** *"Explain how your bitwise subnet check `(ipInt & mask) === (subnetInt & mask)` works in JavaScript. What happens if you don't use the unsigned right shift `>>> 0` when converting octets?"*
  * **Expected Answer:** JavaScript bitwise operators treat operands as 32-bit signed two's complement integers. Without applying the unsigned right shift `>>> 0`, IP addresses where the first octet is $\ge 128$ evaluate to negative numbers, corrupting CIDR comparisons.

#### Project 04: ITSM Working-Hours SLA Engine
* **Question:** *"If a P1 incident arrives on a Friday at 16:45:00 EST with a 4-hour SLA, walk me through every step your code executes to calculate the exact resolution deadline."*
  * **Expected Answer:** The code consumes the remaining 15 minutes of Friday (until 17:00:00), leaving 3 hours 45 minutes (225 minutes). It recognizes Saturday and Sunday are non-working days, advances the cursor to Monday 09:00:00 EST, adds 225 minutes, and outputs Monday at 12:45:00 EST (17:45:00 UTC).

#### Project 05: Catalog Harvester & Adaptive Limiter
* **Question:** *"How does your adaptive rate limiter calculate sleep duration from `X-RateLimit-Reset` and `X-RateLimit-Remaining`? Why is this superior to static delay?"*
  * **Expected Answer:** It divides the remaining time until reset by the remaining quota. If 60 seconds remain and 30 requests are left, it paces requests at $60/30 = 2.0$ seconds. If 90 requests remain, it speeds up to $60/90 = 0.66$ seconds, maximizing throughput without risking HTTP 429 bans.

#### Project 06: Customer 360 & Ragged Tree Normalizer
* **Question:** *"Explain the difference between `$input.all()` and `$input.item` in your tree-flattening Code node. Why does outputting multiple items require wrapping each object in `{ json: item }`?"*
  * **Expected Answer:** `$input.all()` ingests the complete incoming array of items. When unnesting 1 tree into 50 leaf items, returning an array of objects wrapped in `{ json: item }` is mandatory because n8n's internal data engine uses the `{ json: ..., binary: ... }` envelope structure to pass items to downstream nodes.

#### Project 07: OAuth2 Token Mutex & Signed JWT
* **Question:** *"How does your in-memory token mutex lock in `$getWorkflowStaticData('global')` prevent the thundering herd problem during concurrent executions?"*
  * **Expected Answer:** When the token expires, the first execution sets `isRefreshing = true` and `refreshStartedAt = now`. Concurrent executions detect `isRefreshing === true`, bypass the token endpoint, pause in an n8n Wait node, and wake up to read the refreshed token stored by the first execution.

#### Project 08: Circuit Breaker & Poison Pill DLQ
* **Question:** *"What is the state transition flow between CLOSED, OPEN, and HALF-OPEN in your Circuit Breaker? How does a Poison Pill bypass the breaker?"*
  * **Expected Answer:** 3 consecutive transient 5xx failures trip `CLOSED` to `OPEN` (fast-bypassing primary calls). After 30s cooldown, it transitions to `HALF-OPEN` to allow 1 canary probe. A Poison Pill (HTTP 400) is caused by client payload defects, not server health, so it is quarantined immediately to DLQ without incrementing server failure counters.
