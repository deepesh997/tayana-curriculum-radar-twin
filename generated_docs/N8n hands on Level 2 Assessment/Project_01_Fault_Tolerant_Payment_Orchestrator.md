# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 01: Fault-Tolerant Payment & Asynchronous Ingestion Orchestrator (Topic 1)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/README.md) | **Project 01: Payment Orchestrator** | [Project 02: PDF Extractor](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_02_Intelligent_Document_and_PDF_Invoice_Extractor.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Fault-Tolerant Payment & Asynchronous Ingestion Orchestrator |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 1: Production Workflow Planning & Design Patterns** |
| **Project Code** | **N8N-L2-PRJ-01** |
| **Level / Complexity** | Intermediate (Fintech Ingestion, Idempotency & Retries) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **2.0 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Fintech payment gateways (such as Stripe and Adyen) process thousands of concurrent payment authorization webhooks. During flash sale spikes, network latency causes upstream payment providers to retry timed-out webhook deliveries. Without asynchronous ingestion and cryptographic idempotency checks, payment systems process duplicate payouts and charges, creating critical financial reconciliation errors.

#### 2.2 The Automation Goal
Build an enterprise-grade asynchronous payment ingestion and settlement orchestrator in n8n strictly using **Topic 1** competencies:
1. **Immediate Ingestion (HTTP 202):** Configure the Webhook node in `Respond Immediately` mode with HTTP status `202 Accepted` to free upstream caller threads.
2. **Cryptographic Idempotency Check:** Compute a SHA-256 fingerprint hash of `transactionId + merchantId + amount` using JavaScript crypto in a Code node. Check against in-memory workflow cache (`$getWorkflowStaticData('global')`). Duplicate hashes are safely dropped with an audit log.
3. **Resilient Downstream Dispatch:** Dispatch charges to the mock core banking API using the `HTTP Request` node with an exponential backoff retry policy (3 retries, initial delay 2000ms, backoff factor 2.0).

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Webhook Trigger: POST /v1/payments/settle] -->|Immediate HTTP 202 Accepted| B[Code Node: Ingestion & SHA-256 Idempotency Engine]
    B --> C{IF Node: Is Duplicate Transaction?}
    C -->|Duplicate Detected| D[Code Node: Drop Duplicate & Record Replay Warning]
    C -->|Unique Transaction| E[Code Node: Update State Cache with Hash & Timestamp]
    E --> F[HTTP Request: Dispatch Charge to Mock Billing API]
    F -->|Exponential Retries 3x on 5xx/Timeout| G{IF Node: Succeeded?}
    G -->|200 OK| H[Code Node: Format Settlement Success Ledger]
    G -->|Failed after Retries| I[Code Node: Dispatch Emergency Operator Alert Payload]
```

---

### 4. Input Schema & Free Mock Endpoints

#### Inbound Webhook Payload (`POST /v1/payments/settle`)
```json
{
  "transactionId": "TXN-998812",
  "merchantId": "MERCH-4091",
  "amount": 1450.50,
  "currency": "USD",
  "customerEmail": "finance@enterprise-corp.com",
  "timestamp": "2026-10-24T12:00:00Z"
}
```

#### Mock API Configuration
* **Target Endpoint:** Use [DummyJSON Custom Response](https://dummyjson.com/custom-response) or `https://httpstat.us/200` (and `https://httpstat.us/503` for testing retry backoff).

---

### 5. Detailed Functional Requirements (FR)

* **FR-PAY-101 (Immediate HTTP 202 Ingestion):** Configure n8n Webhook node (`POST /v1/payments/settle`) with `Response Mode: When Last Node Finishes` disabled, returning `202 Accepted` immediately upon payload arrival.
* **FR-PAY-102 (SHA-256 Idempotency Filtering):**
  * Generate a SHA-256 hash using Node.js `crypto.createHash('sha256').update(txnId + merchantId + amount).digest('hex')`.
  * Store processed hashes in `$getWorkflowStaticData('global')`.
  * If a matching hash is received within 3600 seconds, branch to duplicate handling without re-calling the billing API.
* **FR-PAY-103 (Input Field Validation):** Ensure `amount > 0` and `customerEmail` contains `@` and `.`. Flag invalid payloads with HTTP 400 rejection metadata.
* **FR-PAY-104 (Resilient HTTP Request with Exponential Backoff):**
  * Enable **Retry on Fail** on the billing HTTP Request node.
  * Max Tries: `3`, Wait Between Tries: `2000` ms, Backoff: `Exponential`.
* **FR-PAY-105 (Standard Audit Output):** Output a normalized JSON ledger with `transactionId`, `idempotencyHash`, `settlementStatus`, and `executionId: {{ $execution.id }}`.

---

### 6. Test Verification Matrix

* **TC-001 (Happy Path Unique Settlement):** Dispatch unique payload. Verify immediate HTTP 202 return, successful API billing dispatch, and state cache update.
* **TC-002 (Duplicate Transaction Replay Attack / Retry):** Dispatch the exact same payload within 10 seconds. Verify second execution detects duplicate hash and safely drops flow without re-charging.
* **TC-003 (Downstream 503 Transient Outage):** Configure mock API to return HTTP 503. Verify n8n executes all 3 exponential retries before routing to failure audit.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] No hardcoded API keys on canvas (Gate 1 Compliance).
- [ ] Idempotency cache handles concurrent payloads safely.
- [ ] Live n8n execution IDs shown during defense with **Deepesh Jain**.
