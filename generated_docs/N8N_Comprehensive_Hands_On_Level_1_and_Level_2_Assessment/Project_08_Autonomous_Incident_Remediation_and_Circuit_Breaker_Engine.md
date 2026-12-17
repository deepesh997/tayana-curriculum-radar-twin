# Requirement Document: n8n Full-Stack Automation Engineering
## Project 08: Autonomous Incident Remediation, Circuit Breaker & Distributed Dead Letter Queue Engine
### Cumulative Hands-On Assessment (Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 07: OAuth2 Mutex](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_07_Zero_Downtime_OAuth2_Token_Mutex_and_JWT_Lifecycle.md) | **Project 08: Circuit Breaker & DLQ** | [Comprehensive Capstone Specification](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/N8N_Comprehensive_Capstone_Assessment_Specification.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 08: Autonomous Incident Remediation, Circuit Breaker & Distributed DLQ Engine |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CUMULATIVE-PRJ-08** |
| **Industry Domain** | Site Reliability Engineering (SRE), Core Banking Payouts & Fault Tolerance |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs. Uses local n8n instance, Node.js runtime, and mock failure endpoints. |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Core banking clearinghouses experience severe cascading failures when downstream payment rails suffer network degradation or brownouts:
1. **Cascading Failure & Resource Exhaustion:** When a downstream payment processor slows down, upstream automation workflows continue hammering the struggling API with thousands of retries, transforming a minor latency blip into a complete cluster crash.
2. **Poison Pill Ingestion:** Malformed transactions with unprocessable payloads trigger endless retry loops, clogging batch worker threads and exhausting system RAM.
3. **Silent Drop of Critical Financial Records:** Basic automation flows fail without capturing error metadata, leaving finance teams blind to lost settlements until customers complain.

#### 2.2 The Automation Solution
Candidates must build an **Autonomous Incident Remediation, Circuit Breaker & Distributed Dead Letter Queue Engine** in n8n synthesizing:
* **Level 1 Foundations:** Webhook / Cron trigger, Set/Edit Fields normalization, HTTP Request node configuration, Google Sheets ledger updates, and P1 incident Slack/Email alerting.
* **Level 2 Architecture:** Node-level `Continue on Fail`, error taxonomy classification (400 vs 401 vs 429 vs 503), secondary gateway failover, and Dead Letter Queue (DLQ) exception buffering.
* **Distributed Circuit Breaker & Poison Pill Protection:**
  * Implement a stateful **Finite State Machine (FSM) Circuit Breaker** (`CLOSED`, `OPEN`, `HALF-OPEN`) across executions using `$getWorkflowStaticData('global')`.
  * If consecutive failures reach 3 within 60 seconds, trip state to `OPEN`, immediately shunting all incoming transactions to the Hot Secondary Gateway or DLQ without firing calls to the damaged primary service.
  * After a 30-second cooldown, transition to `HALF-OPEN`, dispatching a single canary transaction to test recovery.
  * Classify client errors (HTTP 400 Bad Request) as non-retryable **Poison Pills**, isolating them immediately to a dedicated Quarantine DLQ without triggering retries.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook Ingest POST /v1/disburse/execute] -->|Disbursement JSON| B[Phase 1: Inspect Circuit Breaker FSM State staticData]
    
    B --> C{Current Breaker State?}
    C -->|CLOSED: Healthy| D[Phase 2: Dispatch Primary Banking Gateway Call Continue on Fail]
    
    C -->|OPEN: Outage Active| E{Has 30s Cooldown Passed? now - trippedAt > 30000}
    E -->|No: Still Tripped| F[Phase 3: Fast-Bypass Straight to Secondary Gateway]
    E -->|Yes: Cooldown Done| G[Phase 4: Transition to HALF-OPEN & Dispatch Single Canary Call]
    
    C -->|HALF-OPEN: Testing| G
    
    D -->|200 OK: Success| H[Reset failureCount = 0 & Persist Settlement Success]
    D -->|400 Bad Request: Poison Pill| I[Phase 5: Flag as POISON_PILL & Quarantine Directly to DLQ]
    D -->|500/503: Server Failure| J[Phase 6: Increment failureCount & Check Threshold]
    
    G -->|Canary 200 OK| K[Recovery Confirmed: Set State CLOSED & failureCount = 0]
    G -->|Canary Failed 5xx| L[Recovery Failed: Re-Trip State to OPEN for 60s Cooldown]
    
    J -->|failureCount >= 3| M[Trip Breaker to OPEN & Fire Critical SRE Alert]
    J -->|failureCount < 3| N[Phase 7: Full-Jitter Exponential Backoff & Retry Primary]
    
    M --> F
    F -->|Secondary Succeeded 200| O[Persist to Backup Settlement Sheet & Log Warning]
    F -->|Secondary Also Failed 5xx| P[Phase 8: Construct Dead Letter Queue DLQ Buffered Schema]
    
    P --> Q[Persist to DLQ Incident Master & Dispatch P1 Escalation]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Circuit Breaker FSM State Inspection
* **Static Memory Structure (`$getWorkflowStaticData('global')`):**
  * `staticData.breakerState`: Enum `"CLOSED"` | `"OPEN"` | `"HALF-OPEN"` (Default: `"CLOSED"`).
  * `staticData.failureCount`: Integer tracking consecutive failures (Default: `0`).
  * `staticData.trippedAt`: Milliseconds epoch when breaker tripped.
  * `staticData.canaryInFlight`: Boolean tracking active canary probe.
* **Transition Logic in Code Node:**
  * If `breakerState === "OPEN"`:
    * If `Date.now() - staticData.trippedAt > 30000` (30 seconds elapsed):
      * Transition `staticData.breakerState = "HALF-OPEN"`.
      * Allow current execution to act as Canary Probe.
    * Else:
      * Fast-bypass Primary Gateway immediately; route directly to Secondary Gateway.

#### Phase 2 & 5: Primary Gateway Dispatch & Poison Pill Detection
* **HTTP Dispatch:** Call Primary Banking Disbursal endpoint with `Continue on Fail: true`.
* **Taxonomy Classification:**
  * **HTTP 200 / 201:** Proceed to success ledger.
  * **HTTP 400 Bad Request:** Payload schema violation or invalid bank code.
    * Mark `errorType: "POISON_PILL"`.
    * **Do not retry.** Route directly to DLQ Quarantine to prevent blocking system resources.
  * **HTTP 500 / 503 / Timeout:** Transient server failure. Proceed to Phase 6.

#### Phase 6: Threshold Evaluation & Breaker Tripping
* **Circuit Tripping Logic:**
  * Increment `staticData.failureCount += 1`.
  * If `staticData.failureCount >= 3` AND `staticData.breakerState === "CLOSED"`:
    * Set `staticData.breakerState = "OPEN"`.
    * Set `staticData.trippedAt = Date.now()`.
    * Trigger urgent SRE alert: `"CIRCUIT BREAKER TRIPPED TO OPEN: Primary Banking Gateway Outage Detected"`.

#### Phase 7: Exponential Backoff with Full Randomized Jitter
* **Retry Formula in Code Node:**
  * When `failureCount < 3`:
    $$\text{backoffMs} = \min\left(20000, 1000 \times 2^{\text{failureCount}}\right) + (\text{Math.random()} \times 1000)$$
  * Feed `backoffMs` into an n8n **Wait Node** before re-dispatching.

#### Phase 8: Dead Letter Queue (DLQ) Canonical Assembly
* **DLQ Payload Schema:**
  * When Secondary Gateway fails or Poison Pill is quarantined:
    ```json
    {
      "dlqIncidentId": "DLQ-INC-2026-X091",
      "transactionId": "TXN-884102",
      "merchantId": "MERCH-ALPHA",
      "timestampUtc": "2026-10-28T11:45:00.000Z",
      "circuitBreakerState": "OPEN",
      "primaryGatewayStatus": 503,
      "secondaryGatewayStatus": 500,
      "errorClassification": "DOWNSTREAM_CLUSTER_OUTAGE",
      "rawPayload": { ... },
      "stackTrace": "ETIMEDOUT: Connection dropped by peer",
      "remediationStatus": "PENDING_MANUAL_REPLAY"
    }
    ```
  * Append to Google Sheets **Incident DLQ Master** and dispatch P1 Slack escalation.

---

### 5. Synthetic Mock Payloads & Test Endpoints

#### Inbound Disburse Request (`POST /v1/disburse/execute`)
```json
{
  "transactionId": "TXN-FIN-99410",
  "merchantId": "MERCH-GLOBAL-881",
  "payoutAmount": 35000.00,
  "currency": "EUR",
  "iban": "DE89370400440532013000",
  "submittedAt": "2026-10-28T11:00:00Z"
}
```

---

### 6. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Normal Operation (Breaker CLOSED)** | Primary Gateway returns HTTP 200. | Disburses via Primary Gateway; `failureCount` remains 0; logs success to Master Ledger. |
| **TC-02** | **Poison Pill Non-Retry Isolation** | Inbound payload sent with corrupted IBAN; Primary returns HTTP 400. | Classified as `POISON_PILL`; zero retries executed; immediately quarantined to DLQ; does not trip breaker. |
| **TC-03** | **Breaker Trip to OPEN** | Primary Gateway returns HTTP 503 three consecutive times. | Third failure trips `breakerState = "OPEN"`; records `trippedAt`; triggers P1 SRE outage alert. |
| **TC-04** | **Fast-Bypass During OPEN State** | Execution arrives 10s after breaker tripped to OPEN. | Primary Gateway call is 100% bypassed (zero network calls); routes immediately to Secondary Gateway. |
| **TC-05** | **Canary Recovery in HALF-OPEN** | Execution arrives 35s after breaker tripped; Primary Gateway has recovered (HTTP 200). | State transitions to `HALF-OPEN`; canary call succeeds; breaker state resets to `CLOSED` and `failureCount = 0`. |

---

### 7. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is it critical for an OPEN circuit breaker to completely bypass the primary network call rather than attempting a quick ping?"*
  * **Expected Answer:** If the external banking cluster is down or suffering from CPU overload, thousands of concurrent requests attempting even "quick pings" create a distributed denial of service (DDoS) storm, preventing the downstream cluster from recovering. The OPEN state acts as a blast wall.
* **Question 2:** *"What distinguishes a Poison Pill error from a Transient Infrastructure failure in your error taxonomy?"*
  * **Expected Answer:** A transient failure (HTTP 429/503/ETIMEDOUT) is caused by temporary network or load issues and can recover upon retrying. A poison pill (HTTP 400 Bad Request, malformed syntax) is inherently defective; retrying it will always fail and needlessly consumes compute and rate-limit quotas.

