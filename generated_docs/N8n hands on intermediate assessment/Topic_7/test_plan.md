# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 7: API Integration Patterns & Authentication Methods

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Successful Authorization via `X-API-Key` Header.
* **TC-002**: Rejection of Request Missing API Key Header (HTTP 401).
* **TC-003**: In-Memory Token Expiration Evaluation Logic.
* **TC-004**: Automated Token Exchange on Expired/Missing Token (`POST /mock/auth/token`).
* **TC-005**: Token Caching and Reuse on Consecutive Calls within Expiry Window.
* **TC-006**: Successful Authorization via `Authorization: Bearer <token>` Header.
* **TC-007**: Rejection of Invalid Bearer Token.
* **TC-008**: Final Verification Audit Logging for Authenticated Calls.

---

### 2. Test Cases

#### TC-001: Successful Authorization via API Key Header
* **Description:** Verify `HTTP_CallWithApiKey` sends `X-API-Key` and receives HTTP 200.
* **Preconditions:** Mock auth server active.
* **Execution Steps:** Test `HTTP_CallWithApiKey` node.
* **Expected Result:** HTTP 200 with `status: "AUTHORIZED"`.
* **Priority:** High

#### TC-002: Rejection of Request Missing API Key Header
* **Description:** Verify mock server returns 401 when header is absent.
* **Preconditions:** Mock auth server active.
* **Execution Steps:** Send GET request to `/mock/protected/resource` without headers.
* **Expected Result:** HTTP 401 Unauthorized.
* **Priority:** High

#### TC-003: In-Memory Token Expiration Evaluation
* **Description:** Verify `Code_CheckTokenExpiry` evaluates `needsRefresh: true` when cache is empty.
* **Preconditions:** Clean execution state.
* **Execution Steps:** Execute `Code_CheckTokenExpiry`.
* **Expected Result:** `hasToken` is `false`, `needsRefresh` is `true`.
* **Priority:** High

#### TC-004: Automated Token Exchange
* **Description:** Verify `HTTP_RefreshAuthToken` obtains fresh JWT from mock auth endpoint.
* **Preconditions:** TC-003 passed.
* **Execution Steps:** Execute `HTTP_RefreshAuthToken`.
* **Expected Result:** Emits `access_token` string beginning with `jwt_mock_`.
* **Priority:** High

#### TC-005: Token Caching and Reuse
* **Description:** Verify subsequent execution bypasses token refresh step.
* **Preconditions:** TC-004 completed.
* **Execution Steps:** Run branch 1 a second time within 60 seconds.
* **Expected Result:** `IF_TokenIsExpired` routes to False; `HTTP_RefreshAuthToken` is bypassed.
* **Priority:** High

#### TC-006: Successful Authorization via Bearer Token
* **Description:** Verify `HTTP_CallWithBearerToken` authorizes using fresh JWT.
* **Preconditions:** None.
* **Execution Steps:** Execute `HTTP_CallWithBearerToken`.
* **Expected Result:** HTTP 200 with `status: "AUTHORIZED"`.
* **Priority:** High

#### TC-007: Rejection of Invalid Bearer Token
* **Description:** Verify mock server rejects unrecognized Bearer tokens.
* **Preconditions:** Mock auth server active.
* **Execution Steps:** Send GET with `Authorization: Bearer invalid_token`.
* **Expected Result:** HTTP 401 Unauthorized.
* **Priority:** Medium

#### TC-008: Final Verification Audit Logging
* **Description:** Verify `Code_AuditAuthSuccess` records successful authentication event.
* **Preconditions:** Full run completed.
* **Execution Steps:** Inspect `Code_AuditAuthSuccess` output.
* **Expected Result:** Emits `event: "API_AUTHENTICATION_VERIFIED"` with timestamp.
* **Priority:** High
