# Requirement Document: n8n Full-Stack Automation Engineering
## Project 07: Zero-Downtime OAuth2 Token Mutex & Signed JWT Lifecycle Orchestrator
### Cumulative Hands-On Assessment (Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 06: Customer 360](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_06_Enterprise_Customer_360_and_Ragged_Tree_Normalizer.md) | **Project 07: OAuth2 Token Mutex & JWT Lifecycle** | [Project 08: Incident Remediation](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_08_Autonomous_Incident_Remediation_and_Circuit_Breaker_Engine.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 07: Zero-Downtime OAuth2 Token Mutex & Signed JWT Lifecycle Orchestrator |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CUMULATIVE-PRJ-07** |
| **Industry Domain** | Open Banking, Financial Identity & High-Concurrency Infrastructure |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs. Uses local n8n instance, Node.js runtime crypto, and mock auth servers. |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
An Open Banking API gateway manages payment transfers across regulated European and UK banking rails. The engineering infrastructure experiences chronic token outages:
1. **The Thundering Herd Stampede:** During peak flash-sales, dozens of concurrent webhook executions fire simultaneously. When the shared OAuth2 Bearer token expires, all concurrent executions simultaneously fire `POST /oauth/v2/token` refresh requests. The banking identity server detects a suspicious brute-force spike, revokes the client ID, and locks out the clearinghouse.
2. **RFC 7523 Signed JWT Client Assertions:** Regulated Open Banking APIs prohibit plaintext `client_secret` strings. Clients must authenticate using an ephemeral, cryptographically signed JSON Web Token (JWT) assertion (`urn:ietf:params:oauth:client-assertion-type:jwt-bearer`).
3. **Mid-Flight Token Expiration:** Long-running batch disbursement workflows initiate with a valid token, but the token expires halfway through processing, causing downstream payouts to fail with HTTP 401 Unauthorized.

#### 2.2 The Automation Solution
Candidates must build a **Zero-Downtime OAuth2 Token Mutex & Signed JWT Lifecycle Orchestrator** in n8n synthesizing:
* **Level 1 Foundations:** Scheduled/Webhook trigger, Set/Edit Fields normalization, HTTP Request node with Bearer authentication, Google Sheets token audit log, and Slack incident alerts.
* **Level 2 Architecture:** Proactive 60-second expiration buffer, Luxon UTC timestamps, error taxonomy classification, and Dead Letter Queue (DLQ) exception buffering.
* **Concurrency Mutex Locking & Cryptographic JWT Assembly:**
  * In a custom JavaScript **Code Node**, implement an in-memory **Token Mutex Lock** using `$getWorkflowStaticData('global')` to eliminate the thundering herd problem.
  * Programmatically assemble an **RFC 7523 Signed JWT Client Assertion** using Node.js `crypto` (`Base64URL(Header) + "." + Base64URL(Claims) + "." + HMAC-SHA256 Signature`).
  * Ensure zero race-condition re-authentications and seamless atomic token caching.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: High-Concurrency Webhook POST /v1/bank/transfer] -->|Inbound Transfer Payload| B[Phase 1: Inspect Global Token Cache $getWorkflowStaticData]
    
    B --> C{Is Cached Token Valid with >= 60s Safety Buffer?}
    C -->|Yes: Cache Hit| D[Inject Bearer Token into Context]
    
    C -->|No: Cache Miss or Expired| E{Is Mutex Lock Active? staticData.isRefreshing}
    E -->|Yes: Refresh In Progress| F[Phase 2: Mutex Wait Spin-Lock Wait 1.5s & Re-Check]
    F --> B
    
    E -->|No: Lock Available| G[Phase 3: Acquire Mutex Lock staticData.isRefreshing = true]
    G --> H[Phase 4: Assemble RFC 7523 Signed JWT Client Assertion Code Node]
    
    H -->|Signed JWT String| I[Phase 5: HTTP Request POST /oauth/v2/token with client_assertion]
    I -->|HTTP 200: New Access Token| J[Phase 6: Update staticData.token & Release Mutex Lock]
    I -->|HTTP 400/500: Auth Failure| K[Phase 6: Release Mutex Lock & Route to DLQ]
    
    J --> D
    D --> L[Phase 7: HTTP Request Dispatch Bank Transfer Continue on Fail]
    
    L -->|200 OK| M[Phase 8: Write Audit Entry to Google Sheets & Return Success]
    L -->|401 Unauthorized Race Edge Case| N[Force Invalidate Token Cache & Retry Once]
    L -->|500 Server Error| O[Phase 9: Route to DLQ & Send P1 On-Call Alert]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Proactive Token Cache Inspection
* **Static Storage Structure:**
  * Access `$getWorkflowStaticData('global')`:
    * `staticData.accessToken`: String containing Bearer token.
    * `staticData.tokenExpiresAt`: Milliseconds epoch.
    * `staticData.isRefreshing`: Boolean mutex flag.
    * `staticData.refreshStartedAt`: Milliseconds epoch.
* **Proactive Expiration Math:**
  * Calculate `const now = Date.now();`.
  * Validate: `staticData.accessToken && (staticData.tokenExpiresAt - 60000 > now)`.
  * If valid, bypass token exchange entirely.

#### Phase 2 & 3: The Mutex Lock Engine (Thundering Herd Prevention)
* **Concurrency Locking in Code Node:**
  * If token is expired or missing:
    * Check if `staticData.isRefreshing === true`.
    * If `now - staticData.refreshStartedAt < 8000` (within 8-second refresh timeout window), another concurrent worker is actively fetching a fresh token.
    * Route execution to a short **Wait Node (1.5 seconds)**, then loop back to Phase 1 to read the newly acquired token.
  * If lock is free:
    * Immediately set `staticData.isRefreshing = true; staticData.refreshStartedAt = now;`.
    * Proceed to generate assertion and fetch token.

#### Phase 4: RFC 7523 Signed JWT Client Assertion Assembly
* **JWT Structure in Code Node (using Node.js `crypto`):**
  * **Header:** `{"alg": "HS256", "typ": "JWT"}`
  * **Claims Payload:**
    ```json
    {
      "iss": "CLIENT_OPEN_BANK_9021",
      "sub": "CLIENT_OPEN_BANK_9021",
      "aud": "https://auth.bank-identity.internal/oauth/v2/token",
      "jti": "JTI_UNIQUE_HEX_NONCE",
      "iat": Math.floor(Date.now() / 1000),
      "exp": Math.floor(Date.now() / 1000) + 300
    }
    ```
  * **Encoding & Signature:**
    * Create helper: `toBase64Url = str => Buffer.from(str).toString('base64url')`.
    * Construct unsigned token: `unsigned = toBase64Url(JSON.stringify(header)) + "." + toBase64Url(JSON.stringify(claims))`.
    * Compute HMAC signature using Secret: `AUTH_SIGNING_SECRET_KEY_99`.
    * Return complete assertion: `unsigned + "." + toBase64Url(signature)`.

#### Phase 5 & 6: Token Exchange & Mutex Release
* **HTTP Request Node:**
  * POST to `/oauth/v2/token` with urlencoded form:
    * `grant_type: "client_credentials"`
    * `client_assertion_type: "urn:ietf:params:oauth:client-assertion-type:jwt-bearer"`
    * `client_assertion: "<Signed JWT>"`
* **Cache Update & Lock Release:**
  * In a subsequent Code node:
    * `staticData.accessToken = response.access_token;`
    * `staticData.tokenExpiresAt = Date.now() + (response.expires_in * 1000);`
    * `staticData.isRefreshing = false;` (Release Mutex).
  * Ensure mutex is released even if HTTP call fails (`try ... finally` or fallback branch).

#### Phase 7 & 8: Bank Transfer Dispatch & Audit Persistence
* **Banking Dispatch:**
  * Call Banking Transfer API passing `Authorization: Bearer {{ staticData.accessToken }}`.
  * On success, log transfer to Google Sheets Audit Ledger with execution ID and token expiration countdown.

---

### 5. Synthetic Mock Payloads & Schemas

#### Mock OAuth2 Token Endpoint Response (`POST /oauth/v2/token`)
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzY29wZSI6InRyYW5zZmVycyIsImV4cCI6MTc5MzE4NTYwMH0.xyzMockBearerToken99",
  "token_type": "Bearer",
  "expires_in": 300
}
```

#### Inbound Transfer Payload (`POST /v1/bank/transfer`)
```json
{
  "transferId": "XFER-2026-99120",
  "recipientIban": "GB29NWBK60161331926819",
  "amount": 14250.00,
  "currency": "GBP",
  "reference": "INVOICE-SETTLEMENT-8821"
}
```

---

### 6. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Proactive Cache Hit** | Valid token stored in `staticData` expiring in 250s. | HTTP token request is bypassed completely; transfer uses cached token; completes in < 300ms. |
| **TC-02** | **Proactive Expiry Refresh (< 60s Buffer)** | Valid token stored, but expiring in 45s. | 60s safety buffer detects near-expiry; acquires mutex; generates signed JWT; refreshes token before transfer. |
| **TC-03** | **Concurrent Mutex Spin-Lock** | 2nd execution fires while 1st execution has `isRefreshing = true`. | 2nd execution recognizes lock; pauses in Wait node; resumes after 1.5s; reads newly refreshed token without firing duplicate auth request. |
| **TC-04** | **JWT RFC 7523 Assertion Verification** | Code node generates signed assertion. | Verification checks Base64URL structure, `exp` claim = now + 300s, and valid HMAC signature. |
| **TC-05** | **Auth Server Downstream Failure** | Token server returns HTTP 500. | Error caught; mutex lock released safely; routes to DLQ with critical authentication failure alert. |

---

### 7. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is a 60-second proactive safety buffer essential when checking `staticData.tokenExpiresAt`?"*
  * **Expected Answer:** If a workflow checks a token with 5 seconds of validity remaining, network latency, data transformation, and batch looping will cause the token to expire *in-flight* before reaching the destination banking API, causing an avoidable HTTP 401 Unauthorized failure.
* **Question 2:** *"What happens to static data mutex flags if n8n crashes or is restarted mid-refresh? How did you protect against a permanent deadlock?"*
  * **Expected Answer:** The code includes an 8-second timeout guard: `if (now - staticData.refreshStartedAt < 8000)`. If a thread dies while holding the lock, subsequent executions recognize that the lock has expired after 8 seconds and automatically force-acquire the lock, preventing permanent deadlocks.

