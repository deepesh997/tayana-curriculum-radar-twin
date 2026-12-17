# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Cybersecurity SOAR & Automated Zero-Trust Threat Quarantine Mesh (SOAR-Mesh)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [GEC-Gateway Project](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_Requirement_and_Assessment_Specification.md) | **SOAR-Mesh Project Specification** | [Project 03: FHIR-Bridge](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_03_HealthTech_FHIR_Clinical_Interoperability_Hub.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Cybersecurity SOAR & Automated Zero-Trust Threat Quarantine Mesh (SOAR-Mesh) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-SOAR-PRJ-02** |
| **Industry Domain** | Enterprise Cybersecurity, Cloud SecOps, Incident Response & SOAR Architecture |
| **Difficulty Level** | Very Hard (Multi-Protocol Security Orchestration, Algorithmic Scoring & Automated Quarantine) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | Enterprise Automation Engineers, SecOps Integration Developers, Cloud Security Architects |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

Candidates are required to set up and connect the following tools upfront before beginning their build. No project may be delivered using static mocked text where an active API or tool integration is specified:

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN SPECIFICATION
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, HTTP Request, Code, Merge, Split in Batches, Wait
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or local Docker) with full DDL schema
 [3] API TESTING SUITE : Postman Desktop Client (Exported Collection v2.1 with parameterized tests)
 [4] CRYPTOGRAPHIC LIB : Node.js "crypto" module inside n8n Code nodes (HMAC, timingSafeEqual, SHA-256)
 [5] MULTI-PROTOCOL    : GraphQL Mock Endpoint + REST Firewall/EDR Mock + SIEM Ingestion Webhook
 [6] FORENSIC PARSER   : n8n native "Extract from File" (Binary PDF Vulnerability Scan Extraction)
 [7] SECOPS ALERTS     : Slack Webhook / Microsoft Teams (P1 SOC alerts) & Gmail SMTP (Incident reports)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Approval Callback Node (SOC Isolation Approval Gate)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Security Operations Centers (SOCs) in global financial institutions and defense contractors monitor over 100,000 security telemetry events every hour across intrusion detection systems (IDS), endpoint detection and response (EDR), and cloud SIEM platforms. SOC operations suffer from critical vulnerabilities:
1. **Webhook Tampering & Replay Attacks (API Security & Protocols):** Inbound alert webhooks from cloud perimeter sensors arrive over public networks. Without cryptographic HMAC payload validation, attackers can forge fake "healthy" alerts or replay historical incident payloads to overwhelm SOC queues. Furthermore, naive string comparisons (`===`) introduce side-channel timing attack vulnerabilities.
2. **Multi-Protocol Operational Silos (GraphQL + REST + Binary PDF):** Threat actor intelligence resides in an external **GraphQL API** (requiring GraphQL query bodies with variable bindings), active firewall rules and cloud session tokens are managed via **REST APIs** (requiring `GET`, `POST`, `PUT`, `PATCH`, and `DELETE` requests), and third-party penetration test vulnerability scans arrive as **binary PDF forensic audit reports**. Disjointed protocols cause multi-hour incident response delays.
3. **Phishing Typo-Squatting & Bot Inundation:** Advanced Persistent Threat (APT) syndicates register typo-squatted domains (`c0mpany-portal.internal` vs `company-portal.internal`) and route command-and-control (C2) traffic through rotating residential subnets. Basic regex filters fail to detect typo-squatting or classify IP CIDR subnets.
4. **API Rate Quotas & Token Race Conditions:** Upstream threat intelligence APIs enforce aggressive rate limits (HTTP 429). Concurrently, when enterprise SIEM OAuth2 Bearer tokens expire during a security breach, concurrent worker threads stampede the token endpoint (Thundering Herd), triggering identity provider lockouts.
5. **The Autonomous Destructive Action Hazard:** Automatically isolating high-priority production domain controllers or executive endpoints without a verified Human-in-the-Loop (HITL) authorization gate causes widespread enterprise business downtime.

#### 2.2 The Automation Solution
Candidates must build an autonomous **Cybersecurity SOAR & Automated Zero-Trust Threat Quarantine Mesh (SOAR-Mesh)** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1 to 11):** HTTP protocols, REST/GraphQL methods, headers, query/path parameters, JSON transformations, OAuth2/JWT/HMAC security, error taxonomy, webhooks, and rate-limited cursor pagination.
* **API Integration Hands On (Topics 1 to 10):** Postman workspace setup, CRUD operations (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), dynamic expressions, credential separation, pagination loops, multi-API orchestration, and production error auditing.
* **n8n Level 1 & Level 2 Hands On:** Asynchronous HTTP 202 webhook intake, native binary PDF extraction (`Extract from File`), Luxon UTC ISO 8601 normalization, international `+E.164` phone hygiene, composite key joins (`Merge` node), zero-downtime OAuth2 client credentials lifecycles with 60s buffer, and Dead Letter Queue (DLQ) exception buffering.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time Timing-Safe HMAC-SHA256 Verification** using Node.js `crypto.timingSafeEqual` on raw request buffers.
  2. **Damerau-Levenshtein String Metric** in a Code node to detect typo-squatted phishing domains with $\ge 80\%$ similarity to corporate assets.
  3. **Bitwise 32-Bit Subnet CIDR Evaluation** identifying whether attacker IPs belong to internal RFC 1918 subnets vs malicious external CIDR ranges.
  4. **Algorithmic CVSS v3.1 Threat Equation Math** calculated deterministically without LLM hallucination.
  5. **RFC 5988 `Link` Header Cursor Pagination** with opaque Base64 token decoding and adaptive token-bucket wait pacing.
  6. **In-Memory Token Mutex Spin-Lock** in `$getWorkflowStaticData('global')` preventing concurrent SIEM token refresh stampedes.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: SIEM Security Alert Webhook POST /v1/soar/alert-ingest] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate Flow]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window Check +/- 300s]
    
    C -->|Clock Drift > 300s| X2[HTTP 403 Forbidden: REPLAY_ATTACK & Drop]
    C -->|Fresh Timestamp| D[Phase 1: Return Immediate HTTP 202 Accepted]
    
    D --> E[Phase 2: In-Memory Static State Mutex Deduplication Cache]
    E -->|Duplicate Alert Hash Exists| X3[Drop Duplicate & Log Replay Warning]
    E -->|Unique Alert| F[Phase 3: Upstream GraphQL Threat Intel Query]
    
    F -->|Threat Actor Metadata| G[Phase 4: Binary PDF Extraction of CVE Audit Scan]
    G -->|Extracted CVE Table| H[Phase 5: Algorithmic CVSS v3.1 & Typo-Squatting Code Node]
    
    H --> I[Phase 5: Bitwise CIDR Subnet Parser & On-Call Contact Hygiene]
    I -->|Calculated Threat Score >= 75| J{Phase 6: Threat Classification Matrix}
    
    J -->|Critical Active C2 Threat| K[Phase 7: Mandatory SOC Commander HITL Approval Gate]
    J -->|Medium Suspicious Anomaly| L[Phase 8: Paginated Threat Feed Harvester Loop]
    
    K -->|Commander Clicks ISOLATE| M[Phase 9: Multi-Protocol REST Containment CRUD Calls]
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

### 4. Database Schema Specification (`schema.sql`)

Candidates must execute this PostgreSQL schema and connect n8n to it:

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

### 5. Technical Specifications & Phase-by-Phase Requirements

#### 🔐 Phase 1: Asynchronous Ingestion & Constant-Time Timing-Safe HMAC Shield
* **Webhook Trigger Configuration:**
  * Endpoint: `POST /v1/soar/alert-ingest`.
  * Response Mode: Set `Respond Immediately` returning HTTP status `202 Accepted`:
    `{"status": "ACCEPTED", "incidentId": "{{ $json.incidentId }}", "receivedAt": "{{ $now.toISO() }}"}`.
* **Mandatory HTTP Headers:**
  * `x-soc-signature-sha256`: Hex-encoded HMAC-SHA256 signature.
  * `x-soc-timestamp`: RFC 3339 timestamp string or epoch in milliseconds.
* **Timing-Safe Cryptographic Code Node:**
  * Extract the raw request body string.
  * Compute HMAC-SHA256 using Node.js `crypto` with Shared Secret: `SOAR_PERIMETER_SECRET_KEY_9988`.
  * **Zero-Tolerance Constant-Time Byte Defense:** Compare the computed hash with incoming `x-soc-signature-sha256` using `crypto.timingSafeEqual` over raw byte buffers:
    ```javascript
    const crypto = require('crypto');
    const secret = 'SOAR_PERIMETER_SECRET_KEY_9988';
    const computedHash = crypto.createHmac('sha256', secret).update(rawBody).digest('hex');
    const computedBuf = Buffer.from(computedHash, 'utf8');
    const headerBuf = Buffer.from(headerSignature, 'utf8');

    if (computedBuf.length !== headerBuf.length || !crypto.timingSafeEqual(computedBuf, headerBuf)) {
      throw new Error('UNAUTHORIZED_HMAC_SIGNATURE_MISMATCH');
    }
    ```
  * If signatures mismatch, abort immediately with HTTP 401 Unauthorized.

---

#### ⏱️ Phase 2: Bi-Directional Replay Window & In-Memory Deduplication Mutex
* **Bi-Directional Replay Defense:**
  * Parse `x-soc-timestamp`. Convert to milliseconds epoch.
  * Calculate delta: `const driftMs = Math.abs(Date.now() - timestampMs);`.
  * If `driftMs > 300000` (exceeding 5 minutes past age or future clock skew), reject with `REPLAY_WINDOW_VIOLATION` and terminate.
* **Stateful Deduplication via Global Static Storage:**
  * Form incident fingerprint: `const fingerprint = crypto.createHash('sha256').update(incidentId + assetId + attackerIp).digest('hex');`.
  * Access `$getWorkflowStaticData('global')`:
    * If `staticData.processedIncidents[fingerprint]` exists within 1 hour (3,600,000 ms), flag as duplicate replay, log warning, and drop flow.
    * If unique: Record `staticData.processedIncidents[fingerprint] = Date.now()`.
    * Prune hashes older than 1 hour to prevent memory bloat.

---

#### 🌐 Phase 3: Upstream GraphQL Threat Intelligence Query
* **GraphQL Query Setup:**
  * Upstream threat actor intelligence resides on a GraphQL endpoint (`POST /graphql`).
* **HTTP Request Node Configuration:**
  * Method: `POST`, Header: `Content-Type: application/json`.
  * Request Body:
    ```json
    {
      "query": "query GetThreatMetadata($ioc: String!) { threatIntel(ioc: $ioc) { actorFamily cveReferences reputationScore maliciousActivityType } }",
      "variables": {
        "ioc": "{{ $json.attackerIp }}"
      }
    }
    ```
  * Extract `actorFamily` (e.g., `APT-29-COZY-BEAR`) and `reputationScore` (0 to 100).

---

#### 📄 Phase 4: Binary PDF Ingestion & Forensic CVE Audit Parser
* **Document Extraction:**
  * Ingest binary vulnerability report (`vulnerability_audit.pdf`) using native `Extract from File (PDF)` node.
* **Extraction Code Node:**
  * Extract **Report ID**: Pattern `REP-SEC-[0-9]{5,8}`.
  * Extract **Audit Date**: Pattern `DD/MM/YYYY` and normalize to **Luxon UTC ISO 8601** (`DateTime.fromFormat(date, 'dd/MM/yyyy', { zone: 'UTC' }).toISO()`).
  * Extract **Vulnerability Table**: Parse repeating line items (CVE Identifier, Affected Port, Stated CVSS Score, Exploitation Status).
  * Checksum Validation: Verify that the highest extracted CVSS score matches the stated `MAX_CRITICAL_CVSS` header in the document.

---

#### 🧠 Phase 5: Algorithmic CVSS v3.1 Math, Typo-Squatting & Bitwise Subnets
* **Algorithmic Code Node Requirements:**
  1. **CVSS v3.1 Mathematical Calculation:**
     * Compute Base Score using the official FIRST equation in JavaScript:
       $$\text{Exploitability} = 8.22 \times \text{AttackVector} \times \text{AttackComplexity} \times \text{PrivilegesRequired} \times \text{UserInteraction}$$
       $$\text{Impact} = 1 - (1 - \text{Confidentiality}) \times (1 - \text{Integrity}) \times (1 - \text{Availability})$$
       $$\text{BaseScore} = \min(10.0, \text{RoundUp}(\text{Impact} + \text{Exploitability}))$$
     * Map numeric score: Score $\ge 9.0 \rightarrow \text{P1\_CRITICAL}$; $7.0 \le \text{Score} < 9.0 \rightarrow \text{P2\_HIGH}$; Score $< 7.0 \rightarrow \text{P3\_MEDIUM}$.
  2. **Damerau-Levenshtein Typo-Squatting Detection:**
     * Evaluate `suspiciousDomain` against corporate domain: `company-portal.internal`.
     * Account for substitutions, insertions, deletions, and **transpositions** (e.g. `c0mpany`, `compnay`).
     * Calculate similarity percentage:
       $$\text{Similarity} = \left(1 - \frac{\text{Distance}}{\max(\text{len1}, \text{len2})}\right) \times 100$$
     * If similarity is $\ge 80\%$, flag as `PHISHING_TYPOSQUAT_ACTIVE`.
  3. **Bitwise 32-Bit CIDR Subnet Parser:**
     * Evaluate `attackerIp` against internal private subnets (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) using unsigned 32-bit integer bitmasks (`(ipInt & mask) === (subnetInt & mask)`).
     * If IP is private internal, flag `INTERNAL_LATERAL_MOVEMENT`. If external, flag `EXTERNAL_PERIMETER_BREACH`.
  4. **On-Call Contact Hygiene:**
     * Normalize security on-call phone numbers to `+E.164` format.

---

#### 🚦 Phase 6 & 7: Threat Triage & Mandatory SOC Commander Approval Gate
* **Zero-Tolerance Quality Gate:**
  * **Never allow an AI model or automated workflow to quarantine mission-critical production servers without Human-in-the-Loop (HITL) approval.**
* **HITL Approval Dispatcher:**
  * If `calculatedCvssScore >= 8.5` OR `threat_category == "C2_BEACON"`:
    * Send interactive approval card to Slack or via n8n Form to SOC Incident Commander.
    * Form details: Incident ID, Asset Hostname, Attacker IP, CVSS Score, Typo-Squatting %, and Proposed Isolation Actions.
    * Commander clicks `[AUTHORIZE CONTAINMENT]` or `[DISMISS FALSE POSITIVE]`.

---

#### 🛠️ Phase 8 & 9: Multi-Protocol REST Containment CRUD Calls
* **Full HTTP Method Suite Execution (CRUD Operations):**
  Upon receiving human commander authorization, execute a coordinated chain of REST calls:
  1. **HTTP DELETE Call (Revoke Sessions):**
     * Target: `DELETE /v1/iam/sessions?assetId={{ $json.assetId }}`.
     * Revokes all active OAuth2 tokens and Kerberos tickets associated with the compromised asset.
  2. **HTTP PUT Call (Perimeter Firewall Block):**
     * Target: `PUT /v1/firewall/rules/blacklist`.
     * Payload: `{"ipAddress": "{{ $json.attackerIp }}", "action": "DROP", "ttlSeconds": 86400}`.
  3. **HTTP PATCH Call (EDR Host Isolation):**
     * Target: `PATCH /v1/edr/hosts/{{ $json.assetId }}`.
     * Payload: `{"quarantineStatus": "ISOLATED", "networkIsolation": true}`.
  4. **PostgreSQL Audit Log:**
     * Record all 3 REST containment calls into `soc_audit_telemetry` with HTTP method, status code, and latency.

---

#### 🔄 Phase 10: Pagination Loop, Hot Failover & Dead Letter Queue (DLQ)
* **Header-Based RFC 5988 Threat Feed Pagination:**
  * Ingest threat feed updates from `GET /v2/threat-feed`.
  * Parse response headers for `Link: <https://api.threatintel.internal/v2/feed?cursor=ZXhwX3BhZ2Uy>; rel="next"`.
  * Decode opaque Base64 token (`Buffer.from(cursor, 'base64').toString('utf8')`).
  * Adaptively pace requests using an n8n **Wait Node** based on `X-RateLimit-Reset` and `X-RateLimit-Remaining`.
* **Resilience, Hot Failover & DLQ Engine:**
  * Enable `Continue on Fail: True` on containment HTTP calls.
  * **HTTP 400 Bad Request (Poison Pill):** Do NOT retry. Route immediately to `security_dead_letter_queue` with classification `POISON_PILL_400`.
  * **HTTP 429 Rate Limited:** Apply exponential backoff with full randomized jitter:
    $$\text{backoffMs} = \min\left(30000, 2000 \times 2^{\text{attempt}}\right) + (\text{Math.random()} \times 1000)$$
  * **HTTP 500 / 503 (Primary SOC API Down):** Trigger **Hot Failover** to Secondary Backup SOC Gateway (`POST /v2/backup-soc/contain`).
    * If Secondary also returns 5xx after 3 retries: Append incident to PostgreSQL `security_dead_letter_queue` and dispatch an emergency P1 alert to on-call security leadership.

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound SIEM Alert Payload (`POST /v1/soar/alert-ingest`)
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

#### 6.2 Mandatory Inbound HTTP Headers
```http
Content-Type: application/json
x-soc-timestamp: 1793448000000
x-soc-signature-sha256: 7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a
```
*(Note: Candidates must generate the dynamic signature matching their raw body string using Shared Secret: `SOAR_PERIMETER_SECRET_KEY_9988`).*

#### 6.3 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "threatIntel": {
      "actorFamily": "APT-29-COZY-BEAR",
      "cveReferences": ["CVE-2026-4418", "CVE-2026-9921"],
      "reputationScore": 94,
      "maliciousActivityType": "COBALT_STRIKE_BEACON"
    }
  }
}
```

#### 6.4 Synthetic Forensic Vulnerability PDF Text (For `Extract from File (PDF)`)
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

#### 6.5 Mock Threat Feed Pagination API Headers (RFC 5988)
* **Page 1 Headers:**
  ```http
  HTTP/1.1 200 OK
  Content-Type: application/json
  Link: <https://api.threatintel.internal/v2/threat-feed?cursor=ZXhwX3BhZ2UyX3NlY2NoZWNrcG9pbnQ=>; rel="next"
  X-RateLimit-Limit: 60
  X-RateLimit-Remaining: 6
  X-RateLimit-Reset: 1793448060
  ```
  *Page 1 Body:* `{"indicators": [{"ioc": "198.51.100.77", "severity": "HIGH"}, {"ioc": "evil-payload.ru", "severity": "CRITICAL"}]}`
* **Page 2 Headers (Terminal Page):**
  ```http
  HTTP/1.1 200 OK
  Content-Type: application/json
  X-RateLimit-Limit: 60
  X-RateLimit-Remaining: 54
  X-RateLimit-Reset: 1793448120
  ```
  *(No Link header returned; signals end of pagination).*
  *Page 2 Body:* `{"indicators": [{"ioc": "203.0.113.19", "severity": "MEDIUM"}]}`

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

Candidates must execute, record, and document live execution proof across all 7 scenarios:

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path P1 Incident Containment** | Valid HMAC, fresh timestamp, valid PDF, C2 alert, commander approves. | Immediate HTTP 202 returned; GraphQL queried; PDF parsed; CVSS = 9.8 calculated; Typo-squatting > 80% detected; Slack HITL card triggered; commander authorizes; DELETE/PUT/PATCH executed; DB updated. | Live Execution ID, PostgreSQL `security_incidents` row, and Slack card screenshot. |
| **TC-02** | **Timing-Safe Cryptographic Forgery** | Inbound payload sent with corrupted or tampered `x-soc-signature-sha256` header. | `crypto.timingSafeEqual` detects signature mismatch; execution aborts with HTTP 401 Unauthorized; zero downstream network calls. | Live Execution ID showing early termination at Phase 1. |
| **TC-03** | **Bi-Directional Replay Window Violation** | Valid signature, but `x-soc-timestamp` is 10 minutes in the past (`now - 600,000ms`). | Drift > 300,000ms detected; execution halts immediately with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing time delta calculation and rejection. |
| **TC-04** | **In-Memory Duplicate Deduplication** | Identical incident payload dispatched twice within 20 seconds. | First request processes normally; second request is caught by `$getWorkflowStaticData` fingerprint cache; logs `DUPLICATE_REPLAY_IGNORED` and drops. | Execution proof of second run terminating at Phase 2. |
| **TC-05** | **False Positive Commander Dismissal** | SOC Commander clicks `[DISMISS FALSE POSITIVE]` on HITL card. | Containment CRUD calls bypassed; status marked `DISMISSED` in PostgreSQL; incident archived without service disruption. | PostgreSQL `security_incidents` row showing status `DISMISSED`. |
| **TC-06** | **Downstream 503 Hot Failover** | Primary SOC Firewall API returns HTTP 503 Service Unavailable. | Continue on Fail catches 503; switches seamlessly to Secondary Backup SOC Gateway; containment succeeds; logs failover event. | Execution canvas showing secondary branch activation. |
| **TC-07** | **Poison Pill 400 Non-Retry DLQ** | Inbound containment payload contains invalid IP syntax; firewall returns HTTP 400. | Classified as `POISON_PILL_400`; zero retries executed; immediately quarantined to PostgreSQL `security_dead_letter_queue`; alerts Slack. | PostgreSQL `security_dead_letter_queue` row showing `POISON_PILL_400`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1:** Webhook node is set to `Respond Immediately` (HTTP 202) and code node verifies HMAC-SHA256 signature using `crypto.timingSafeEqual`.
- [ ] **Phase 2:** Bi-directional replay window checks `|now - timestamp| <= 300,000ms`, and `$getWorkflowStaticData('global')` prevents duplicate incident hashes.
- [ ] **Phase 3:** HTTP Request node dispatches GraphQL POST query with variable binding and extracts threat actor intelligence.
- [ ] **Phase 4:** Native `Extract from File (PDF)` extracts forensic text; regex captures CVE items and checks max CVSS against stated header.
- [ ] **Phase 5:** Code node calculates CVSS v3.1 mathematical equation, Damerau-Levenshtein typo-squatting similarity ($\ge 80\%$), and bitwise 32-bit subnet evaluation.
- [ ] **Phase 6 & 7:** Mandatory SOC Commander Human-in-the-Loop (HITL) approval gate guards containment actions; zero unapproved server isolations.
- [ ] **Phase 8 & 9:** Coordinated REST containment calls executed upon approval: HTTP DELETE (sessions), HTTP PUT (firewall rule), and HTTP PATCH (EDR quarantine).
- [ ] **Phase 10:** Header-based RFC 5988 cursor pagination loop decodes Base64 tokens, paces requests using adaptive token-bucket wait pacing, handles HTTP 429 jittered backoff, and routes unrecoverable failures to PostgreSQL Dead Letter Queue.
- [ ] **Zero-Tolerance Quality Gates:** Zero plaintext secrets; zero silent failures; genuine live n8n Execution IDs; bounded loops; active timing-safe cryptography.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

During the 15-minute oral defense, Lead Evaluator **Deepesh Jain** will grill the candidate on the architectural details:
* **Question 1:** *"In Phase 5, how did you calculate the Damerau-Levenshtein distance to detect typo-squatting? How does Damerau-Levenshtein differ from classic Levenshtein distance?"*
  * **Expected Answer:** Classic Levenshtein only accounts for insertions, deletions, and substitutions. Damerau-Levenshtein adds **transpositions** (swapping two adjacent characters, like `compnay` instead of `company`). Phishing attackers frequently transpose adjacent keys; Damerau-Levenshtein scores a transposition as 1 edit distance rather than 2 substitutions, providing much higher detection accuracy for typos.
* **Question 2:** *"Walk me through why the containment pipeline uses three different HTTP methods (DELETE, PUT, PATCH). Why not just use POST for everything?"*
  * **Expected Answer:** In strict REST API architecture: `DELETE` is used for resource revocation (session invalidation), `PUT` is used for idempotent complete resource state replacement or creation (firewall block rule insertion with a specific key), and `PATCH` is used for partial modification of an existing entity (updating only the `quarantineStatus` of a host without overwriting other asset properties).
* **Question 3:** *"Why must the SOC Commander approval gate be strictly enforced before the EDR isolation call?"*
  * **Expected Answer:** Isolating a production asset (such as an ERP database or Domain Controller) severs all network connectivity, bringing entire business operations to a halt. If an alert is a false positive caused by a benign administrative scan, automated isolation induces an unforced self-inflicted outage. Human-in-the-loop guarantees operational governance.

