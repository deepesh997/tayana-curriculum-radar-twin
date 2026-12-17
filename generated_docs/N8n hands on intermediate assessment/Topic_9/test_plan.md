# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 9: Webhooks & Event-Driven Architectures

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Verification of Valid HMAC-SHA256 Signature Header.
* **TC-002**: Immediate HTTP 202 Accepted Acknowledgment on Valid Signature.
* **TC-003**: Rejection of Tampered/Mismatched Signature with HTTP 401.
* **TC-004**: Rejection of Request Missing Signature Header entirely.
* **TC-005**: Dynamic Routing of `user.created` Event to User Provisioning Handler.
* **TC-006**: Dynamic Routing of `invoice.paid` Event to Invoice Settlement Handler.
* **TC-007**: Dynamic Routing of `order.cancelled` Event to Restock Handler.
* **TC-008**: Fallback Capture of Unrecognized Event Types.

---

### 2. Test Cases

#### TC-001: Verification of Valid HMAC Signature
* **Description:** Verify calculated hash matches `X-Hub-Signature-256` header.
* **Preconditions:** Workflow active on `/v1/events/inbound`.
* **Execution Steps:** Send POST request with valid SHA-256 HMAC header.
* **Expected Result:** `Code_VerifyHMACSignature` sets `isAuthentic: true`.
* **Priority:** High

#### TC-002: Immediate HTTP 202 Acknowledgment
* **Description:** Verify sender receives HTTP 202 within 150ms.
* **Preconditions:** TC-001 passed.
* **Execution Steps:** Dispatch valid request using curl and inspect response code.
* **Expected Result:** HTTP 202 Accepted.
* **Priority:** High

#### TC-003: Rejection of Tampered Signature
* **Description:** Verify altered payload bytes trigger signature mismatch and 401 response.
* **Preconditions:** None.
* **Execution Steps:** Send POST with modified body or bad signature.
* **Expected Result:** HTTP 401 Unauthorized; `Log_SecurityIncident` logs event.
* **Priority:** High

#### TC-004: Rejection of Missing Signature Header
* **Description:** Verify request without signature header is rejected.
* **Preconditions:** None.
* **Execution Steps:** Send POST without `X-Hub-Signature-256` header.
* **Expected Result:** HTTP 401 Unauthorized.
* **Priority:** High

#### TC-005: Routing of `user.created` Event
* **Description:** Verify `eventType: "user.created"` routes to Output 0.
* **Preconditions:** Valid signature.
* **Execution Steps:** Post user creation event.
* **Expected Result:** `Code_ProcessUserCreated` executes and sets `action: "USER_PROVISIONED"`.
* **Priority:** Medium

#### TC-006: Routing of `invoice.paid` Event
* **Description:** Verify `eventType: "invoice.paid"` routes to Output 1.
* **Preconditions:** Valid signature.
* **Execution Steps:** Post invoice paid event.
* **Expected Result:** `Code_ProcessInvoicePaid` sets `action: "INVOICE_SETTLED"`.
* **Priority:** Medium

#### TC-007: Routing of `order.cancelled` Event
* **Description:** Verify `eventType: "order.cancelled"` routes to Output 2.
* **Preconditions:** Valid signature.
* **Execution Steps:** Post order cancelled event.
* **Expected Result:** `Code_ProcessOrderCancelled` sets `action: "RESTOCK_INITIATED"`.
* **Priority:** Medium

#### TC-008: Fallback Capture of Unrecognized Event
* **Description:** Verify `eventType: "system.heartbeat"` routes to fallback logger.
* **Preconditions:** Valid signature.
* **Execution Steps:** Post unknown event type.
* **Expected Result:** Routes to `Log_UnhandledEvent`.
* **Priority:** Low
