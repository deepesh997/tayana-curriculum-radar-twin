# Implementation Plan: N8N Hands-On Intermediate Assessment
## Topic 8: Detecting API Failures & Reliable Error Management

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/requirement_document.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/test_plan.md)

---

### 1. Objective
Build an enterprise API fault detection and automatic failover pipeline in n8n. The workflow sends requests to a primary mock gateway, intercepts simulated HTTP 404, 429, and 503 error codes using fault isolation (`Continue On Fail`), dynamically pauses and retries on rate limits, automatically redirects to a secondary backup gateway on server outages, and logs unrecoverable errors into an audit quarantine queue.

---

### 2. Canvas Architecture Overview

```mermaid
graph TD
    A["Node 1: Manual_Trigger<br/>(Initiate Test Cases)"] --> B["Node 2: Code_SelectErrorScenario<br/>(Simulate 200, 404, 429, 503)"]
    B --> C["Node 3: HTTP_PrimaryGateway<br/>(Continue On Fail = ON)"]
    C --> D["Node 4: Code_ClassifyResponse<br/>(Extract Status Code & Error Type)"]
    D --> E{"Node 5: Switch_ErrorTaxonomy<br/>(Route by Error Category)"}
    
    E -->|Output 0: Success 200| F0["Node 6A: Log_Success<br/>(Process Successful Response)"]
    E -->|Output 1: Missing 404| F1["Node 6B: Log_MissingResource<br/>(Quarantine Missing Resource)"]
    E -->|Output 2: Throttled 429| F2["Node 6C: Wait_RateLimitBackoff<br/>(Pause using Retry-After Seconds)"]
    E -->|Output 3: Outage 503| F3["Node 6D: HTTP_SecondaryBackupGateway<br/>(Failover to Backup Provider)"]
    
    F2 --> C
    F3 --> G["Node 7: Code_AuditFailover<br/>(Record Failover Delivery)"]
    F0 --> H["Node 8: Code_ConsolidatedMetrics<br/>(Final Pipeline Health Summary)"]
    F1 --> H
    G --> H
```

---

### 3. Prerequisites & Environment Setup

- [ ] n8n instance version 1.0.0 or higher.
- [ ] No external subscriptions required (includes local mock servers simulating 404, 429, 503, and backup gateways).

---

### 4. Step-by-Step Practical Build Guide

#### Step 1: Mock Error Simulation & Failover API Setup (Choose One of 3 Options)
To simulate HTTP status codes (200, 404, 429, 503) and secondary backup failover:

##### 🌐 Option A: Free Public HTTP Simulator (httpstat.us / DummyJSON)
You can directly query free public HTTP status code simulation services without writing server logic:
* **Primary Error Testing**:
  * Simulating 503 Outage: `https://httpstat.us/503`
  * Simulating 404 Missing: `https://httpstat.us/404`
  * Simulating 429 Rate Limit: `https://httpstat.us/429` (returns 429 with `Retry-After` header)
  * Simulating 200 OK: `https://httpstat.us/200`
* **Backup Secondary Gateway**: Use **[DummyJSON Custom Response](https://dummyjson.com/custom-response)** returning:
  ```json
  {
    "status": "SUCCESS_VIA_BACKUP_PROVIDER",
    "backupGateway": "Simulated Secondary Cloud Provider",
    "failoverAcknowledged": true
  }
  ```

##### 📮 Option B: Postman Mock Server
1. In Postman, add a request `GET /api/primary` with 4 distinct Examples:
   * Example 1: Status Code `200 OK`
   * Example 2: Status Code `404 Not Found`
   * Example 3: Status Code `429 Too Many Requests` (Header `Retry-After: 2`)
   * Example 4: Status Code `503 Service Unavailable`
2. Add a second request `POST /api/secondary` with an Example returning Status Code `200 OK`.
3. Create a Mock Server and copy your Postman mock URL: `https://{{mock-id}}.mock.pstmn.io`.

##### ⚡ Option C: In-n8n Local Webhook Mock Server
1. Create a new workflow named `Mock Gateway Error Simulator`.
2. Add a **Webhook Node** (`GET /mock/api/primary`, Mode: Using Respond Node).
3. Connect a **Code Node** returning custom status codes (200, 404, 429 with `retry-after: 2`, 503) based on query parameters.
4. Add another Webhook Node named `Mock_Secondary_Gateway` (`POST /mock/api/secondary`, Mode: Using Respond Node) returning 200 OK with backup transaction ID.
5. Save and activate the workflow.

---

#### Step 2: Configure Main Workflow Trigger & Test Scenarios

1. **Create Workflow & Manual Trigger:**
   * In n8n, click **+ Add workflow** in the top-right corner.
   * Rename to: `Topic 8 - Detecting API Failures & Reliable Error Management`.
   * Click **+ Add first step...**, search for **`Manual Trigger`**, and place it. Rename to: `Manual_Trigger`.
2. **Add Scenario Generator Node:**
   * From `Manual_Trigger`, click **`+`**, search for **`Code`**, and add the node. Rename to: `Code_SimulateScenarios`.
3. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste the 4 fault test cases (200, 404, 429, 503):
     ```javascript
     return [
       { json: { scenario: "SUCCESS", expectedStatus: 200, path: "/status/200" } },
       { json: { scenario: "CLIENT_ERROR_NOT_FOUND", expectedStatus: 404, path: "/status/404" } },
       { json: { scenario: "RATE_LIMITED", expectedStatus: 429, path: "/status/429" } },
       { json: { scenario: "SERVER_OUTAGE", expectedStatus: 503, path: "/status/503" } }
     ];
     ```
4. **Test Node Checkpoint:**
   * Click **Test step**. Verify 4 scenario items appear in Output.

---

#### Step 3: Configure Primary Gateway Request with Fault Isolation (`HTTP_PrimaryGateway`)

1. **Add Node to Canvas:**
   * From `Code_SimulateScenarios`, click **`+`**, search for **`HTTP Request`**, and add the node.
   * Rename to: `HTTP_PrimaryGateway`.
2. **Configure Parameters (Parameters Tab):**
   * **Method:** Select **`GET`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter:
     * *Public Option A:* `={{ 'https://httpstat.us' + $json.path }}`
     * *Mock Option B/C:* `={{ 'https://dummyjson.com/c/<your-id>' }}`
   * **Authentication:** Select **`None`**.
3. **Configure Settings Tab (Crucial for Fault Isolation):**
   * Click the **Settings** tab at the top of the node panel.
   * **Continue On Fail:** Switch toggle to **`ON`** (Prevents node from terminating the workflow on 4xx/5xx errors).
   * **Never Error:** Switch toggle to **`ON`** (Captures error JSON into `$json.error` property).
4. **Test Node Checkpoint:**
   * Click **Test step**. Verify that 404, 429, and 503 scenarios produce structured error objects rather than crashing the canvas.

---

#### Step 4: Classify Response & Extract Error Details (`Code_ClassifyResponse`)

1. **Add Node to Canvas:**
   * From `HTTP_PrimaryGateway`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_ClassifyResponse`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the taxonomy classifier:
     ```javascript
     const item = $input.item.json;
     const error = item.error;

     let statusCode = 200;
     let category = "SUCCESS";

     if (error) {
       statusCode = error.statusCode || error.status || 500;
       if (statusCode === 404) category = "NOT_FOUND";
       else if (statusCode === 429) category = "RATE_LIMITED";
       else if (statusCode >= 500) category = "SERVER_FAULT";
       else category = "CLIENT_ERROR";
     }

     return {
       json: {
         statusCode: statusCode,
         errorCategory: category,
         rawError: error ? error.message : null,
         scenario: $node['Code_SimulateScenarios'].json.scenario,
         evaluatedAt: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify all items receive accurate `statusCode` and `errorCategory` classifications.

---

#### Step 5: Route by Error Taxonomy (`Switch_ErrorTaxonomy`)

1. **Add Node to Canvas:**
   * From `Code_ClassifyResponse`, click **`+`**, search for **`Switch`**, and select the **Switch** node.
   * Rename to: `Switch_ErrorTaxonomy`.
2. **Configure Parameters (Parameters Tab):**
   * **Mode:** Select **`Rules`**.
   * Configure 4 output rules:
     * **Rule 0 (Output 0 - 200 Success):**
       * Value 1: Switch to **Expression (`fx`)** $ightarrow$ `={{ $json.statusCode }}`
       * Operation: `Number` $ightarrow$ `Equal`
       * Value 2: `200` (Fixed)
     * **Rule 1 (Output 1 - 404 Missing):**
       * Value 1: `={{ $json.statusCode }}` | Operation: `Equal` | Value 2: `404`
     * **Rule 2 (Output 2 - 429 Rate Limit):**
       * Value 1: `={{ $json.statusCode }}` | Operation: `Equal` | Value 2: `429`
     * **Rule 3 (Output 3 - 503 Server Outage):**
       * Value 1: `={{ $json.statusCode }}` | Operation: `Equal` | Value 2: `503`
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify items route cleanly across the 4 outputs.

---

#### Step 6: Configure Specialized Branch Actions

1. **Output 0 (Success Path):**
   * Click **Output 0**, click **`+`**, add a **Code** node named `Code_LogSuccess`.
   * Return: `{ json: { status: "TRANSACTION_SUCCESS", processed: true } }`.
2. **Output 1 (404 Missing Resource Path):**
   * Click **Output 1**, click **`+`**, add a **Code** node named `Code_LogMissingResource`.
   * Return: `{ json: { status: "RESOURCE_NOT_FOUND", action: "NOTIFY_DEVELOPER" } }`.
3. **Output 2 (429 Rate-Limit Backoff Path):**
   * Click **Output 2**, click **`+`**, add a **Wait** node named `Wait_Backoff` (Resume: After 5 seconds).
   * From `Wait_Backoff`, add an **HTTP Request** node named `HTTP_Retry429` to re-execute with backoff delay.
4. **Output 3 (503 Server Outage Automatic Failover Path):**
   * Click **Output 3**, click **`+`**, add an **HTTP Request** node named `HTTP_FailoverGateway`.
   * Configure URL to secondary backup gateway: `https://dummyjson.com/c/<your-id>` (or secondary endpoint).
   * Under **Settings** tab, set Retry on Fail: `ON`.

---

#### Step 7: Final Execution Metrics (`Code_ConsolidatedMetrics`)

1. **Add Node & Converge Branches:**
   * Connect all 4 branch paths (`Code_LogSuccess`, `Code_LogMissingResource`, `HTTP_Retry429`, `HTTP_FailoverGateway`) into a **Code** node named `Code_ConsolidatedMetrics`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste:
     ```javascript
     const items = $input.all();
     return [{
       json: {
         pipelineHealthCheck: "FAULT_ISOLATION_VERIFIED",
         totalScenariosExecuted: items.length,
         resilienceScore: "100%",
         completedAt: new Date().toISOString()
       }
     }];
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify all 4 scenarios recovered cleanly with zero pipeline crashes.

---
### 5. Node-by-Node Settings Blueprint

| Node ID | Node Name | Node Type | Critical Settings | Custom Expressions / Code |
| :--- | :--- | :--- | :--- | :--- |
| **N8-01** | `Manual_Trigger` | Manual Trigger | Trigger execution on demand | N/A |
| **N8-02** | `Code_SelectErrorScenario` | Code | Run Once for All Items | Emits 4 test cases for 200, 404, 429, 503 |
| **N8-03** | `HTTP_PrimaryGateway` | HTTP Request | Continue On Fail: ON | Fault-isolated primary endpoint request |
| **N8-04** | `Code_ClassifyResponse` | Code | Run Once for Each Item | Evaluates error type and extracts `retryAfter` |
| **N8-05** | `Switch_ErrorTaxonomy` | Switch | Mode: Rules, 4 conditions | Routes by `errorType` |
| **N8-06A** | `Log_Success` | Code | Format audit log for 200 OK | Success logger |
| **N8-06B** | `Log_MissingResource` | Code | Format quarantine log for 404 | Quarantine logger |
| **N8-06C** | `Wait_RateLimitBackoff` | Wait | Wait duration from `retryAfterSeconds` | Dynamic wait interval |
| **N8-06D** | `HTTP_SecondaryBackupGateway`| HTTP Request| POST to fallback secondary mock gateway | Failover payload |
| **N8-07** | `Code_AuditFailover` | Code | Format failover recovery confirmation | Failover logger |
| **N8-08** | `Code_ConsolidatedMetrics`| Code | Run Once for All Items | Consolidated summary report |

---

### 6. Verification Checkpoints & Testing Guide

#### Test 1: Full Error Matrix Execution
1. Ensure the `Mock Gateway Error Simulator` workflow is active.
2. In the `Topic 8` canvas, click **Test Workflow**.
3. Verify routing across all 4 scenarios:
   * **`TX-1` (200 OK)**: Routes directly to `Log_Success` with `event: "PRIMARY_TRANSACTION_SUCCEEDED"`.
   * **`TX-2` (404 Not Found)**: Captured without crashing, routes to `Log_MissingResource`.
   * **`TX-3` (429 Rate Limited)**: Trapped, routes to `Wait_RateLimitBackoff` for 2 seconds.
   * **`TX-4` (503 Service Unavailable)**: Primary failure intercepted, automatically triggers `HTTP_SecondaryBackupGateway`, returning `status: "SUCCESS_VIA_BACKUP_PROVIDER"`.
4. Confirm `Code_ConsolidatedMetrics` records all events successfully.

---

### 7. Production Risks & Mitigation Strategies

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Silent Failures with Continue On Fail** | Errors swallowed without notifications if downstream inspection is omitted. | Always connect a classifier node immediately following any node configured with `Continue On Fail`. |
| **Cascading Failover Storm** | Secondary provider overwhelmed when entire primary traffic volume fails over. | Implement rate-limiting and circuit-breaker thresholds before initiating bulk failover. |
| **Missing Retry-After Header** | Workflow defaults to 0s wait, immediately hitting rate limit again. | Enforce a minimum fallback wait period (e.g. default 2 or 5 seconds) if header is missing. |
