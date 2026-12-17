# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 1: Production Workflow Planning & Design Patterns

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_1/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_1/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_1/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Immediate Webhook Acknowledgment (HTTP 202 Accepted response).
* **TC-002**: Successful End-to-End Processing of Valid Transaction.
* **TC-003**: Idempotent Rejection of Duplicate `transactionId`.
* **TC-004**: Schema Invalidation on Malformed Email.
* **TC-005**: Schema Invalidation on Non-Positive Amount.
* **TC-006**: Schema Invalidation on Invalid Currency Code.
* **TC-007**: Exponential Backoff Retry on Simulated HTTP 503 Outage.
* **TC-008**: Centralized Error Trigger Activation on Fatal Network Failure.

---

### 2. Test Cases

#### TC-001: Immediate Webhook Acknowledgment
* **Description:** Verify that the Webhook node responds immediately with HTTP 202 without blocking on downstream nodes.
* **Preconditions:** Workflow is activated with path `/v1/transactions`.
* **Execution Steps:**
  1. Dispatch HTTP POST request with valid body to the webhook URL.
  2. Measure HTTP response time using curl or Postman.
* **Expected Result:** HTTP status code is 202 Accepted; response time is under 150ms.
* **Priority:** High

#### TC-002: Successful End-to-End Processing of Valid Transaction
* **Description:** Verify that a well-formed transaction passes schema validation and creates a billing record.
* **Preconditions:** Mock billing server is running and returning HTTP 201.
* **Execution Steps:**
  1. POST JSON payload with `transactionId: "TX-VALID-01"`, `amount: 150.00`, `currency: "USD"`.
  2. Inspect execution history in n8n UI.
* **Expected Result:** Flow executes through `Code_FormatSuccessRecord` with `status: "PROCESSED"`.
* **Priority:** High

#### TC-003: Idempotent Rejection of Duplicate Transaction
* **Description:** Verify that submitting an existing `transactionId` prevents duplicate billing.
* **Preconditions:** TC-002 has completed for `TX-VALID-01`.
* **Execution Steps:**
  1. Submit identical payload with `transactionId: "TX-VALID-01"`.
  2. Check execution history.
* **Expected Result:** Flow terminates at `Log_BypassDuplicate`. `HTTP_PostBillingCharge` is not invoked.
* **Priority:** High

#### TC-004: Schema Invalidation on Malformed Email
* **Description:** Verify payload is rejected when email does not follow standard RFC 5322 format.
* **Preconditions:** None.
* **Execution Steps:**
  1. POST JSON payload with `customerEmail: "sarah#cyberdyne"`.
* **Expected Result:** Flow diverts to `Log_ValidationError` with error message `"Invalid or missing 'customerEmail'"`.
* **Priority:** Medium

#### TC-005: Schema Invalidation on Non-Positive Amount
* **Description:** Verify negative and zero amounts are rejected.
* **Preconditions:** None.
* **Execution Steps:**
  1. POST JSON payload with `amount: -25.00`.
* **Expected Result:** Payload rejected at `IF_IsValidPayload`; recorded in `Log_ValidationError`.
* **Priority:** Medium

#### TC-006: Schema Invalidation on Invalid Currency Code
* **Description:** Verify currency codes that do not match 3-letter ISO standards are rejected.
* **Preconditions:** None.
* **Execution Steps:**
  1. POST JSON payload with `currency: "US-DOLLAR"`.
* **Expected Result:** Flow diverts to `Log_ValidationError`.
* **Priority:** Low

#### TC-007: Exponential Backoff Retry on Simulated HTTP 503 Outage
* **Description:** Verify HTTP Request node retries 3 times when external server is down.
* **Preconditions:** Mock server set to return 503 for `amount: 999`.
* **Execution Steps:**
  1. POST JSON payload with `amount: 999`.
  2. Monitor execution log timing.
* **Expected Result:** Node retries 3 times with ~5 second delay intervals.
* **Priority:** High

#### TC-008: Centralized Error Trigger Activation on Fatal Network Failure
* **Description:** Verify Error Trigger node executes when retries are exhausted.
* **Preconditions:** TC-007 completes.
* **Execution Steps:**
  1. Observe workflow canvas after 3 failed retries.
* **Expected Result:** `Error_Trigger` fires and `Code_BuildIncidentAlert` generates incident alert payload.
* **Priority:** High
