# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 14: Sub-Workflows, Debugging & Production Readiness

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_14/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_14/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_14/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Verification of Tax Calculation Sub-Workflow in Isolation.
* **TC-002**: Contract Enforcement on Missing State in Tax Sub-Workflow.
* **TC-003**: Dynamic Regional Tax Calculation Accuracy (NY 8.875%).
* **TC-004**: Payment Sub-Workflow Execution and Charge ID Generation.
* **TC-005**: Parent-to-Child Data Passing via `Execute Workflow` Node.
* **TC-006**: Child-to-Parent Data Return and Attribute Merging.
* **TC-007**: Sequential Orchestration of Tax and Payment Sub-Workflows.
* **TC-008**: Final Master Orchestration Summary Generation.

---

### 2. Test Cases

#### TC-001: Tax Sub-Workflow in Isolation
* **Description:** Verify Tax Sub-Workflow executes standalone via `Exec_Workflow_Trigger`.
* **Preconditions:** Child canvas opened.
* **Execution Steps:** Test node with `{ state: "CA", subtotal: 100 }`.
* **Expected Result:** Emits `taxAmount: 9.25`, `grandTotal: 109.25`.
* **Priority:** High

#### TC-002: Tax Contract Enforcement
* **Description:** Verify missing state parameter throws explicit contract error.
* **Preconditions:** None.
* **Execution Steps:** Test Tax Sub-Workflow with `{ subtotal: 100 }`.
* **Expected Result:** Throws `CONTRACT_VIOLATION: Missing required parameter 'state'`.
* **Priority:** High

#### TC-003: Dynamic Regional Tax Calculation (NY)
* **Description:** Verify New York state tax computation on $1,200 subtotal.
* **Preconditions:** Sub-workflow active.
* **Execution Steps:** Query Tax sub-workflow with state NY.
* **Expected Result:** `taxAmount` equals `106.50`.
* **Priority:** High

#### TC-004: Payment Sub-Workflow Execution
* **Description:** Verify Payment sub-workflow returns `paymentStatus: "CHARGED"`.
* **Preconditions:** None.
* **Execution Steps:** Test Payment Sub-Workflow with `{ amount: 1306.50, orderId: "ORD-M-5001" }`.
* **Expected Result:** Charge ID begins with `ch_sub_`.
* **Priority:** High

#### TC-005: Parent-to-Child Data Passing
* **Description:** Verify Master Orchestrator sends order payload into `Execute_TaxSubWorkflow`.
* **Preconditions:** Master canvas opened.
* **Execution Steps:** Step through `Execute_TaxSubWorkflow`.
* **Expected Result:** Input received in child matches caller payload.
* **Priority:** High

#### TC-006: Child-to-Parent Return and Merging
* **Description:** Verify `Code_MergeTaxTotals` combines parent order attributes with tax return.
* **Preconditions:** TC-005 passed.
* **Execution Steps:** Inspect `Code_MergeTaxTotals` output.
* **Expected Result:** Contains both `customerEmail` and `taxAmount`.
* **Priority:** High

#### TC-007: Sequential Orchestration
* **Description:** Verify Payment Sub-Workflow executes only after Tax Sub-Workflow resolves.
* **Preconditions:** None.
* **Execution Steps:** Inspect execution timeline in n8n execution history.
* **Expected Result:** Tax step completes before Payment step begins.
* **Priority:** High

#### TC-008: Master Orchestration Summary
* **Description:** Verify `Code_BuildOrchestratorSummary` produces final confirmation record.
* **Preconditions:** Full run.
* **Execution Steps:** Inspect final output.
* **Expected Result:** Emits `orchestratorStatus: "ORDER_ORCHESTRATION_COMPLETED"`.
* **Priority:** High
