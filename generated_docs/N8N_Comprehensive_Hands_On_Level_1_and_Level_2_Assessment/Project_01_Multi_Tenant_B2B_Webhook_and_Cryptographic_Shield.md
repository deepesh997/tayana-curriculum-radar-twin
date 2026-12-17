# Requirement Document: n8n Full-Stack Automation Engineering
## Project 01: Multi-Tenant B2B Webhook Ingestion & Cryptographic Data Shield Gateway
### Cumulative Hands-On Assessment (Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | **Project 01: Cryptographic Data Shield** | [Project 02: Logistics Manifest](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_02_Unstructured_Logistics_PDF_Manifest_and_Fuzzy_Reconciliation.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 01: Multi-Tenant B2B Webhook Ingestion & Cryptographic Data Shield Gateway |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CUMULATIVE-PRJ-01** |
| **Industry Domain** | Enterprise B2B FinTech & Cryptographic Data Protection |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs. Uses local n8n instance, Node.js runtime crypto, and free mock responders. |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
A global enterprise payments aggregator receives real-time transaction notifications from multi-tenant merchant partners across the globe. The engineering operations team faces severe vulnerabilities:
1. **Payload Forgery & Eavesdropping:** Transaction payloads transmitted over public networks are targeted by tampering and spoofing. Upstream partners require cryptographic HMAC authentication, but basic API keys do not guarantee body immutability.
2. **Encrypted PII Compliance:** To adhere to global privacy mandates (GDPR / PCI-DSS), sensitive cardholder and bank account fields (`cardholderName`, `accountNumber`, `taxId`) are transmitted inside an encrypted payload block (`ciphertext`, `iv`, `authTag`) using AES-256-GCM. Unsanitized or unhandled decryption crashes standard integration flows.
3. **Replay Inundation:** Malicious actors capturing intercepted legitimate payloads attempt replay attacks hours later to re-trigger disbursement webhooks.

#### 2.2 The Automation Solution
Candidates must build a high-performance, fault-tolerant **Multi-Tenant B2B Webhook Ingestion & Cryptographic Data Shield Gateway** in n8n synthesizing:
* **Level 1 Foundations:** Webhook trigger, Edit Fields data normalization, IF/Switch routing, HTTP Request dispatch, Google Sheets/Database audit ledger persistence, and failure alerts.
* **Level 2 Architecture:** Asynchronous HTTP 202 acknowledgment, custom regex tokenizers, Luxon UTC ISO 8601 timestamps, error taxonomy classification, and Dead Letter Queue (DLQ) exception buffering.
* **Enterprise Security Constraints:** Dual cryptographic validation (HMAC-SHA256 signature verification over raw request body + AES-256-GCM symmetric decryption of PII blocks using Node.js `crypto` in an n8n Code node), paired with bidirectional RFC 3339 timestamp drift window checking.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook POST /v1/gateway/tenant-ingest] -->|Raw Payload & Headers| B[Phase 1: Header & Signature Inspection]
    B -->|Check x-signature-sha256 & x-request-timestamp| C{Valid HMAC & Fresh Window?}
    C -->|Invalid Signature or Drift > 300s| X1[HTTP 401 / 403 Response & Terminate Flow]
    C -->|Valid| D[Phase 1: Return Immediate HTTP 202 Accepted]
    
    D --> E[Phase 2: AES-256-GCM PII Decryption Engine Code Node]
    E -->|Decryption Succeeded| F[Phase 3: Sanitize Bank & PII Data with Masking]
    E -->|Decryption Tag Auth Mismatch| X2[Quarantine to Compromised Payload Store]
    
    F --> G[Phase 4: Check Idempotency Hash in Global Static Storage]
    G -->|Duplicate Transaction| X3[Drop Flow & Log Replay Warning]
    G -->|Unique Hash| H{Phase 5: Multi-Tenant Tier Switch Routing}
    
    H -->|Tenant Tier: ENTERPRISE_VIP| I1[Route: Real-Time Instant Clearing API]
    H -->|Tenant Tier: STANDARD_SMB| I2[Route: Batch Queuing Store]
    H -->|Tenant Tier: UNKNOWN| I3[Route: Compliance Manual Review]
    
    I1 --> J[Phase 6: Downstream Disburse Call Continue on Fail]
    J -->|200 Success| K[Update Master Audit Ledger Sheet & Email Merchant Summary]
    J -->|Failure / Timeout| L[Phase 7: Dead Letter Queue DLQ Alert Dispatch]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Webhook Intake, Cryptographic HMAC-SHA256 & Clock Drift Firewall
* **Trigger:** n8n Webhook node (`POST /v1/gateway/tenant-ingest`). Response Mode: `Respond Immediately` with HTTP 202: `{"status": "ACCEPTED", "ingestId": "{{ $json.transactionId }}", "timestamp": "{{ $now.toISO() }}"}`.
* **Header Contract:**
  * `x-signature-sha256`: Hex-encoded HMAC-SHA256 digest of the raw inbound JSON string using Tenant Shared Secret: `TENANT_SECRET_KEY_B2B_88`.
  * `x-request-timestamp`: Milliseconds epoch or RFC 3339 string.
* **Cryptographic Code Node:**
  * Must extract raw request body. Compute `crypto.createHmac('sha256', 'TENANT_SECRET_KEY_B2B_88').update(rawBody).digest('hex')`.
  * Reject execution if signature does not match incoming header.
  * Enforce replay window: Verify that `Math.abs(Date.now() - timestampMs) <= 300,000` (5 minutes). If exceeded, reject immediately.

#### Phase 2: AES-256-GCM Symmetric PII Decryption Engine
* **Enterprise Security Requirement:**
  * The inbound payload contains an encrypted object `encryptedPii`:
    ```json
    {
      "algorithm": "aes-256-gcm",
      "iv": "a1b2c3d4e5f60718293a4b5c",
      "authTag": "8f9a2b3c4d5e6f708192a3b4c5d6e7f8",
      "ciphertext": "6d8e2091c532..."
    }
    ```
  * In a JavaScript **Code Node**, use Node.js `crypto` module to decrypt the PII block using Master Key: `0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef` (32-byte hex key).
  * Decrypt using `crypto.createDecipheriv('aes-256-gcm', keyBuffer, ivBuffer).setAuthTag(authTagBuffer).update(ciphertextBuffer, 'hex', 'utf8')`.
  * If the authentication tag fails verification (tampered ciphertext), catch the exception, set `fraudStatus: "AUTH_TAG_TAMPERED"`, and route to Quarantine.

#### Phase 3: Data Sanitization, Masking & Normalization
* **Normalization Logic:**
  * Format phone number to `+E.164` format.
  * Mask sensitive bank account number: reveal only the last 4 digits (e.g., `ACCT-XXXXXXXX4091`).
  * Normalize timestamps using Luxon to strict UTC ISO 8601 (`DateTime.now().setZone('UTC').toISO()`).

#### Phase 4: In-Memory Static State Idempotency
* **Deduplication Check:**
  * Form hash: `SHA256(tenantId + transactionId + grossAmount)`.
  * Query `$getWorkflowStaticData('global')`. If present within the last 1,800 seconds, flag as duplicate and stop execution.

#### Phase 5: Multi-Tenant Switch Routing & SLA Assignment
* **Switch Node Routing:**
  * Branch by `tenantTier`:
    * Output 0: `ENTERPRISE_VIP` → Calculate SLA: `+1 Hour` Luxon UTC.
    * Output 1: `STANDARD_SMB` → Calculate SLA: `+8 Hours` Luxon UTC.
    * Output 2: Default Fallback → Calculate SLA: `+24 Hours` Luxon UTC.

#### Phase 6: Downstream API Dispatch & Continue on Fail
* **HTTP Request Node:**
  * Dispatch settlement to Banking Disbursal endpoint. Configure `Continue on Fail: true`.
  * Inspect response: On HTTP 200, update Google Sheets Master Ledger and dispatch confirmation email.

#### Phase 7: Dead Letter Queue (DLQ) & Escalation
* **DLQ Engine:**
  * If downstream call fails (HTTP 4xx/5xx), structure a Dead Letter Queue payload including error status, stack trace, and raw payload.
  * Append to DLQ tab in Google Sheets / Database and send an immediate incident escalation alert.

---

### 5. Synthetic Mock Payloads & Schemas

#### Inbound Webhook Test Payload (`POST /v1/gateway/tenant-ingest`)
```json
{
  "transactionId": "TXN-B2B-998810",
  "tenantId": "TENANT-ACME-CORP",
  "tenantTier": "ENTERPRISE_VIP",
  "contactPhone": "(555) 774-2918",
  "contactEmail": "billing@acmecorp.com",
  "grossAmount": 48500.00,
  "currency": "USD",
  "submittedAt": "2026-10-28T11:00:00Z",
  "encryptedPii": {
    "algorithm": "aes-256-gcm",
    "iv": "e0d3f8a91b2c3d4e5f607182",
    "authTag": "5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d",
    "ciphertext": "3f9821a0d3b4e6c98129e41b2c4d9a"
  }
}
```

#### Mandatory Headers
```http
Content-Type: application/json
x-request-timestamp: 1793185200000
x-signature-sha256: d84f882193bcae5210992c4b9e118928374a9812dfa83912ecbf49129038beef
```

---

### 6. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path VIP Decryption** | Valid HMAC signature, valid AES-256-GCM ciphertext, fresh timestamp. | HTTP 202 returned; PII decrypted & masked; hash logged; VIP SLA (+1h) assigned; disburse succeeds; Sheet & email dispatched. |
| **TC-02** | **Signature Tampering** | Corrupted `x-signature-sha256` header. | Signature check fails in Code node; flow halts with HTTP 401; zero downstream actions. |
| **TC-03** | **Replay Timestamp Exceeded** | `x-request-timestamp` set to 10 minutes in past. | Drift > 300,000ms detected; execution halts immediately; logs `REPLAY_WINDOW_VIOLATION`. |
| **TC-04** | **Tampered AES Auth Tag** | Modifying 1 byte of `authTag` in payload. | AES-256-GCM decryption throws authentication tag error; caught in Code node; routes to Compromised Quarantine. |
| **TC-05** | **Downstream Banking Outage** | Mock banking endpoint returns HTTP 503. | Continue on Fail catches 503; payload transformed into DLQ schema; written to DLQ Sheet and alerts triggered. |

---

### 7. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why did we use AES-256-GCM rather than standard AES-256-CBC for the PII block?"*
  * **Expected Answer:** GCM (Galois/Counter Mode) provides authenticated encryption. It produces an `authTag` ensuring both confidentiality and message integrity. CBC only provides confidentiality and is vulnerable to padding oracle attacks unless paired with a separate HMAC.
* **Question 2:** *"What happens in your Code node if the incoming raw JSON string has spaces or tabs stripped by an intermediary proxy before the HMAC check?"*
  * **Expected Answer:** The HMAC will fail because HMAC-SHA256 is byte-sensitive. That is why enterprise webhooks require computing HMAC on the exact raw body received by the HTTP server before any JSON parsing.

