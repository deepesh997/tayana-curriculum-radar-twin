# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 10: Operational Data Management with Google Sheets

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Successful Reading of Mock Google Sheets Inventory Rows.
* **TC-002**: Verification of SKU Lookup and Stock Balance Reconciliation.
* **TC-003**: In-Stock Order Fulfillment with Accurate Stock Deduction.
* **TC-004**: Inventory Row Update (`PUT /mock/sheets/inventory`).
* **TC-005**: Transaction Row Append to Orders Sheet (`POST /mock/sheets/orders`).
* **TC-006**: Automated Low-Stock Reorder Threshold Alert Generation.
* **TC-007**: Stockout Order Rejection and Logging without Inventory Mutation.
* **TC-008**: Final Fulfillment Audit Logging.

---

### 2. Test Cases

#### TC-001: Reading Inventory Rows
* **Description:** Verify `HTTP_GetInventoryRows` returns tabular rows containing `SKU` and `StockOnHand`.
* **Preconditions:** Mock sheets server active.
* **Execution Steps:** Execute `HTTP_GetInventoryRows`.
* **Expected Result:** Emits array containing at least 3 SKU records.
* **Priority:** High

#### TC-002: SKU Lookup and Reconciliation
* **Description:** Verify `Code_ReconcileStock` matches order SKU to inventory record.
* **Preconditions:** TC-001 passed.
* **Execution Steps:** Inspect `Code_ReconcileStock` output for `ORD-7001`.
* **Expected Result:** Correctly extracts `previousStock: 25` and computes `newStock: 23`.
* **Priority:** High

#### TC-003: In-Stock Order Fulfillment
* **Description:** Verify order with sufficient stock routes to `HTTP_UpdateInventoryRow`.
* **Preconditions:** None.
* **Execution Steps:** Check `IF_HasSufficientStock` for `ORD-7001`.
* **Expected Result:** Routes to True branch.
* **Priority:** High

#### TC-004: Inventory Row Update
* **Description:** Verify PUT request updates inventory balance in spreadsheet.
* **Preconditions:** None.
* **Execution Steps:** Inspect payload sent to `HTTP_UpdateInventoryRow`.
* **Expected Result:** Body contains `sku: "SKU-KB-01"` and `newStock: 23`.
* **Priority:** High

#### TC-005: Transaction Row Append
* **Description:** Verify fulfilled order is appended to orders ledger.
* **Preconditions:** None.
* **Execution Steps:** Inspect payload sent to `HTTP_AppendOrderLedger`.
* **Expected Result:** Body contains `orderId: "ORD-7001"` and `totalPrice: 179.98`.
* **Priority:** High

#### TC-006: Low-Stock Reorder Threshold Alert
* **Description:** Verify stock dropping $\le$ reorder point triggers procurement alert.
* **Preconditions:** `ORD-7002` reduces stock to 4 (threshold is 5).
* **Execution Steps:** Inspect `Code_BuildReorderAlert` output.
* **Expected Result:** Node emits `alert: "PROCUREMENT_LOW_STOCK_ALERT"` for `SKU-MO-02`.
* **Priority:** High

#### TC-007: Stockout Order Rejection
* **Description:** Verify order exceeding on-hand stock is rejected.
* **Preconditions:** `ORD-7003` requests 5 units of `SKU-DS-03` (1 on hand).
* **Execution Steps:** Check execution path for `ORD-7003`.
* **Expected Result:** Routes to `Log_StockoutRejection`; no PUT/POST calls made.
* **Priority:** High

#### TC-008: Final Fulfillment Audit Logging
* **Description:** Verify `Code_AuditSummary` records fulfilled order details.
* **Preconditions:** Full run.
* **Execution Steps:** Inspect `Code_AuditSummary` output.
* **Expected Result:** Node outputs `event: "ORDER_FULFILLED_AND_LOGGED"`.
* **Priority:** Medium
