# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 11: Database Design for Automation (SQLite, PostgreSQL & MySQL)

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Relational Schema Initialization and Constraint Validation.
* **TC-002**: Parameterized Parent Order Header Insert.
* **TC-003**: Parameterized Child Line Item Batch Insert with Foreign Key Association.
* **TC-004**: Check Constraint Verification for Customer Credit Limit.
* **TC-005**: Successful Commit and Balance Update when Within Credit Limit.
* **TC-006**: Rollback Execution and Orphan Cleanup when Credit Limit Exceeded.
* **TC-007**: Relational Multi-Table SQL JOIN Query Assembly.
* **TC-008**: Final Audit Trail Verification for Committed Transactions.

---

### 2. Test Cases

#### TC-001: Schema Initialization
* **Description:** Verify `Code_InitRelationalDB` sets up `customers`, `orders`, and `order_items`.
* **Preconditions:** None.
* **Execution Steps:** Test `Code_InitRelationalDB`.
* **Expected Result:** Emits `status: "DATABASE_INITIALIZED"` with 3 defined tables.
* **Priority:** High

#### TC-002: Parent Order Header Insert
* **Description:** Verify `Code_InsertOrderHeader` stores header with calculated total.
* **Preconditions:** TC-001 passed.
* **Execution Steps:** Check `orderHeader` in `Code_InsertOrderHeader` output.
* **Expected Result:** Total amount equals `1490.00`, status is `PENDING_COMMIT`.
* **Priority:** High

#### TC-003: Child Line Item Batch Insert with Foreign Key
* **Description:** Verify line items reference the parent `orderId`.
* **Preconditions:** TC-002 passed.
* **Execution Steps:** Inspect `insertedItems` in `Code_InsertOrderItems`.
* **Expected Result:** Both items contain matching `orderId`.
* **Priority:** High

#### TC-004: Credit Limit Constraint Evaluation
* **Description:** Verify balance check logic calculates projected customer balance.
* **Preconditions:** None.
* **Execution Steps:** Inspect customer balance update logic.
* **Expected Result:** Projected balance evaluated against `creditLimit`.
* **Priority:** High

#### TC-005: Successful Commit within Credit Limit
* **Description:** Verify `CUST-001` order commits successfully.
* **Preconditions:** Order total `$1,490.00`.
* **Execution Steps:** Test `Code_UpdateCustomerBalance` for `CUST-001`.
* **Expected Result:** `isCommitted` is `true`, customer balance updated to `$2,690.00`.
* **Priority:** High

#### TC-006: Rollback on Credit Limit Breach
* **Description:** Verify `CUST-002` order exceeding limit triggers rollback.
* **Preconditions:** Set customer to `CUST-002`.
* **Execution Steps:** Run workflow for `CUST-002`.
* **Expected Result:** `isCommitted: false`, flow diverts to `Log_RollbackIncident`, pending records removed.
* **Priority:** High

#### TC-007: Relational Multi-Table JOIN Query
* **Description:** Verify `Code_QueryFullOrderJoin` unites customer, order, and line items.
* **Preconditions:** TC-005 passed.
* **Execution Steps:** Inspect output of `Code_QueryFullOrderJoin`.
* **Expected Result:** Object contains customer name, order status, and item array.
* **Priority:** High

#### TC-008: Final Audit Trail Verification
* **Description:** Verify `Code_FinalTransactionAudit` emits master audit log.
* **Preconditions:** Full run.
* **Execution Steps:** Inspect final audit output.
* **Expected Result:** `auditEvent: "ACID_TRANSACTION_COMMITTED"`.
* **Priority:** Medium
