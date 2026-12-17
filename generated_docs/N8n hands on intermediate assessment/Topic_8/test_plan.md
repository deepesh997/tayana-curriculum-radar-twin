# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 8: Detecting API Failures & Reliable Error Management

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Fault Isolation on Primary HTTP Node (`Continue On Fail` active).
* **TC-002**: Successful Processing of HTTP 200 Primary Gateway Response.
* **TC-003**: Classification and Quarantine of HTTP 404 Resource Not Found.
* **TC-004**: Detection of HTTP 429 Rate Limit and `Retry-After` Header Extraction.
* **TC-005**: Pause Enforcement in Wait Node during Rate Limit Backoff.
* **TC-006**: Automatic Failover to Secondary Backup Gateway on HTTP 503 Outage.
* **TC-007**: Recovery Confirmation from Backup Provider Endpoint.
* **TC-008**: Consolidated Metrics Verification across Full Error Matrix.

---

### 2. Test Cases

#### TC-001: Fault Isolation on Primary Node
* **Description:** Verify HTTP 503 error does not halt the workflow.
* **Preconditions:** Mock gateway returns 503.
* **Execution Steps:** Execute `HTTP_PrimaryGateway` with `targetCode: 503`.
* **Expected Result:** Node completes with error payload attached; canvas execution proceeds.
* **Priority:** High

#### TC-002: Processing of HTTP 200 Response
* **Description:** Verify valid response routes to `Log_Success`.
* **Preconditions:** `targetCode: 200`.
* **Execution Steps:** Test item `TX-1`.
* **Expected Result:** `Code_ClassifyResponse` sets `errorType: "NONE"`; routes to `Log_Success`.
* **Priority:** High

#### TC-003: Classification of HTTP 404
* **Description:** Verify 404 response is categorized as `NOT_FOUND`.
* **Preconditions:** `targetCode: 404`.
* **Execution Steps:** Test item `TX-2`.
* **Expected Result:** Routes to `Log_MissingResource`.
* **Priority:** High

#### TC-004: Detection of HTTP 429 Rate Limit
* **Description:** Verify 429 response extracts `retryAfterSeconds: 2`.
* **Preconditions:** Mock server includes `retry-after: 2` header.
* **Execution Steps:** Test item `TX-3`.
* **Expected Result:** `errorType` is `"RATE_LIMITED"`, `retryAfterSeconds` equals `2`.
* **Priority:** High

#### TC-005: Pause Enforcement in Wait Node
* **Description:** Verify `Wait_RateLimitBackoff` pauses for 2 seconds.
* **Preconditions:** TC-004 passed.
* **Execution Steps:** Measure execution time on wait branch.
* **Expected Result:** Execution delayed by at least 2000ms.
* **Priority:** Medium

#### TC-006: Automatic Failover on HTTP 503 Outage
* **Description:** Verify 503 failure triggers `HTTP_SecondaryBackupGateway`.
* **Preconditions:** Mock secondary server active.
* **Execution Steps:** Test item `TX-4`.
* **Expected Result:** Request sent to `/mock/api/secondary` returning HTTP 200.
* **Priority:** High

#### TC-007: Recovery Confirmation from Backup Provider
* **Description:** Verify failover transaction receives backup confirmation ID.
* **Preconditions:** TC-006 completed.
* **Execution Steps:** Inspect `Code_AuditFailover` output.
* **Expected Result:** Output contains `status: "SUCCESS_VIA_BACKUP_PROVIDER"`.
* **Priority:** High

#### TC-008: Consolidated Metrics Verification
* **Description:** Verify `Code_ConsolidatedMetrics` records all 4 test outcomes.
* **Preconditions:** End-to-end execution.
* **Execution Steps:** Inspect final metrics node output.
* **Expected Result:** `totalTransactionsProcessed: 3` (excluding paused loop item) with complete event list.
* **Priority:** High
