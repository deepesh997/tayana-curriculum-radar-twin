# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 08: Resilient API Failure Monitor, Circuit Breaker & Dead Letter Queue (DLQ) (Topic 8)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Project 07: OAuth2 Vault](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_07_Enterprise_OAuth2_Token_Lifecycle_Manager.md) | **Project 08: API Failure Monitor** | [Project 09: Midterm Capstone](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_09_Unified_Financial_Settlement_and_Reconciliation_Gateway.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Resilient API Failure Monitor, Circuit Breaker & Dead Letter Queue (DLQ) |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 8: Detecting API Failures & Reliable Error Management** |
| **Project Code** | **N8N-L2-PRJ-08** |
| **Level / Complexity** | Advanced (Site Reliability Engineering & DLQ Architecture) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **2.0 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Production automation pipelines encounter unpredictable external infrastructure failures: cloud gateways throw `HTTP 503 Service Unavailable`, third-party APIs enforce `HTTP 429 Rate Limits`, and invalid client payloads trigger `HTTP 400 Bad Request`. When workflows lack error taxonomy handling, a single failing HTTP request crashes the entire execution silently (Zero-Tolerance Gate 2), dropping transactions and leaving engineers unaware of production failures.

#### 2.2 The Automation Goal
Build an enterprise API failure monitor, hot failover circuit breaker, and Dead Letter Queue (DLQ) engine in n8n strictly using **Topic 8** competencies:
1. **Node-Level Isolation:** Configure `Continue on Fail` on outbound HTTP calls to trap exceptions without terminating the execution thread.
2. **HTTP Status Code Taxonomy Classifier:** Author a Code node that inspects the HTTP response code and categorizes errors:
   - `400 / 422`: Permanent client data validation error (no retry; quarantine payload).
   - `429`: Transient rate limit (parse `Retry-After` header and execute dynamic backoff).
   - `502 / 503`: Downstream server outage (trigger hot failover to secondary backup API gateway).
3. **Dead Letter Queue (DLQ) Buffering:** When retries and secondary gateways are exhausted, construct a standardized DLQ payload containing the execution ID, failing node name, timestamp, original payload, and stack trace.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Outbound Transaction Dispatch] --> B[HTTP Request: Primary Banking API Gateway]
    B --> C{Code Node: Inspect HTTP Status & Errors Continue on Fail}
    C -->|200 / 201 OK| D[Code Node: Settlement Success Ledger]
    C -->|429 Rate Limit| E[Wait Node: Dynamic Backoff based on Retry-After Header]
    E --> B
    C -->|502 / 503 Server Down| F[HTTP Request: Hot Failover to Secondary Backup Gateway]
    F -->|Secondary Succeeded| G[Code Node: Log Hot Failover Recovery]
    F -->|Secondary Also Failed| H[Code Node: Construct DLQ Exception Object]
    C -->|400 / 404 / Fatal Error| H
    H --> I[HTTP Request / Email: Dispatch to Dead Letter Queue DLQ Alerting]
```

---

### 4. Input Schema & Free Mock Test URLs

* **Primary Success URL:** `https://dummyjson.com/http/200`
* **Rate Limit (429) Simulation:** `https://dummyjson.com/http/429` (or `https://httpstat.us/429`)
* **Outage (503) Simulation:** `https://dummyjson.com/http/503` (or `https://httpstat.us/503`)
* **Secondary Backup Gateway:** `https://dummyjson.com/http/200`

---

### 5. Detailed Functional Requirements (FR)

* **FR-ERR-801 (Continue on Fail Activation):** Enable `Continue on Fail: Using Error Output` or inspect `$json.error` on primary HTTP Request node.
* **FR-ERR-802 (Taxonomy Classification Engine):**
  * Check `statusCode = $json.error ? $json.error.statusCode : 200`.
  * Classify: `200-299` $\to$ `SUCCESS`, `429` $\to$ `RATE_LIMITED`, `500-504` $\to$ `SERVER_DOWN`, `400-499` $\to$ `CLIENT_ERROR`.
* **FR-ERR-803 (Hot Secondary Gateway Failover):**
  * If `SERVER_DOWN`, conditionally branch to secondary HTTP Request node pointing to backup gateway URL.
* **FR-ERR-804 (Dead Letter Queue DLQ Structuring):**
  * If all recovery attempts fail, format DLQ JSON:
    ```json
    {
      "executionId": "{{ $execution.id }}",
      "failingNode": "HTTP_PrimaryGateway",
      "statusCode": 503,
      "errorMessage": "Service Unavailable",
      "failedPayload": "{{ $json.originalPayload }}",
      "timestamp": "{{ $now.toISO() }}"
    }
    ```
* **FR-ERR-805 (Zero Silent Failure Guarantee):** DLQ payload must be forwarded to an alerting webhook or logged to persistent output (Gate 2 Compliance).

---

### 6. Test Verification Matrix

* **TC-001 (Happy Path Primary Gateway):** Call returns 200 OK. Verify workflow finishes without entering error or DLQ branches.
* **TC-002 (Primary 503 Outage with Secondary Recovery):** Primary returns 503; secondary backup returns 200. Verify secondary failover executes seamlessly and logs `FAILOVER_SUCCESS`.
* **TC-003 (Total Outage DLQ Dispatch):** Both primary and secondary return 503. Verify DLQ payload is constructed with execution metadata and alert is dispatched.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] No unhandled crashes on canvas (Gate 2 Compliance).
- [ ] Error taxonomy cleanly distinguishes transient (5xx/429) from fatal (4xx) errors.
- [ ] Live execution demonstration presented to **Deepesh Jain**.
