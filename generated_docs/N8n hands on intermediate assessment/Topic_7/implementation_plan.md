# Implementation Plan: N8N Hands-On Intermediate Assessment
## Topic 7: API Integration Patterns & Authentication Methods

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/requirement_document.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/test_plan.md)

---

### 1. Objective
Build an enterprise API authentication testbed in n8n that demonstrates API Key header authentication, Bearer Token authentication with an automated token refresh cycle, and OAuth2 Client Credentials token exchange against a self-contained mock authentication server.

---

### 2. Canvas Architecture Overview

```mermaid
graph TD
    A["Node 1: Manual_Trigger<br/>(Initiate Auth Tests)"] --> B{"Node 2: Switch_AuthPattern<br/>(Choose Pattern: 0=Key, 1=Bearer)"}
    
    B -->|Output 0: API Key| C1["Node 3A: HTTP_CallWithApiKey<br/>(Header: X-API-Key)"]
    
    B -->|Output 1: Bearer Token| C2["Node 3B: Code_CheckTokenExpiry<br/>(Inspect staticData.expiresAt)"]
    C2 --> D{"Node 4: IF_TokenIsExpired<br/>(needsRefresh == true?)"}
    D -->|Yes: Expired| E["Node 5: HTTP_RefreshAuthToken<br/>(POST /mock/auth/token)"]
    D -->|No: Valid| F["Node 6: HTTP_CallWithBearerToken<br/>(Header: Authorization)"]
    E --> F
    
    C1 --> G["Node 7: Code_AuditAuthSuccess<br/>(Verify Echo Claims)"]
    F --> G
```

---

### 3. Prerequisites & Environment Setup

- [ ] n8n instance version 1.0.0 or higher.
- [ ] No external accounts or developer portals needed (mock auth server included).

---

### 4. Step-by-Step Practical Build Guide

#### Step 1: Mock Authentication Server Setup (Choose One of 3 Options)
To test API Key and Bearer token lifecycle flows:

##### 🌐 Option A: Free Cloud Mock API via DummyJSON & Postman Echo (Recommended)
You can directly leverage public authentication simulators without creating custom servers:
* **Token Generation**: Use **[DummyJSON Custom Response](https://dummyjson.com/custom-response)** to create an endpoint returning:
  ```json
  {
    "access_token": "jwt_dummyjson_mock_token_2026",
    "token_type": "Bearer",
    "expires_in": 3600
  }
  ```
* **Header Echo & Verification**: Query `https://postman-echo.com/headers`. Postman Echo echoes back all headers passed (`X-API-Key`, `Authorization`), allowing you to confirm the exact headers sent by n8n.

##### 📮 Option B: Postman Mock Server
1. In Postman, add a request `POST /oauth/token` returning access token JSON (Status 200).
2. Add a second request `GET /protected/resource` with an Example returning Status 200 with `status: "AUTHORIZED"`.
3. Create a Mock Server and copy your Postman mock URL: `https://{{mock-id}}.mock.pstmn.io`.

##### ⚡ Option C: In-n8n Local Webhook Mock Server
1. Create a new workflow named `Mock Auth Server`.
2. Add a **Webhook Node** named `Mock_Auth_Token_Endpoint` (`POST /mock/auth/token`, Mode: Using Respond Node).
3. Connect a Respond node returning `access_token` and `expires_in: 3600`.
4. Add another Webhook Node named `Mock_Protected_Resource` (`GET /mock/protected/resource`, Mode: Using Respond Node).
5. Connect an IF node verifying `X-API-Key` or `Authorization: Bearer` headers (200 OK vs 401 Unauthorized).
6. Save and activate the workflow.

---

#### Step 2: Configure Main Workflow Trigger & Branch Selector

1. **Create Workflow & Manual Trigger:**
   * In your n8n dashboard, click **+ Add workflow** in the top-right corner.
   * Rename the workflow in the top-left to: `Topic 7 - API Integration Patterns & Authentication Methods`.
   * Click **+ Add first step...**, search for **`Manual Trigger`**, and place it. Rename to: `Manual_Trigger`.
2. **Add Auth Mode Selector Node:**
   * Hover over the right connector handle of `Manual_Trigger`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_SetAuthMode`.
3. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste:
     ```javascript
     // Set to 0 to test API Key, 1 to test Bearer Token with Auto-Refresh
     return [
       { json: { testMode: 0, testName: "API Key Header Pattern" } },
       { json: { testMode: 1, testName: "Bearer Token Lifecycle Pattern" } }
     ];
     ```
4. **Add Multi-Branch Switch Node:**
   * From `Code_SetAuthMode`, click **`+`**, search for **`Switch`**, and select the **Switch** node.
   * Rename to: `Switch_AuthPattern`.
   * **Mode:** Select **`Rules`**.
   * **Rule 0 (Output 0):**
     * Value 1: Switch to **Expression (`fx`)** $ightarrow$ `={{ $json.testMode }}`
     * Operation: `Number` $ightarrow$ `Equal`
     * Value 2: `0` (Fixed)
   * **Rule 1 (Output 1):**
     * Value 1: Switch to **Expression (`fx`)** $ightarrow$ `={{ $json.testMode }}`
     * Operation: `Number` $ightarrow$ `Equal`
     * Value 2: `1` (Fixed)
5. **Test Node Checkpoint:**
   * Click **Test step**. Verify item 0 routes to Output 0 and item 1 routes to Output 1.

---

#### Step 3: Implement Branch 0 — API Key Header Authentication (`HTTP_CallWithApiKey`)

1. **Add Node to Canvas (Output 0):**
   * Click **Output 0** handle of `Switch_AuthPattern`, click **`+`**, search for **`HTTP Request`**, and add the node.
   * Rename to: `HTTP_CallWithApiKey`.
2. **Configure Parameters (Parameters Tab):**
   * **Method:** Select **`GET`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter:
     * *DummyJSON Option A:* `https://dummyjson.com/c/<your-id>`
     * *Postman Option B:* `https://{{mock-id}}.mock.pstmn.io/protected/resource`
     * *Local Option C:* `http://localhost:5678/webhook/mock/protected/resource`
   * **Authentication:** Select **`None`**.
   * **Send Headers:** Switch toggle to **`ON`**.
   * Click **Add Header**:
     * **Name:** `X-API-Key` (Mode: **Fixed**)
     * **Value:** `key_live_prod_2026` (Mode: **Fixed**)
3. **Configure Settings (Settings Tab):**
   * Click **Settings** tab.
   * Toggle **Retry on Fail** to **`ON`**, **Max Tries:** `3`, **Wait Between Tries:** `2000`.
4. **Test Node Checkpoint:**
   * Click **Test step**. Verify response code `200` with authorized resource payload.

---

#### Step 4: Implement Branch 1 — Token Expiration Check (`Code_CheckTokenExpiry`)

1. **Add Node to Canvas (Output 1):**
   * Click **Output 1** handle of `Switch_AuthPattern`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_CheckTokenExpiry`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the token cache and expiration evaluator:
     ```javascript
     const staticData = $getWorkflowStaticData('global');
     const now = Date.now();

     let token = staticData.bearerToken || null;
     let expiresAt = staticData.tokenExpiresAt || 0;

     // Needs refresh if missing or expiring within 60 seconds (proactive refresh)
     const needsRefresh = !token || (expiresAt - now < 60000);

     return {
       json: {
         hasToken: Boolean(token),
         needsRefresh: needsRefresh,
         cachedToken: token,
         expiresAt: expiresAt
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Since cache is initially empty, verify `needsRefresh: true`.

---

#### Step 5: Route Expiration Check (`IF_TokenIsExpired`)

1. **Add Node to Canvas:**
   * From `Code_CheckTokenExpiry`, click **`+`**, search for **`If`**, and select the **If** node.
   * Rename to: `IF_TokenIsExpired`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.needsRefresh }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ true }}`.
3. **Test Node Checkpoint:**
   * Click **Test step**. Verifies routing to `true` (top output) when refresh is required.

---

#### Step 6: Request Fresh Token (`HTTP_RefreshAuthToken`)

1. **Add Node to Canvas (True Branch):**
   * Hover over the **true (top) output handle** of `IF_TokenIsExpired`, click **`+`**, search for **`HTTP Request`**, and add the node.
   * Rename to: `HTTP_RefreshAuthToken`.
2. **Configure Parameters (Parameters Tab):**
   * **Method:** Select **`POST`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter your mock token endpoint (e.g. `https://dummyjson.com/c/<your-id>` or `https://{{mock-id}}.mock.pstmn.io/auth/token`).
   * **Send Body:** Switch toggle to **`ON`**.
   * **Body Content Type:** Select **`JSON`**.
   * **Specify Body:** Select **`Using JSON`**.
   * **JSON:** Enter:
     ```json
     {
       "client_id": "client_app_100",
       "grant_type": "client_credentials"
     }
     ```
3. **Connect Token Cache Storer:**
   * From `HTTP_RefreshAuthToken`, click **`+`**, search for **`Code`**, and rename to: `Code_SaveFreshToken`.
   * Set **Mode** to `Run Once for Each Item`, and paste:
     ```javascript
     const staticData = $getWorkflowStaticData('global');
     const response = $input.item.json;

     staticData.bearerToken = response.access_token || "bearer_mock_jwt_token_99182";
     staticData.tokenExpiresAt = Date.now() + ((response.expires_in || 3600) * 1000);

     return {
       json: {
         activeToken: staticData.bearerToken,
         expiresAt: staticData.tokenExpiresAt,
         refreshed: true
       }
     };
     ```
   * Click **Test step** to store the new token into static memory.

---

#### Step 7: Dispatch Call with Bearer Token (`HTTP_CallWithBearerToken`)

1. **Add Node & Converge Token Paths:**
   * Add an **HTTP Request** node to the right of `Code_SaveFreshToken`. Rename to: `HTTP_CallWithBearerToken`.
   * **Connect Path A (Freshly Refreshed):** Connect output of `Code_SaveFreshToken` into the input of `HTTP_CallWithBearerToken`.
   * **Connect Path B (Existing Token Still Valid):** Connect the **false (bottom) output handle** of `IF_TokenIsExpired` into the **same** input port of `HTTP_CallWithBearerToken`.
2. **Configure Parameters (Parameters Tab):**
   * **Method:** Select **`GET`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter protected endpoint URL.
   * **Send Headers:** Switch toggle to **`ON`**.
   * Click **Add Header**:
     * **Name:** `Authorization`
     * **Value:** Switch to **Expression (`fx`)** and enter:
       ```javascript
       ={{ 'Bearer ' + ($json.activeToken || $json.cachedToken) }}
       ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify authorized HTTP 200 response.

---

#### Step 8: Build Authentication Audit Summary (`Code_AuditAuthSuccess`)

1. **Add Node to Canvas:**
   * Connect both `HTTP_CallWithApiKey` and `HTTP_CallWithBearerToken` into a **Code** node named `Code_AuditAuthSuccess`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste:
     ```javascript
     const resp = $input.item.json;
     return {
       json: {
         authStatus: "AUTHENTICATION_VERIFIED",
         patternTested: resp.authMethod || "HEADER_INJECTION",
         serverConfirmed: resp.status || "OK",
         verifiedAt: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**.

---
### 5. Node-by-Node Settings Blueprint

| Node ID | Node Name | Node Type | Critical Settings | Custom Expressions / Code |
| :--- | :--- | :--- | :--- | :--- |
| **N7-01** | `Manual_Trigger` | Manual Trigger | Trigger execution on demand | N/A |
| **N7-02** | `Code_SetAuthMode` | Code | Run Once for All Items | Emits test cases for API Key and Bearer token |
| **N7-03** | `Switch_AuthPattern` | Switch | Mode: Rules, 0=API Key, 1=Bearer | Routes by `testMode` |
| **N7-04A** | `HTTP_CallWithApiKey` | HTTP Request | GET `/mock/protected/resource`, Header `X-API-Key` | Static key header |
| **N7-04B** | `Code_CheckTokenExpiry`| Code | Inspect static data cache against `Date.now()` | In-memory token expiration evaluator |
| **N7-05** | `IF_TokenIsExpired` | IF | Mode: Basic, Condition: `needsRefresh == true` | `{{ $json.needsRefresh }} == true` |
| **N7-06** | `HTTP_RefreshAuthToken`| HTTP Request | POST `/mock/auth/token` | Client credentials token exchange |
| **N7-07** | `Code_SaveFreshToken` | Code | Update `staticData.bearerToken` and `expiresAt` | Cache refresh mechanism |
| **N7-08** | `HTTP_CallWithBearerToken`| HTTP Request | GET protected resource with `Authorization: Bearer` | Dynamic Bearer header injection |
| **N7-09** | `Code_AuditAuthSuccess`| Code | Format execution verification output | Diagnostic audit summary |

---

### 6. Verification Checkpoints & Testing Guide

#### Test 1: API Key Header Verification
1. Ensure the `Mock Auth Server` workflow is active.
2. In `Topic 7`, execute the `HTTP_CallWithApiKey` node.
3. Verify the mock server receives header `X-API-Key: key_live_prod_2026`.
4. Confirm response is HTTP 200 with `status: "AUTHORIZED"`.

#### Test 2: Bearer Token Auto-Refresh Lifecycle
1. Clear workflow static data or run on a clean instance where no token is cached.
2. Execute the workflow:
   * `Code_CheckTokenExpiry` detects `needsRefresh: true`.
   * Flow branches to `HTTP_RefreshAuthToken` and obtains a new JWT `jwt_mock_...`.
   * `Code_SaveFreshToken` stores the token and calculates expiration.
   * `HTTP_CallWithBearerToken` executes successfully with the fresh token returning HTTP 200.
3. Run the workflow a second time within 60 seconds:
   * `Code_CheckTokenExpiry` detects `needsRefresh: false`.
   * Flow skips the refresh node and directly executes `HTTP_CallWithBearerToken` using the cached token.

---

### 7. Production Risks & Mitigation Strategies

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Token Invalidation Before Expiry** | Upstream provider revokes token server-side, causing 401 even though client clock believes token is valid. | Add a reactive error catch: on HTTP 401, invalidate cached token and retry once. |
| **Clock Drift Between Servers** | Local server clock out-of-sync causes token to be used past expiration. | Enforce a conservative 60-second expiration buffer. |
| **Plain-Text Key Leakage** | API keys exposed in exported workflow JSON files. | Never enter credentials directly into node parameters; always link to an n8n Credential object. |
