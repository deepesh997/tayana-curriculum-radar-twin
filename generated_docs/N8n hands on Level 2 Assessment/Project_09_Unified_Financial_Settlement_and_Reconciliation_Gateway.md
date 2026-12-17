# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 09: Global Cross-Border Merchant Settlement & Reconciliation Gateway (Midterm Capstone: Topics 1–8)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/README.md) | [Project 08: Failure Monitor](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_08_Resilient_API_Failure_Monitor_and_DLQ_Engine.md) | **Project 09: Capstone Gateway**

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Global Cross-Border Merchant Settlement & Reconciliation Gateway |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Scope** | **Midterm Capstone Synthesis (Topics 1 to 8 Cumulative)** |
| **Project Code** | **N8N-L2-PRJ-09** |
| **Level / Complexity** | Expert / Midterm Capstone (Full-Stack Distributed Workflow Architecture) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **3.5 Hours** (Time-Boxed Comprehensive Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Cross-border e-commerce clearinghouses process millions of dollars daily in merchant settlements across multiple continents and currencies. Settlement engineering teams face cascading operational failures when transactions arrive:
1. **Financial Replay Risks (Topic 1 & 3):** Upstream retry storms create double payouts due to lack of SHA-256 idempotency checking.
2. **Unstructured Deductions (Topic 2):** Warehouse fee deductions and customs clearance invoices arrive as binary PDF receipts, requiring tedious manual data entry.
3. **Dirty Contact Profiles (Topic 3):** Merchant notification channels fail due to unstandardized telephone numbers and disposable domain registrations.
4. **Unsegmented VIP Routing (Topic 4):** Tier-1 high-volume merchant settlements are bottlenecked in standard payout queues, causing SLA breaches.
5. **Quota Violations & Token Outages (Topic 5 & 7):** Exchange rate APIs crash under unthrottled batch loops or expired OAuth2 tokens.
6. **Silent Outages (Topic 8):** Downstream banking gateway timeouts crash workflows without audit trails or Dead Letter Queue (DLQ) alerts.

#### 2.2 The Automation Solution
Candidates must build an end-to-end, production-hardened **Global Cross-Border Merchant Settlement & Reconciliation Gateway** in n8n synthesizing all capabilities acquired across **Topics 1 through 8**:
* **Topic 1:** Webhook intake returning HTTP 202 Accepted with SHA-256 idempotency hash verification.
* **Topic 2:** Binary PDF extraction parsing itemized deductions and normalizing dates to Luxon UTC ISO 8601.
* **Topic 3:** Telephone sanitization to `+E.164`, RFC email validation, and disposable domain quarantine.
* **Topic 4:** Multi-branch `Switch` routing between `VIP_INSTANT` and `STANDARD_BATCH` with Luxon SLA deadlines.
* **Topic 5:** Paginated foreign exchange (FX) rates harvesting with `Split in Batches` and `Wait` node throttling.
* **Topic 6:** Multi-stream `Merge` node joining merchant CRM data, FX rates, and PDF deductions by composite key `merchantId`.
* **Topic 7:** Zero-downtime OAuth2 Client Credentials token lifecycle with a proactive 60-second expiration buffer.
* **Topic 8:** Error taxonomy classification, secondary banking failover, and Dead Letter Queue (DLQ) exception buffering.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook POST /v1/clearinghouse/settle] -->|Immediate HTTP 202| B[Topic 1: SHA-256 Idempotency Check]
    B -->|Unique Transaction| C[Topic 3: Clean Phone to +E.164 & Check Disposable Domain]
    B -->|Duplicate Token| D[Drop Flow & Log Replay Warning]
    
    C -->|Clean Profile| E{Topic 4: Switch Node Route by Tier}
    C -->|Fraud / Disposable| F[Quarantine Holding Store]
    
    E -->|VIP Instant| G[Topic 2: Extract & Parse Binary PDF Deductions]
    E -->|Standard Batch| H[Topic 5: Paginated FX Harvester Loop with Wait Pacing]
    
    G --> I[Topic 6: Merge CRM Data + FX Rates + PDF Deductions by 'merchantId']
    H --> I
    
    I --> J[Topic 7: Inspect OAuth2 Token Cache with 60s Safety Buffer]
    J --> K[HTTP Request: Dispatch Payout with Bearer Token Continue on Fail]
    
    K -->|200 OK| L[Output: Formatted Settlement Success Ledger]
    K -->|503 Server Down| M[Topic 8: Hot Failover to Secondary Banking Gateway]
    M -->|Secondary Failed| N[Topic 8: Construct Dead Letter Queue DLQ Alert Payload]
```

---

### 4. Input Schema & Free Mock Assets

#### Inbound Settlement Request (`POST /v1/clearinghouse/settle`)
```json
{
  "settlementId": "SETTLE-99881",
  "merchantId": "MERCH-4091",
  "merchantName": "Tokyo Electronics Corp",
  "accountTier": "VIP_PLATINUM",
  "contactPhone": "(555) 019-2834",
  "contactEmail": "settlements@tokyo-elec.com",
  "grossAmount": 25000.00,
  "currency": "USD",
  "targetCurrency": "EUR",
  "submittedAt": "2026-10-24T12:00:00Z"
}
```

#### Itemized PDF Deductions Text
```text
CROSS-BORDER CLEARINGHOUSE DEDUCTIONS
Merchant ID: MERCH-4091
Date: 24/10/2026
- Currency Conversion Fee: 125.00
- Customs Port Clearance: 250.00
- Anti-Money Laundering Compliance Levy: 75.00
Total Deductions: 450.00
Net Payout Approved: 24550.00
```

---

### 5. Detailed Functional Requirements (FR)

* **FR-CAP-901 (Ingestion & Idempotency):**
  * Webhook returns HTTP 202 immediately.
  * SHA-256 fingerprint: `hash(settlementId + merchantId + grossAmount)`. Cache in static data for 1 hour.
* **FR-CAP-902 (Data Hygiene & Quarantine):**
  * Sanitize phone to canonical `+E.164`. Validate email; block disposable domains.
* **FR-CAP-903 (IDP PDF Deductions Extraction):**
  * Extract deductions and net payout amount using regex; convert date to UTC ISO 8601 via Luxon.
* **FR-CAP-904 (Paginated FX Harvester & Throttler):**
  * Retrieve exchange rate with 1.5s throttling delay to simulate quota compliance.
* **FR-CAP-905 (Multi-Stream Merge):**
  * Join CRM metadata, FX rate, and PDF deductions using composite key `merchantId`.
* **FR-CAP-906 (OAuth2 Vault & Resilient Dispatch):**
  * Verify token validity (> 60s remaining). If expired, fetch fresh token.
  * Dispatch settlement with Bearer token. If primary fails with 503, execute secondary failover. If secondary fails, construct DLQ payload.

---

### 6. Test Verification Matrix

* **TC-001 (Happy Path VIP End-to-End Run):** Process complete VIP settlement with valid PDF deductions. Verify HTTP 202, phone sanitization, PDF parsing, OAuth2 token reuse, and successful settlement ledger output.
* **TC-002 (Duplicate Replay Suppression):** Re-submit identical payload within 60 seconds. Verify workflow terminates at Step 1 idempotency filter.
* **TC-003 (Downstream Outage & Secondary Failover):** Configure primary mock API to return 503. Verify hot failover to secondary gateway succeeds.
* **TC-004 (Catastrophic Outage DLQ Audit):** Configure both gateways to fail. Verify workflow constructs full DLQ error trace with execution metadata and dispatches operator notification without unhandled crashes.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] Strictly utilizes competencies from Topics 1 through 8 (Zero external DB or AI Agent prerequisites).
- [ ] No hardcoded secrets on canvas (Gate 1 Compliance).
- [ ] No silent workflow crashes (Gate 2 Compliance).
- [ ] Verifiable execution IDs and audit outputs presented during oral defense with **Deepesh Jain**.
