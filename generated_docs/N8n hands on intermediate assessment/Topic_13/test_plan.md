# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 13: Error Handling, Retries & Recovery Strategies

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_13/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_13/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_13/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Global Error Trigger Activation upon Uncaught Exception.
* **TC-002**: Extraction of Failed Node Name and Execution Diagnostic URL.
* **TC-003**: Preservation of Unmutated Original Input Payload.
* **TC-004**: Persistence of Event Record into Dead Letter Queue (DLQ).
* **TC-005**: Transient Error Classification on Timeout (`ETIMEDOUT`).
* **TC-006**: Automated Replay Task Scheduling with Exponential Backoff Delay.
* **TC-007**: Permanent Error Classification on Schema Violation (`VALIDATION_ERROR`).
* **TC-008**: Non-Retry Quarantine and SRE Escalation for Permanent Errors.

---

### 2. Test Cases

#### TC-001: Global Error Trigger Activation
* **Description:** Verify `Error_Trigger` fires when a node throws an exception.
* **Preconditions:** Node throws simulated error.
* **Execution Steps:** Execute `Code_ExecuteRiskyProcess`.
* **Expected Result:** `Error_Trigger` intercepts crash immediately.
* **Priority:** High

#### TC-002: Extraction of Failed Node Name
* **Description:** Verify `Code_ExtractDiagnostics` accurately identifies failing node.
* **Preconditions:** TC-001 passed.
* **Execution Steps:** Inspect `failedNodeName` in diagnostic output.
* **Expected Result:** Evaluates to `"Code_ExecuteRiskyProcess"`.
* **Priority:** High

#### TC-003: Preservation of Input Payload
* **Description:** Verify `originalPayload` contains order ID and amount.
* **Preconditions:** None.
* **Execution Steps:** Check `originalPayload` in `Code_ExtractDiagnostics`.
* **Expected Result:** Contains `orderId: "ORD-9901"`.
* **Priority:** High

#### TC-004: DLQ Record Persistence
* **Description:** Verify record is written to `staticData.dlqStore`.
* **Preconditions:** None.
* **Execution Steps:** Check output of `Code_PersistToDLQ`.
* **Expected Result:** Contains generated `dlqId` starting with `DLQ-`.
* **Priority:** High

#### TC-005: Transient Error Classification
* **Description:** Verify `ETIMEDOUT` error is tagged `TRANSIENT`.
* **Preconditions:** Error message contains timeout string.
* **Execution Steps:** Inspect `classification` property in `Code_PersistToDLQ`.
* **Expected Result:** `classification` equals `"TRANSIENT"`.
* **Priority:** High

#### TC-006: Automated Replay Scheduling
* **Description:** Verify transient error routes to `Code_ScheduleReplay`.
* **Preconditions:** TC-005 passed.
* **Execution Steps:** Inspect output of `Code_ScheduleReplay`.
* **Expected Result:** `action` equals `"TRANSIENT_REPLAY_SCHEDULED"` with `backoffDelaySeconds: 10`.
* **Priority:** High

#### TC-007: Permanent Error Classification
* **Description:** Verify schema validation error is tagged `PERMANENT`.
* **Preconditions:** Set scenario to `permanent_schema_error`.
* **Execution Steps:** Execute workflow with validation error.
* **Expected Result:** `classification` equals `"PERMANENT"`, `isRecoverable` is `false`.
* **Priority:** High

#### TC-008: Quarantine and Escalation for Permanent Errors
* **Description:** Verify permanent error routes to `Code_EscalateIncident`.
* **Preconditions:** TC-007 passed.
* **Execution Steps:** Inspect output of `Code_EscalateIncident`.
* **Expected Result:** Emits `action: "PERMANENT_INCIDENT_ESCALATED"` with SRE instructions.
* **Priority:** High
