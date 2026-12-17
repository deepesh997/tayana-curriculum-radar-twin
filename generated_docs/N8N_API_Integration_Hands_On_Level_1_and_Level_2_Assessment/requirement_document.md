# Requirement Document: n8n Full-Stack API Integration Engineering
## Project: Cybersecurity SOAR & Automated Zero-Trust Threat Quarantine Mesh (SOAR-Mesh)
### Comprehensive Level 1 & Level 2 Practical Certification Assessment
### *Synthesizing API Knowledge Universe (Topics 1–11) & API Hands-On (Topics 1–10)*

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | **Requirement Document** | [GEC-Gateway Alternative Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_Requirement_and_Assessment_Specification.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Cybersecurity SOAR & Automated Zero-Trust Threat Quarantine Mesh (SOAR-Mesh) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Curriculum Scope** | **API Integration Knowledge Universe (Topics 1–11)** + **API Integration Hands On (Topics 1–10)** + **n8n L1 & L2** |
| **Project Code** | **N8N-API-SOAR-PRJ-02** |
| **Document Version** | **2.0 (Official Enterprise Assessment Specification)** |
| **Document Status** | Approved for Candidate Examination |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Timeboxed Build & Verification) |
| **Oral Defense Duration** | **15 Minutes** (Mandatory Live Architecture Defense with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this assessment is to evaluate an engineer's capability to architect, configure, program, test, and defend an enterprise-grade **Security Orchestration, Automation, and Response (SOAR)** platform on n8n. 

The candidate must demonstrate mastery across all 21 topics of the API Integration curriculum:
* Designing secure webhook listeners with cryptographic HMAC signature verification and replay prevention.
* Ingesting and querying disparate multi-protocol endpoints (GraphQL threat intelligence feeds, REST API microservices, and binary forensic PDF documents).
* Implementing complex data transformations, recursive JSON tree manipulation, and algorithmic cybersecurity scoring in JavaScript Code nodes.
* Pacing high-volume requests using RFC 5988 `Link` response header cursor pagination and adaptive token-bucket throttling.
* Managing OAuth2 client credentials lifecycles with stateful in-memory concurrency mutexes.
* Enforcing strict Human-in-the-Loop (HITL) authorization gates for destructive containment actions.
* Building resilient fault-tolerant systems using HTTP error taxonomy classification, hot secondary gateway failover, and Dead Letter Queue (DLQ) buffering.

#### 2.2 Learning Scope
* **In Scope:**
  * Asynchronous Webhook ingestion returning immediate HTTP `202 Accepted` status.
  * Node.js native cryptographic validation using `crypto.createHmac` and constant-time comparison via `crypto.timingSafeEqual`.
  * Bi-directional RFC 3339 timestamp drift window evaluation ($\le \pm 300\text{s}$).
  * Stateful in-memory deduplication caching using n8n's `$getWorkflowStaticData('global')`.
  * Multi-protocol querying: GraphQL `POST` requests with JSON variable bindings.
  * Native binary PDF text extraction via `Extract from File` with JavaScript regex tokenizers.
  * Algorithmic scoring: FIRST.org CVSS v3.1 mathematical equation, Damerau-Levenshtein typo-squatting string metric ($\ge 80\%$), and 32-bit unsigned bitwise CIDR subnet matching.
  * Full REST CRUD orchestration: `DELETE` (sessions), `PUT` (firewall blocks), `PATCH` (EDR isolation).
  * Traversal of RFC 5988 `Link` response headers with Base64 cursor decoding.
  * Adaptive token-bucket rate-limiting using `X-RateLimit-Reset` and `X-RateLimit-Remaining`.
  * Multi-stream composite key joins using n8n `Merge` node in Key Mode.
  * Concurrency mutex locking for OAuth2 token exchanges.
  * HTTP status code taxonomy: HTTP 400 (Poison Pill), 429 (Exponential Jittered Backoff), 503 (Secondary Hot Failover), and Dead Letter Queue persistence.
  * Authoritative PostgreSQL database design with foreign keys and unique constraints.
* **Out of Scope:**
  * Paid third-party cybersecurity cloud subscriptions (all APIs execute via local mock endpoints or Postman Mock Servers).
  * Kernel-level EDR driver programming.
  * Live hardware network firewall deployments.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this assessment, candidates must have:
* An active local or cloud n8n instance (v1.40+) with administrative privileges.
* An active PostgreSQL database (Docker, Supabase, Neon, or Railway) with network access from n8n.
* Postman Desktop installed with an active workspace for testing and collection export.
* Working knowledge of JavaScript (ES6+), Node.js `crypto` and `buffer` modules, and SQL DDL/DML.
* Thorough familiarity with HTTP protocols, status codes (2xx, 4xx, 5xx), headers, and JSON structures.

---

### 4. Business Requirements Document (BRD)

| BRD ID | Business Requirement | Business Rationale & Impact | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Zero Unauthenticated Ingestion | All alert webhooks must be cryptographically authenticated at the network edge to prevent alert forgery and denial-of-service floods. | Critical |
| **BRD-002** | Multi-Protocol Data Aggregation | SecOps teams cannot swivel between disparate portals; threat feeds (GraphQL), firewall rules (REST), and scan reports (PDF) must be unified into a single pane of glass. | High |
| **BRD-003** | Human-in-the-Loop Governance | Autonomous software must NEVER isolate mission-critical servers without human authorization to prevent self-inflicted business outages. | Critical |
| **BRD-004** | Rate-Limit & Quota Compliance | Workflows must adaptively pace API calls to avoid triggering upstream provider IP bans and throttling fees. | High |
| **BRD-005** | Auditability & Zero Silent Failure | Every containment action and failure must be persisted into a tamper-evident database ledger with complete error telemetry for compliance. | Critical |

---

### 5. Product Requirements Document (PRD)

| PRD ID | Product Feature | Technical Implementation | User Value | Priority |
| :--- | :--- | :--- | :--- | :--- |
| **PRD-001** | Asynchronous Webhook Shield | Webhook node set to `Respond Immediately` (HTTP 202) + HMAC validation. | Upstream SIEM caller threads are freed in $< 50\text{ms}$; forged packets are blocked. | High |
| **PRD-002** | GraphQL Threat Enrichment | HTTP Request node executing GraphQL POST with variable interpolation. | Enriches IP addresses with threat actor attribution and reputation scores. | High |
| **PRD-003** | Automated PDF Forensic Audit | Native `Extract from File (PDF)` node + RegEx table tokenizer. | Converts unstructured binary security audit PDFs into structured line items automatically. | High |
| **PRD-004** | Algorithmic Typo-Squatting Engine | Damerau-Levenshtein distance calculation in a JavaScript Code node. | Detects subtle phishing domain impersonations ($\ge 80\%$ similarity) without external AI costs. | High |
| **PRD-005** | Interactive SOC Commander HITL | Interactive Slack card or n8n Form trigger with Approve/Dismiss buttons. | Protects production infrastructure by requiring human sign-off on server quarantine. | Critical |
| **PRD-006** | Coordinated REST CRUD Containment | Chained HTTP Request nodes executing `DELETE`, `PUT`, and `PATCH`. | Executes complete host isolation across identity, network perimeter, and host EDR. | High |
| **PRD-007** | Header Cursor Pagination Loop | Loop parsing RFC 5988 `Link` headers and decoding Base64 cursors. | Ingests thousands of threat indicators without memory exhaustion or lost records. | High |
| **PRD-008** | Dead Letter Queue (DLQ) Buffer | Error taxonomy router persisting unhandled failures to PostgreSQL DLQ. | Guarantees zero dropped security incidents during external cloud provider brownouts. | Critical |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| Requirement ID | Module / Phase | Detailed Functional Requirement Specification | Priority |
| :--- | :--- | :--- | :--- |
| **FR-SOAR-001** | Ingestion | The Webhook node shall listen on `POST /v1/soar/alert-ingest` and return HTTP `202 Accepted` immediately with `{ status: "ACCEPTED", incidentId: "...", receivedAt: "..." }`. | High |
| **FR-SOAR-002** | Security Shield | The Code node shall compute the HMAC-SHA256 hash over the raw body using `SOAR_PERIMETER_SECRET_KEY_9988` and execute constant-time comparison via `crypto.timingSafeEqual`. | Critical |
| **FR-SOAR-003** | Replay Window | The system shall reject any inbound alert where `\|Date.now() - timestampMs\| > 300000` with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | High |
| **FR-SOAR-004** | Deduplication | The system shall compute a SHA-256 fingerprint (`incidentId + assetId + attackerIp`) and check `$getWorkflowStaticData('global')`; duplicate alerts within 1 hour shall be dropped. | High |
| **FR-SOAR-005** | GraphQL API | The system shall query the upstream GraphQL endpoint `POST /graphql` with `{ query, variables }` to fetch threat actor family and reputation score. | High |
| **FR-SOAR-006** | PDF Extraction | The system shall ingest binary vulnerability reports using `Extract from File (PDF)` and extract CVE items, port numbers, and CVSS scores via regular expressions. | High |
| **FR-SOAR-007** | Checksum Gate | The system shall verify that the highest extracted line-item CVSS score matches the stated `MAX_CRITICAL_CVSS` document header. | High |
| **FR-SOAR-008** | CVSS Algorithm | The JavaScript Code node shall calculate the official FIRST CVSS v3.1 mathematical equation: BaseScore = $\min(10.0, \text{Impact} + \text{Exploitability})$. | High |
| **FR-SOAR-009** | Typo-Squatting | The Code node shall implement the Damerau-Levenshtein distance algorithm (handling transpositions) and flag domains with $\ge 80\%$ similarity to corporate assets. | High |
| **FR-SOAR-010** | Bitwise CIDR | The Code node shall convert IPv4 strings to 32-bit unsigned integers and evaluate subnet masks to classify internal vs external threat origins. | High |
| **FR-SOAR-011** | Human Approval | If threat score $\ge 75$ or category is `C2_BEACON`, execution must halt and wait for SOC Commander authorization via Slack or n8n Form trigger. | Critical |
| **FR-SOAR-012** | REST CRUD Chain | Upon approval, the workflow shall execute `DELETE /v1/iam/sessions`, `PUT /v1/firewall/rules/blacklist`, and `PATCH /v1/edr/hosts/{assetId}`. | High |
| **FR-SOAR-013** | Header Pagination | The workflow shall loop through `GET /v2/threat-feed`, parsing the RFC 5988 `Link` response header and decoding Base64 cursor checkpoints. | High |
| **FR-SOAR-014** | Adaptive Pacing | The system shall dynamically calculate sleep intervals from `X-RateLimit-Reset` and `X-RateLimit-Remaining` to throttle an n8n Wait node. | High |
| **FR-SOAR-015** | Hot Failover & DLQ | If Primary Firewall API returns HTTP 503, failover to Secondary Gateway; if Secondary fails or HTTP 400 is received, buffer into PostgreSQL DLQ table. | Critical |

#### 6.2 Non-Functional Requirements

| NFR ID | Category | Metric & Non-Functional Specification | Verification Method |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Webhook ingestion acknowledgment (HTTP 202) must return within $\le 60\text{ ms}$. | Postman latency telemetry |
| **NFR-002** | Security | Zero plaintext API tokens, passwords, or secrets on canvas nodes; credentials must use `$env` or n8n credentials store. | Canvas inspection check |
| **NFR-003** | Resilience | 100% of failed API calls (HTTP 4xx/5xx) must be audited in PostgreSQL with full raw payload and stack trace. | Database DLQ audit |
| **NFR-004** | Concurrency | Shared SIEM OAuth2 token exchange must implement mutex locking to eliminate race conditions under load. | Concurrent execution test |
| **NFR-005** | Reliability | Loop constructs must enforce a strict circuit breaker of maximum 5 iterations to eliminate infinite loop risk. | Boundary condition test |

---

### 7. Technical Requirements

| TR ID | Technical Area | Implementation Specification |
| :--- | :--- | :--- |
| **TR-001** | Node.js Runtime | Execution requires Node.js v18+ runtime inside n8n to support `Buffer.from(..., 'base64url')` and `crypto.timingSafeEqual`. |
| **TR-002** | Database Driver | Uses PostgreSQL client connector supporting parameterized queries and JSONB storage types. |
| **TR-003** | GraphQL Specs | Queries must conform to official GraphQL over HTTP specifications (`POST` with JSON payload containing `query` and `variables`). |
| **TR-004** | Date Standard | All dates and timestamps across payloads, database records, and emails must adhere to **Luxon UTC ISO 8601** (`YYYY-MM-DDTHH:mm:ss.000Z`). |
| **TR-005** | Telephone Standard | Contact phone numbers must be sanitized into canonical international **`+E.164`** format. |

---

### 8. Stakeholders & Personas

| Persona | Role & Responsibilities | Key Need from This Automation |
| :--- | :--- | :--- |
| **SOC Commander** | Authorizes containment on production assets; reviews P1 alerts. | Clear, actionable HITL approval cards with CVSS telemetry and one-click quarantine controls. |
| **Security Analyst (Tier-1)** | Triages incoming alerts; verifies false positives. | Automatic enrichment of IP addresses, CVE audit extraction, and typo-squatting detection. |
| **Lead Evaluator (Deepesh Jain)** | Evaluates candidate architecture, code quality, and live execution. | Rigorous compliance with Zero-Tolerance Gates, verifiable live execution IDs, and articulate oral defense. |
| **Cloud Infrastructure Lead** | Manages server availability and corporate assets. | Safe containment that protects domain controllers from accidental automated outages. |

---

### 9. Architectural Flow & Mermaid Diagram

```mermaid
flowchart TD
    A[Trigger: SIEM Alert Webhook POST /v1/soar/alert-ingest] -->|Raw Request Body & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid / Mismatched| X1[HTTP 401 Unauthorized & Halt Flow]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window Check +/- 300s]
    
    C -->|Clock Drift > 300s| X2[HTTP 403 Forbidden: REPLAY_ATTACK & Drop]
    C -->|Fresh Timestamp| D[Phase 1: Return Immediate HTTP 202 Accepted]
    
    D --> E[Phase 2: In-Memory Static Idempotency Mutex Cache]
    E -->|Duplicate Alert Hash Exists| X3[Drop Duplicate & Record Replay Warning]
    E -->|Unique Alert| F[Phase 3: Upstream GraphQL Threat Intel Query]
    
    F -->|Threat Actor Metadata| G[Phase 4: Binary PDF Extraction of CVE Audit Scan]
    G -->|Extracted CVE Table| H[Phase 5: Algorithmic CVSS v3.1 & Typo-Squatting Code Node]
    
    H --> I[Phase 5: Bitwise CIDR Subnet Parser & On-Call Contact Hygiene]
    I -->|Calculated Threat Score >= 75| J{Phase 6: Threat Classification Matrix}
    
    J -->|Critical Active C2 Threat| K[Phase 7: Mandatory SOC Commander HITL Approval Gate]
    J -->|Medium Suspicious Anomaly| L[Phase 8: Paginated Threat Feed Harvester Loop]
    
    K -->|Commander Authorizes Isolation| M[Phase 9: Multi-Protocol REST Containment CRUD Calls]
    K -->|Commander Rejects False Positive| N[Log False Positive to Audit Table & Dismiss]
    
    M -->|POST: Revoke OAuth2 Token| M1[HTTP DELETE Revoke Compromised Session]
    M -->|PUT: Quarantine Firewall Rule| M2[HTTP PUT Block Malicious IP CIDR]
    M -->|PATCH: Isolate Endpoint| M3[HTTP PATCH Update Host EDR Quarantine Status]
    
    L --> O[Phase 10: Multi-Stream Composite Key Merge Node Triangulation]
    M1 --> O
    M2 --> O
    M3 --> O
    
    O --> P[Phase 10: Downstream Disbursal & Hot 503 Failover to Backup SOC]
    P -->|200 OK| Q[Persist Incident to PostgreSQL & Dispatch Executive Slack Notice]
    P -->|503 Failover Exhausted / 400 Poison Pill| R[Phase 10: Dead Letter Queue DLQ Buffering & Critical Escalation]
```

---

### 10. PostgreSQL Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Monitored Corporate Infrastructure Assets Table
CREATE TABLE enterprise_assets (
    asset_id VARCHAR(50) PRIMARY KEY,
    hostname VARCHAR(255) NOT NULL,
    ip_address VARCHAR(50) NOT NULL,
    mac_address VARCHAR(50) NOT NULL,
    asset_criticality VARCHAR(50) NOT NULL, -- TIER_1_MISSION_CRITICAL, TIER_2_PRODUCTION, TIER_3_DEV
    assigned_owner_email VARCHAR(255) NOT NULL,
    edr_agent_installed BOOLEAN DEFAULT TRUE,
    is_quarantined BOOLEAN DEFAULT FALSE
);

-- 2. Security Incidents Master Table
CREATE TABLE security_incidents (
    incident_id VARCHAR(100) PRIMARY KEY,
    asset_id VARCHAR(50) REFERENCES enterprise_assets(asset_id),
    threat_category VARCHAR(100) NOT NULL, -- C2_BEACON, PHISHING_TYPOSQUAT, RANSOMWARE_STAGING
    attacker_ip VARCHAR(50) NOT NULL,
    suspicious_domain VARCHAR(255),
    calculated_cvss_score NUMERIC(3, 1) NOT NULL,
    typosquat_similarity_pct NUMERIC(5, 2) DEFAULT 0.00,
    threat_severity VARCHAR(50) NOT NULL, -- P1_CRITICAL, P2_HIGH, P3_MEDIUM
    containment_status VARCHAR(50) DEFAULT 'PENDING_APPROVAL', -- PENDING_APPROVAL, CONTAINED, DISMISSED, FAILED_DLQ
    commander_approved_by VARCHAR(100),
    idempotency_hash VARCHAR(64) UNIQUE NOT NULL,
    n8n_execution_id VARCHAR(50) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Live Threat Intelligence Feed Cache
CREATE TABLE threat_intelligence_cache (
    indicator_ioc VARCHAR(255) PRIMARY KEY,
    indicator_type VARCHAR(50) NOT NULL, -- IP, DOMAIN, SHA256_HASH
    threat_actor_family VARCHAR(100) NOT NULL,
    reputation_score INT NOT NULL,
    page_cursor_checkpoint VARCHAR(100),
    last_synced_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Enterprise Security Dead Letter Queue (DLQ)
CREATE TABLE security_dead_letter_queue (
    dlq_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_id VARCHAR(100) NOT NULL,
    error_classification VARCHAR(100) NOT NULL, -- POISON_PILL_400, FIREWALL_TIMEOUT_503, DLQ_SECONDARY_EXHAUSTED
    primary_gateway_status INT,
    secondary_gateway_status INT,
    retry_attempts_count INT NOT NULL,
    raw_payload JSONB NOT NULL,
    stack_trace TEXT NOT NULL,
    escalation_priority VARCHAR(50) DEFAULT 'P1_CRITICAL',
    remediation_status VARCHAR(50) DEFAULT 'UNRESOLVED',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 5. SOC Operational Audit Telemetry
CREATE TABLE soc_audit_telemetry (
    audit_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    n8n_execution_id VARCHAR(50) NOT NULL,
    incident_id VARCHAR(100) NOT NULL,
    containment_action VARCHAR(100) NOT NULL, -- REVOKE_SESSION, BLOCK_IP, EDR_ISOLATE
    http_method VARCHAR(10) NOT NULL,
    http_status_code INT NOT NULL,
    latency_ms INT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 11. Multi-Protocol Contract Specifications

#### 11.1 Inbound SIEM Webhook Alert (`POST /v1/soar/alert-ingest`)
```json
{
  "incidentId": "INC-SEC-2026-X992",
  "assetId": "ASSET-PROD-DB-01",
  "threatCategory": "C2_BEACON",
  "attackerIp": "198.51.100.77",
  "suspiciousDomain": "c0mpany-portal.internal",
  "onCallEngineerPhone": "(555) 882-9912",
  "onCallEngineerEmail": "soc-lead@enterprise-defense.com",
  "submittedAt": "2026-10-31T12:00:00Z"
}
```

#### 11.2 Mandatory HTTP Headers
```http
Content-Type: application/json
x-soc-timestamp: 1793448000000
x-soc-signature-sha256: 7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a
```
*(Pre-shared HMAC Secret: `SOAR_PERIMETER_SECRET_KEY_9988`).*

#### 11.3 Upstream GraphQL Threat Query (`POST /graphql`)
* **Headers:** `Content-Type: application/json`, `Authorization: Bearer <TOKEN>`
* **Payload:**
  ```json
  {
    "query": "query GetThreatMetadata($ioc: String!) { threatIntel(ioc: $ioc) { actorFamily cveReferences reputationScore maliciousActivityType } }",
    "variables": { "ioc": "198.51.100.77" }
  }
  ```

#### 11.4 Synthetic Forensic Vulnerability PDF Content (For `Extract from File (PDF)`)
```text
======================================================================
               CYBER DEFENSE FORENSIC AUDIT REPORT
======================================================================
Report ID   : REP-SEC-88301
Asset ID    : ASSET-PROD-DB-01
Audit Date  : 31/10/2026
MAX_CRITICAL_CVSS: 9.8

ITEMIZED CVE VULNERABILITIES DETECTED:
CVE-2026-4418 | Port: 443 | Stated CVSS: 9.8 | Status: EXPLOITABLE_REMOTE_CODE_EXECUTION
CVE-2026-9921 | Port:  22 | Stated CVSS: 7.4 | Status: WEAK_CREDENTIAL_BRUTE_FORCE
----------------------------------------------------------------------
SYSTEM INTEGRITY COMPROMISED: TRUE
RECOMMENDED ACTION: IMMEDIATE HOST NETWORK ISOLATION
======================================================================
```

#### 11.5 Paginated Threat Feed Headers (RFC 5988)
* **Page 1 Headers:**
  ```http
  HTTP/1.1 200 OK
  Content-Type: application/json
  Link: <https://api.threatintel.internal/v2/threat-feed?cursor=ZXhwX3BhZ2UyX3NlY2NoZWNrcG9pbnQ=>; rel="next"
  X-RateLimit-Limit: 60
  X-RateLimit-Remaining: 6
  X-RateLimit-Reset: 1793448060
  ```

---

### 12. Algorithmic Logic & "Hidden Engineering Elements"

The assessment intentionally tests practical engineering competencies that go beyond basic tutorials:

```javascript
// 1. Timing-Safe HMAC Verification (Code Node)
const crypto = require('crypto');
const secret = 'SOAR_PERIMETER_SECRET_KEY_9988';
const computed = crypto.createHmac('sha256', secret).update(rawBody).digest('hex');
const compBuf = Buffer.from(computed, 'utf8');
const headBuf = Buffer.from(headerSignature, 'utf8');

if (compBuf.length !== headBuf.length || !crypto.timingSafeEqual(compBuf, headBuf)) {
  throw new Error('UNAUTHORIZED_HMAC_SIGNATURE_MISMATCH');
}

// 2. Damerau-Levenshtein String Metric (Accounting for Transpositions)
function damerauLevenshtein(a, b) {
  const d = [];
  for (let i = 0; i <= a.length; i++) {
    d[i] = [i];
  }
  for (let j = 0; j <= b.length; j++) {
    d[0][j] = j;
  }
  for (let i = 1; i <= a.length; i++) {
    for (let j = 1; j <= b.length; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) {
        d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); // Transposition
      }
    }
  }
  return d[a.length][b.length];
}

// 3. Bitwise 32-Bit CIDR Subnet Parser
function ipToLong(ip) {
  return ip.split('.').reduce((acc, octet) => ((acc << 8) + parseInt(octet, 10)) >>> 0, 0);
}
function isIpInSubnet(ip, subnet, maskBits) {
  const mask = (-1 << (32 - maskBits)) >>> 0;
  return (ipToLong(ip) & mask) === (ipToLong(subnet) & mask);
}
```

---

### 13. Assumptions & Constraints

* **ASM-001 (Mock Endpoints):** Upstream GraphQL and REST containment endpoints run on mock HTTP servers ([DummyJSON](https://dummyjson.com/c/custom-response) or Postman Mock Server).
* **ASM-002 (Single-Tenant SOC):** The initial implementation operates on a single enterprise tenant context.
* **CON-001 (Zero External Costs):** Zero paid cloud APIs or paid OCR software can be required from the candidate.
* **CON-002 (Deterministic Execution):** All algorithms must run deterministically in JavaScript Code nodes without relying on non-deterministic external LLMs for mathematical or cryptographic validation.

---

### 14. Test Verification Matrix (7 Mandatory Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-001** | **Happy Path P1 Incident Containment** | Valid HMAC, fresh timestamp, valid PDF, C2 alert, commander approves. | Immediate HTTP 202 returned; GraphQL queried; PDF parsed; CVSS = 9.8 calculated; Typo-squatting > 80% detected; Slack HITL card triggered; commander authorizes; DELETE/PUT/PATCH executed; DB updated. | Live Execution ID, PostgreSQL `security_incidents` row, and Slack card screenshot. |
| **TC-002** | **Timing-Safe Cryptographic Forgery** | Inbound payload sent with corrupted or tampered `x-soc-signature-sha256` header. | `crypto.timingSafeEqual` detects signature mismatch; execution aborts with HTTP 401 Unauthorized; zero downstream network calls. | Live Execution ID showing early termination at Phase 1. |
| **TC-003** | **Bi-Directional Replay Window Violation** | Valid signature, but `x-soc-timestamp` is 10 minutes in the past (`now - 600,000ms`). | Drift > 300,000ms detected; execution halts immediately with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing time delta calculation and rejection. |
| **TC-004** | **In-Memory Duplicate Deduplication** | Identical incident payload dispatched twice within 20 seconds. | First request processes normally; second request is caught by `$getWorkflowStaticData` fingerprint cache; logs `DUPLICATE_REPLAY_IGNORED` and drops. | Execution proof of second run terminating at Phase 2. |
| **TC-05** | **False Positive Commander Dismissal** | SOC Commander clicks `[DISMISS FALSE POSITIVE]` on HITL card. | Containment CRUD calls bypassed; status marked `DISMISSED` in PostgreSQL; incident archived without service disruption. | PostgreSQL `security_incidents` row showing status `DISMISSED`. |
| **TC-06** | **Downstream 503 Hot Failover** | Primary SOC Firewall API returns HTTP 503 Service Unavailable. | Continue on Fail catches 503; switches seamlessly to Secondary Backup SOC Gateway; containment succeeds; logs failover event. | Execution canvas showing secondary branch activation. |
| **TC-07** | **Poison Pill 400 Non-Retry DLQ** | Inbound containment payload contains invalid IP syntax; firewall returns HTTP 400. | Classified as `POISON_PILL_400`; zero retries executed; immediately quarantined to PostgreSQL `security_dead_letter_queue`; alerts Slack. | PostgreSQL `security_dead_letter_queue` row showing `POISON_PILL_400`. |

---

### 15. Zero-Tolerance Quality Gates & Evaluator Defense Protocol

#### 🛑 Zero-Tolerance Gates (Immediate Failure: 0 / 100)
1. **Gate 1: Exposed Plaintext Secrets:** Storing raw API tokens or credentials inside Code nodes or canvas fields.
2. **Gate 2: Silent Flow Failures:** Unhandled network drops or API errors crashing without recording an audit event.
3. **Gate 3: Fabricated Execution Evidence:** Mock run summaries without verifiable live n8n execution IDs matching database timestamps.
4. **Gate 4: Unbounded Infinite Looping:** Implementing pagination loops without deterministic exit conditions.
5. **Gate 5: Timing-Vulnerable Cryptographic Bypass:** Using naive `===` string comparison or bypassing HMAC verification.

#### 🕵️ Evaluator's Viva Questions (Deepesh Jain)
* *"Explain why `crypto.timingSafeEqual` is mandatory for webhook signatures rather than `===`."*
* *"How does the Damerau-Levenshtein transposition check differ from standard Levenshtein distance when detecting typo-squatting?"*
* *"Why must an HTTP 400 Bad Request be classified as a non-retryable Poison Pill while an HTTP 503 triggers hot failover?"*

