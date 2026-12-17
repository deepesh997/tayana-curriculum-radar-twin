# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 07: Enterprise Zero-Downtime OAuth2 Token Lifecycle Manager (Topic 7)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Project 06: Customer 360](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_06_Customer_360_Multi_Source_and_PDF_Financials.md) | **Project 07: OAuth2 Vault** | [Project 08: API Failure Monitor](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_08_Resilient_API_Failure_Monitor_and_DLQ_Engine.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Enterprise Zero-Downtime OAuth2 Token Lifecycle Manager |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 7: API Integration Patterns & Authentication Methods** |
| **Project Code** | **N8N-L2-PRJ-07** |
| **Level / Complexity** | Advanced (OAuth2 Protocol, Security & Token Lifecycle) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **2.0 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Enterprise SaaS integrations (Microsoft Graph, Salesforce, Workday) authenticate server-to-server communications using the OAuth2 Client Credentials grant. Access tokens expire after 3,600 seconds (1 hour). Naive automation flows request a brand-new token on every single HTTP call, inducing rate limits on the identity provider (IdP), or hardcode static tokens that inevitably expire mid-flight, causing entire batches of mission-critical synchronizations to fail with `HTTP 401 Unauthorized`.

#### 2.2 The Automation Goal
Build a zero-downtime OAuth2 token lifecycle manager in n8n strictly using **Topic 7** competencies:
1. **Token Caching & Static Memory:** Check in-memory workflow cache (`$getWorkflowStaticData('global')`) for an active cached token.
2. **Proactive Expiration Verification:** Compare `CURRENT_TIMESTAMP` against `token_expires_at`. Enforce a **60-second safety buffer** (`token_expires_at - 60s`) to ensure the token never expires during downstream network transit.
3. **Automated Token Exchange:** If missing or expiring within 60 seconds, execute an HTTP POST exchange against the mock OAuth2 `/oauth/token` endpoint to acquire a fresh `access_token` and `expires_in` duration.
4. **Dynamic 401 Interceptor:** If a downstream API call unexpectedly fails with HTTP 401, immediately invalidate the cached token, re-authenticate, and replay the request once before failing.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Manual / Trigger: Request Protected Enterprise Resource] --> B[Code Node: Inspect Token Cache & Expiration Timestamp]
    B --> C{IF Node: Is Cached Token Valid (> 60s remaining)?}
    C -->|Valid Token Cached| D[HTTP Request: Call Protected API with Bearer Token]
    C -->|Token Missing or Expired| E[HTTP Request: POST /oauth/token Client Credentials Grant]
    E --> F[Code Node: Compute Expiration Time (now + expires_in - 60s) & Cache]
    F --> D
    D --> G{IF Node: HTTP Status 401 Unauthorized?}
    G -->|No - 200 OK| H[Code Node: Output Protected API Business Payload]
    G -->|Yes - Token Revoked / Expired| I[Code Node: Clear Cache & Re-Authenticate Interceptor]
    I --> D
```

---

### 4. Input Schema & Free Mock OAuth2 Server

#### Mock Token Endpoint Response (`POST /oauth/token`)
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.enterprise_token_sample",
  "token_type": "Bearer",
  "expires_in": 3600,
  "scope": "read:customers write:orders"
}
```

---

### 5. Detailed Functional Requirements (FR)

* **FR-OAU-701 (Token Cache Inspection):**
  * Read `const staticData = $getWorkflowStaticData('global')`.
  * Check `staticData.accessToken` and `staticData.expiresAt`.
* **FR-OAU-702 (Proactive 60-Second Buffer Calculation):**
  * `const isExpired = !staticData.expiresAt || (Date.now() >= (staticData.expiresAt - 60000));`
* **FR-OAU-703 (Client Credentials Grant Request):**
  * If `isExpired`, execute HTTP Request node:
    - URL: `https://dummyjson.com/http/200` (or local OAuth mock).
    - Method: POST, Body: `grant_type=client_credentials&client_id={{ $node["Credentials"].json.clientId }}&client_secret={{ $node["Credentials"].json.clientSecret }}`.
* **FR-OAU-704 (Cache Update):** Store new `accessToken` and `expiresAt = Date.now() + (expires_in * 1000)`.
* **FR-OAU-705 (Authenticated Downstream Call):** Set Authorization header to `Bearer {{ $node["Token"].json.accessToken }}`.

---

### 6. Test Verification Matrix

* **TC-001 (Cold Start Token Acquisition):** Run workflow with empty cache. Verify token endpoint is called, token is cached, and protected call succeeds.
* **TC-002 (Warm Cache Reuse):** Run workflow 10 seconds later. Verify token endpoint is BYPASSED and cached token is reused.
* **TC-003 (Proactive Refresh within 60s Buffer):** Artificially set `expiresAt = Date.now() + 30000` (30 seconds remaining). Verify workflow recognizes buffer breach, calls token endpoint for refresh, and updates cache without failure.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] No hardcoded secrets or tokens on canvas (Gate 1 Compliance).
- [ ] 60-second safety buffer prevents mid-flight token expiration.
- [ ] Technical defense conducted with **Deepesh Jain** demonstrating live cache hits and refresh cycles.
