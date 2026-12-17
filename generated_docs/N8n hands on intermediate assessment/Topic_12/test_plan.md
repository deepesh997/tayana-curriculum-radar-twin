# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 12: Communication, Alerts & Workflow Notifications

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Severity Classification for P1 Critical Incident (High User Impact).
* **TC-002**: Severity Classification for P2 Major Incident (Production Resource Warning).
* **TC-003**: Severity Classification for P3 Minor Incident (Staging Warning).
* **TC-004**: Immediate Dispatch of First-Occurrence Critical Incident.
* **TC-005**: Suppression of Repetitive Incident within 5-Minute Cooldown Window.
* **TC-006**: Slack Block Kit Payload Syntax Validation.
* **TC-007**: Multi-Channel Channel Separation (`#critical-incidents` vs `#dev-alerts`).
* **TC-008**: Non-Interruptive Digest Staging for P3 Incidents.

---

### 2. Test Cases

#### TC-001: P1 Critical Classification
* **Description:** Verify incident with `impactedUsers: 240` evaluates to `P1_CRITICAL`.
* **Preconditions:** Mock incident stream active.
* **Execution Steps:** Check `Code_EvaluateSeverityAndThrottle` output for `INC-8801`.
* **Expected Result:** `severity` equals `"P1_CRITICAL"`.
* **Priority:** High

#### TC-002: P2 Major Classification
* **Description:** Verify production CPU warning evaluates to `P2_MAJOR`.
* **Preconditions:** None.
* **Execution Steps:** Check `Code_EvaluateSeverityAndThrottle` output for `INC-8803`.
* **Expected Result:** `severity` equals `"P2_MAJOR"`.
* **Priority:** Medium

#### TC-003: P3 Minor Classification
* **Description:** Verify staging warning evaluates to `P3_MINOR`.
* **Preconditions:** None.
* **Execution Steps:** Check output for `INC-8804`.
* **Expected Result:** `severity` equals `"P3_MINOR"`.
* **Priority:** Low

#### TC-004: First-Occurrence Immediate Dispatch
* **Description:** Verify `INC-8801` sets `shouldAlert: true`.
* **Preconditions:** Clean execution cache.
* **Execution Steps:** Test `INC-8801`.
* **Expected Result:** `shouldAlert` is `true`, routes to Slack Block Kit builder.
* **Priority:** High

#### TC-005: Duplicate Alert Suppression
* **Description:** Verify `INC-8802` sharing identical signature is suppressed.
* **Preconditions:** `INC-8801` executed within 5 minutes.
* **Execution Steps:** Test `INC-8802`.
* **Expected Result:** `shouldAlert` is `false`, routes to `Log_SuppressedAlert`.
* **Priority:** High

#### TC-006: Slack Block Kit Syntax Validation
* **Description:** Verify `Code_BuildP1BlockKit` constructs valid Block Kit JSON with `header` and `fields`.
* **Preconditions:** None.
* **Execution Steps:** Inspect `dispatchPayload` output.
* **Expected Result:** Contains `blocks` array with `type: "header"` and `type: "section"`.
* **Priority:** High

#### TC-007: Channel Separation
* **Description:** Verify P1 routes to `#critical-incidents` and P2 routes to `#dev-alerts`.
* **Preconditions:** None.
* **Execution Steps:** Check `channel` property in both dispatch payloads.
* **Expected Result:** P1 has `#critical-incidents`; P2 has `#dev-alerts`.
* **Priority:** Medium

#### TC-008: Non-Interruptive Digest Staging
* **Description:** Verify P3 does not trigger an HTTP POST to Slack.
* **Preconditions:** None.
* **Execution Steps:** Inspect execution trace for `INC-8804`.
* **Expected Result:** Routes to `Code_StageInDigestQueue`; skips `HTTP_PostToMockSlack`.
* **Priority:** Medium
