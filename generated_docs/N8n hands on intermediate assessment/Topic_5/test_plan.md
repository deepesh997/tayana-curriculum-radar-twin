# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 5: Loop Processing, Pagination & Rate-Limited Batching

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_5/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_5/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_5/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Verification of Mock Paginated API Multi-Page Output.
* **TC-002**: Pagination Loop Increments `currentPage` Correctly.
* **TC-003**: Pagination Loop Exits Cleanly on Empty Page.
* **TC-004**: Consolidation of 23 Total Records across 3 Data Pages.
* **TC-005**: Split in Batches Partitioning into Groups of 5.
* **TC-006**: Rate-Limit Delay Enforcement via Wait Node.
* **TC-007**: Fault Isolation via Continue On Fail on Bad Email Record.
* **TC-008**: Final Batch Summary Generation from Done Output.

---

### 2. Test Cases

#### TC-001: Verification of Mock Paginated API Output
* **Description:** Verify mock API returns 10 items for page 1 and 0 for page 4.
* **Preconditions:** Mock server active.
* **Execution Steps:** Query `/mock/api/users?page=1` and `/mock/api/users?page=4`.
* **Expected Result:** Page 1 returns 10 items; page 4 returns empty array `[]`.
* **Priority:** High

#### TC-002: Pagination Loop Counter Increment
* **Description:** Verify `Code_AccumulatePage` increments page number sequentially.
* **Preconditions:** None.
* **Execution Steps:** Check `currentPage` across passes 1 through 3.
* **Expected Result:** Passes evaluate to 2, 3, and 4.
* **Priority:** High

#### TC-003: Pagination Loop Clean Exit
* **Description:** Verify `IF_HasMorePages` branches to False when page size is 0.
* **Preconditions:** None.
* **Execution Steps:** Observe branch behavior on pass 4.
* **Expected Result:** Routes to `Code_PrepareDataset`.
* **Priority:** High

#### TC-004: Consolidation of Total Records
* **Description:** Verify `Code_PrepareDataset` outputs all 23 records as distinct items.
* **Preconditions:** Paging loop completed.
* **Execution Steps:** Check item count of `Code_PrepareDataset`.
* **Expected Result:** Exactly 23 items emitted.
* **Priority:** High

#### TC-005: Split in Batches Partitioning
* **Description:** Verify items are released in chunks of 5.
* **Preconditions:** None.
* **Execution Steps:** Inspect `Split_In_Batches` loop iterations.
* **Expected Result:** 5 iterations executed (4 batches of 5, 1 batch of 3).
* **Priority:** High

#### TC-006: Rate-Limit Delay Enforcement
* **Description:** Verify 2-second pause occurs between batch dispatches.
* **Preconditions:** Workflow execution in progress.
* **Execution Steps:** Check execution timestamp differences between consecutive batches.
* **Expected Result:** Time difference is $\ge$ 2000ms.
* **Priority:** Medium

#### TC-007: Fault Isolation via Continue On Fail
* **Description:** Verify bad email on User 13 does not crash batch 3.
* **Preconditions:** None.
* **Execution Steps:** Check batch 3 execution log for User 13.
* **Expected Result:** HTTP node logs error but execution continues to completion.
* **Priority:** High

#### TC-008: Final Batch Summary Generation
* **Description:** Verify `Code_BuildExecutionSummary` fires once all batches are done.
* **Preconditions:** All batches processed.
* **Execution Steps:** Inspect output of `Code_BuildExecutionSummary`.
* **Expected Result:** Node emits `status: "SYNC_AND_DISPATCH_COMPLETE"`.
* **Priority:** High
