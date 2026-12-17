# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 15: Production-Ready Business Automation Capstone

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Level 2 - Topic 15 - Production-Ready Business Automation Capstone |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Test Objectives

This test plan covers **four test phases** reflecting the professional software development lifecycle:
1.  **Unit Tests** — each child flow tested independently.
2.  **Integration Tests** — the main orchestrator tested end-to-end across multiple scenarios.
3.  **Recovery Tests** — error queue and recovery flow behavior.
4.  **Deployment Tests** — solution export and production import verification.

Tests confirm that the solution meets all functional requirements, non-functional requirements, and production readiness criteria.

---

### 3. Preconditions

| # | Precondition | Expected State |
| :--- | :--- | :--- |
| 1 | All SharePoint lists and library created | `ExpenseReceipts`, `ExpenseRegister`, `SystemAuditLog`, `OperationsDashboard`, `ErrorQueue` visible |
| 2 | `OperationsDashboard` seed item created | One item with today's date and all count fields = 0 |
| 3 | SharePoint Online `Expenses` table created | Table accessible via SharePoint Online connector |
| 4 | Dataverse `pa_ExpenseRecords` table created | Table visible in Dataverse environment |
| 5 | All 3 Environment Variables created | `ExpenseApprovalThreshold=500`, `ManagerEmailAddress=your email`, `BudgetAPIEndpoint=jsonplaceholder URL` |
| 6 | All 6 flows inside `ExpenseAutomationSolution` and saved | No designer errors; all flows visible in solution |
| 7 | AI Builder credits available | ≥ 15 credits for full test suite |
| 8 | Sample receipt PDFs prepared | 3 files: valid low-value, valid high-value, poor-quality scan |

---

### 4. Phase 1 — Unit Tests (Child Flows)

---

#### TC-001: CF_ValidateExpense — Valid Expense

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-001 |
| **Requirement** | FR-004 |
| **Test Type** | Unit Test — Child Flow |
| **Objective** | Confirm the child flow returns `IsValid = true` for a valid expense |

**Steps:**
1.  Open `CF_ValidateExpense` → **Test → Manually**.
2.  Enter: `Total = 150`, `Category = Meals`.
3.  Run and inspect output.

**Expected Result:** `IsValid = true`, `FailReason = Expense is valid.`

---

#### TC-002: CF_ValidateExpense — Amount Exceeds Limit

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-002 |
| **Requirement** | FR-004 |
| **Test Type** | Unit Test — Child Flow (Negative) |
| **Objective** | Confirm the child flow returns `IsValid = false` when amount exceeds $2,000 |

**Steps:**
1.  Test `CF_ValidateExpense` with `Total = 2500`, `Category = Travel`.

**Expected Result:** `IsValid = false`, `FailReason` contains `amount out of range`.

---

#### TC-003: CF_ValidateExpense — Invalid Category

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-003 |
| **Requirement** | FR-004 |
| **Test Type** | Unit Test — Child Flow (Negative) |
| **Objective** | Confirm the child flow returns `IsValid = false` for an unapproved category |

**Steps:**
1.  Test `CF_ValidateExpense` with `Total = 200`, `Category = Entertainment`.

**Expected Result:** `IsValid = false`, `FailReason` contains `category not approved`.

---

#### TC-004: CF_LogAuditEntry — Creates SystemAuditLog Item

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-004 |
| **Requirement** | FR-009 |
| **Test Type** | Unit Test — Child Flow |
| **Objective** | Confirm CF_LogAuditEntry creates one SystemAuditLog item |

**Steps:**
1.  Test `CF_LogAuditEntry` manually with: `StageName=Unit Test`, `Status=OK`, `Notes=Test entry`, `FlowRunID=TEST-001`.
2.  Open `SystemAuditLog` on SharePoint.

**Expected Result:** New item in `SystemAuditLog` with all four fields populated and `Timestamp` = current UTC time.

---

#### TC-005: CF_SendExpenseNotification — Email Delivered

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-005 |
| **Requirement** | FR-012 |
| **Test Type** | Unit Test — Child Flow |
| **Objective** | Confirm the notification child flow delivers an email and returns `NotificationStatus = Sent` |

**Steps:**
1.  Test `CF_SendExpenseNotification` with: `RecipientEmail` = your M365 email, `Subject = Unit Test Email`, `Body = Test body.`
2.  Check email inbox.

**Expected Result:** Email received; flow output `NotificationStatus = Sent`.

---

### 5. Phase 2 — Integration Tests (Main Orchestrator)

---

#### TC-006: Happy Path — Low-Value Expense (Auto-Approved)

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-006 |
| **Requirement** | FR-001–FR-009, FR-015 |
| **Test Type** | End-to-End Integration Test |
| **Objective** | Full pipeline with a valid, low-value receipt that auto-approves |

**Steps:**
1.  Upload a valid receipt PDF showing a `Meals` expense of `$45.00`.
2.  Wait up to 5 minutes.
3.  Check: `ExpenseRegister`, `SystemAuditLog`, `OperationsDashboard`, SharePoint `Expenses` table, Dataverse `pa_ExpenseRecords`, and email inbox.

**Expected Result:**
*   `ExpenseRegister`: New item with `Status = Approved`, `Total = 45.00`, `Category = Meals`.
*   SharePoint `Expenses` table: New row with correct values.
*   Dataverse `pa_ExpenseRecords`: New row with matching data.
*   `SystemAuditLog`: Entries for all stages: AI Extraction, Validation, Budget Check, Acknowledgement Sent, Pipeline Complete.
*   `OperationsDashboard`: `TotalRuns` incremented by 1; `Successful` incremented by 1.
*   No approval request email sent to manager.
*   Acknowledgement email and final notification email received.

---

#### TC-007: Happy Path — High-Value Expense (Manager Approval — Approved)

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-007 |
| **Requirement** | FR-006, FR-007, FR-008, FR-010 |
| **Test Type** | End-to-End Integration Test (Approval Path) |
| **Objective** | Confirm a receipt above $500 triggers manager approval and posts on approval |

**Steps:**
1.  Upload a receipt showing a `Travel` expense of `$850.00`.
2.  When the approval email arrives, click **Approve**.
3.  After the flow resumes, check all data stores.

**Expected Result:**
*   Manager approval request email received with receipt details.
*   After approval: `ExpenseRegister` item with `Status = Approved`; SharePoint and Dataverse records created.
*   `SystemAuditLog`: Includes entry for `Manager Approval Request` stage.
*   `OperationsDashboard`: Updated.

---

#### TC-008: Manager Rejection Path

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-008 |
| **Requirement** | FR-006, FR-011 |
| **Test Type** | Integration Test (Rejection Path) |
| **Objective** | Confirm manager rejection updates registry and sends rejection notification |

**Steps:**
1.  Upload a receipt for `$620.00` (above threshold).
2.  When the approval email arrives, click **Reject**.
3.  After the flow resumes, check `ExpenseRegister` and email inbox.

**Expected Result:**
*   `ExpenseRegister`: No approved item. `ErrorQueue` or rejected entry logged.
*   No duplicate or Dataverse records created.
*   Rejection notification email sent.
*   `OperationsDashboard`: `Failed` count incremented.

---

#### TC-009: Validation Failure — Amount Exceeds Policy Limit

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-009 |
| **Requirement** | FR-004, FR-011 |
| **Test Type** | Integration Test (Policy Failure) |
| **Objective** | Confirm receipts with amounts > $2,000 are rejected by validation child flow |

**Steps:**
1.  Upload a receipt showing `$2,500.00` under any category.
2.  After the run, check `ErrorQueue` and email inbox.

**Expected Result:**
*   `CF_ValidateExpense` returns `IsValid = false`.
*   No approval step triggered.
*   `ErrorQueue` item created with `FailureStage = Validation`.
*   Rejection notification sent.
*   No duplicate or Dataverse records created.

---

#### TC-010: Low-Confidence AI Extraction Routed to Error Queue

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-010 |
| **Requirement** | FR-003 |
| **Test Type** | Integration Test (AI Confidence Failure) |
| **Objective** | Confirm a blurry/low-quality receipt is routed to ErrorQueue |

**Steps:**
1.  Upload a very low-quality, blurred receipt image (JPEG).
2.  After the run, check `ErrorQueue`.

**Expected Result:**
*   `Check AI Confidence` → No branch.
*   `ErrorQueue` item created: `FailureStage = AI Extraction`, `RetryStatus = Pending`.
*   No duplicate, Dataverse, or `ExpenseRegister` records created.

---

#### TC-011: Environment Variable Usage Verified

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-011 |
| **Requirement** | FR-015, NFR-001 |
| **Test Type** | Security / Configuration Test |
| **Objective** | Confirm no hardcoded values exist in flow action fields |

**Steps:**
1.  Open `CAP_ExpenseOrchestrator` in the designer.
2.  Inspect the HTTP action URI field.
3.  Inspect the Approval threshold Condition right-side value.
4.  Inspect the notification email `To` field.

**Expected Result:**
*   HTTP URI: `parameters('BudgetAPIEndpoint')` (no literal URL).
*   Threshold: `parameters('ExpenseApprovalThreshold')` (no literal `500`).
*   Email: `parameters('ManagerEmailAddress')` (no literal email address).

---

#### TC-012: SystemAuditLog Has Entries for All Stages

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-012 |
| **Requirement** | FR-009, NFR-003 |
| **Test Type** | Audit Verification |
| **Objective** | Confirm SystemAuditLog contains a per-stage entry for a full run |

**Steps:**
1.  After TC-006, open `SystemAuditLog` and filter by `FlowRunID` matching the TC-006 run.

**Expected Result:** Items exist for: `AI Extraction`, `Validation`, `Budget Check`, `Acknowledgement Sent`, `SharePoint Insert`, `Dataverse Sync`, `Pipeline Complete` — each with a UTC `Timestamp`.

---

#### TC-013: OperationsDashboard Updated After Every Run

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-013 |
| **Requirement** | FR-010, NFR-004 |
| **Test Type** | Monitoring Verification |
| **Objective** | Confirm the OperationsDashboard list reflects current run totals within 2 minutes |

**Steps:**
1.  Note `TotalRuns` and `Successful` counts before running TC-006.
2.  Run TC-006.
3.  After the run, refresh `OperationsDashboard`.

**Expected Result:**
*   `TotalRuns` incremented by 1.
*   `Successful` incremented by 1.
*   `LastUpdated` timestamp within 2 minutes of the run completing.

---

### 6. Phase 3 — Recovery Tests

---

#### TC-014: ErrorRecoveryHandler Retries Pending Items

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-014 |
| **Requirement** | FR-013, NFR-003 |
| **Test Type** | Recovery Flow Test |
| **Objective** | Confirm CAP_ErrorRecoveryHandler processes ErrorQueue Pending items |

**Steps:**
1.  Confirm `ErrorQueue` contains at least one item with `RetryStatus = Pending` from TC-010.
2.  Open `CAP_ErrorRecoveryHandler` → **Test → Manually → Run flow**.
3.  After the run, check `ErrorQueue`.

**Expected Result:**
*   The recovery flow run status: **Succeeded**.
*   The `ErrorQueue` item: `RetryCount` incremented by 1; `RetryStatus = Retried`.
*   `CF_SendExpenseNotification` called for each retried item.

---

#### TC-015: ErrorQueue Item Abandoned After 3 Retries

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-015 |
| **Requirement** | FR-013 |
| **Test Type** | Recovery Boundary Test |
| **Objective** | Confirm items with RetryCount ≥ 3 are abandoned and an alert is sent |

**Steps:**
1.  Manually update a test `ErrorQueue` item to `RetryCount = 3`, `RetryStatus = Pending`.
2.  Run `CAP_ErrorRecoveryHandler` manually.
3.  Check the updated item and email inbox.

**Expected Result:**
*   `ErrorQueue` item: `RetryStatus = Abandoned`.
*   Alert email received notifying that the item requires manual intervention.
*   `SystemAuditLog` entry for the abandoned item.

---

#### TC-016: Transient SharePoint Failure Writes to ErrorQueue

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-016 |
| **Requirement** | FR-011, NFR-002 |
| **Test Type** | Error Handling / Resilience Test |
| **Objective** | Confirm a SharePoint insert failure routes to ErrorQueue without dropping the receipt |

**Steps:**
1.  Temporarily change the SharePoint list name in `Insert to SharePoint Expenses` to an invalid name.
2.  Upload a valid, low-value receipt.
3.  After the run, check `ErrorQueue` and `SystemAuditLog`.

**Expected Result:**
*   `Insert to SharePoint Expenses`: **Failed** (invalid table).
*   `ErrorQueue`: New item with `FailureStage = SharePoint Insert`, `RetryStatus = Pending`.
*   `SystemAuditLog`: Entry with `Status = FAIL` and the SharePoint error message in Notes.
*   Receipt NOT silently dropped (NFR-002 verified).
4.  Restore the correct table name.

---

### 7. Phase 4 — Deployment Tests

---

#### TC-017: Solution Exports Successfully as Managed Package

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-017 |
| **Requirement** | FR-016 |
| **Test Type** | Deployment Test |
| **Objective** | Confirm the solution exports as a valid managed .zip package |

**Steps:**
1.  Open Power Automate → Solutions → `ExpenseAutomationSolution`.
2.  Click **Export → As managed → Export**.
3.  Verify the download completes.

**Expected Result:**
*   A `.zip` file is downloaded.
*   File name contains `ExpenseAutomationSolution_1_0_0_0_managed.zip`.
*   File size > 0 bytes.

---

#### TC-018: Solution Imports to Second Environment Without Flow Edits

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-018 |
| **Requirement** | FR-016, NFR-005 |
| **Test Type** | Portability / Deployment Test |
| **Objective** | Confirm the solution deploys to a second environment by only updating Environment Variables — no flow edits required |

**Steps:**
1.  Switch to the production-simulated Power Platform environment.
2.  Import the `.zip` from TC-017.
3.  During import, set all three Environment Variables to new values.
4.  Configure connections using service account credentials.
5.  Activate all flows.
6.  Upload a test receipt to the production environment's `ExpenseReceipts` library.
7.  Check the production environment's `SystemAuditLog` and `ExpenseRegister`.

**Expected Result:**
*   Import completes without errors.
*   All 6 flows appear in the solution (read-only, managed).
*   No flow action fields were edited during or after import.
*   Test receipt processed correctly; `SystemAuditLog` and `ExpenseRegister` contain expected records in the production environment.

---

#### TC-019: Daily Report Flow Delivers Summary Email

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-019 |
| **Requirement** | FR-014 |
| **Test Type** | Scheduled Flow Test |
| **Objective** | Confirm CAP_DailySummaryReport queries the audit log and sends a formatted report |

**Steps:**
1.  Ensure `SystemAuditLog` contains at least 5 entries from today's test runs.
2.  Open `CAP_DailySummaryReport` → **Test → Manually → Run flow**.
3.  Check the configured manager email inbox.

**Expected Result:**
*   Email received with subject containing today's date.
*   Email body shows total audit entries and failure count.
*   Counts match the number of items in `SystemAuditLog` from the past 24 hours.

---

### 8. Production Readiness Checklist Verification

After completing all test cases, verify each production readiness item:

| Category | Checklist Item | Verified By |
| :--- | :--- | :--- |
| **Security** | No hardcoded credentials | TC-011 |
| **Security** | Environment Variables used for all config | TC-011 |
| **Governance** | All connectors in Business DLP group | Manual review |
| **Governance** | Solution packaged as Managed | TC-017 |
| **Reliability** | Configure run-after on all integration points | TC-016 |
| **Reliability** | Every failure path routes to ErrorQueue | TC-010, TC-016 |
| **Recoverability** | Recovery flow retries pending items | TC-014 |
| **Recoverability** | Items abandoned after 3 retries with alert | TC-015 |
| **Observability** | OperationsDashboard updated per run | TC-013 |
| **Observability** | SystemAuditLog has per-stage entries | TC-012 |
| **Portability** | Solution imported without flow edits | TC-018 |
| **Performance** | Pipeline completes < 5 minutes | TC-006 run duration |

---

### 9. Test Execution Summary

| Test ID | Phase | Requirement | Expected Outcome |
| :--- | :--- | :--- | :--- |
| TC-001 | Unit | FR-004 | CF_ValidateExpense: valid input → IsValid=true |
| TC-002 | Unit | FR-004 | CF_ValidateExpense: >$2,000 → IsValid=false |
| TC-003 | Unit | FR-004 | CF_ValidateExpense: invalid category → IsValid=false |
| TC-004 | Unit | FR-009 | CF_LogAuditEntry: SystemAuditLog item created |
| TC-005 | Unit | FR-012 | CF_SendExpenseNotification: email delivered |
| TC-006 | Integration | FR-001–009 | Low-value happy path: auto-approved; dual write; dashboard updated |
| TC-007 | Integration | FR-006–010 | High-value: approval sent; approved → dual write |
| TC-008 | Integration | FR-011 | Manager rejection → registry rejected; no dual write |
| TC-009 | Integration | FR-004 | $2,500 → validation fail → ErrorQueue |
| TC-010 | Integration | FR-003 | Low confidence → AI gate → ErrorQueue |
| TC-011 | Integration | FR-015, NFR-001 | All config via Environment Variables; no hardcoded values |
| TC-012 | Integration | FR-009, NFR-003 | SystemAuditLog has per-stage entries for a full run |
| TC-013 | Integration | FR-010, NFR-004 | Dashboard updated within 2 minutes |
| TC-014 | Recovery | FR-013, NFR-003 | Recovery flow retries ErrorQueue Pending items |
| TC-015 | Recovery | FR-013 | RetryCount ≥ 3 → Abandoned + alert email |
| TC-016 | Recovery | FR-011, NFR-002 | SharePoint failure → ErrorQueue; no silent drop |
| TC-017 | Deployment | FR-016 | Managed solution .zip exports successfully |
| TC-018 | Deployment | NFR-005 | Import to new environment; zero flow edits; smoke test passes |
| TC-019 | Deployment | FR-014 | Daily report email received with correct counts |

---

### 10. References
*   [AI Builder – Receipt Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-receipt-processing)
*   [Power Automate Approvals Documentation](https://learn.microsoft.com/en-us/power-automate/modern-approvals)
*   [Environment Variables in Power Platform](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Power Platform ALM – Managed Solutions](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm)
*   [DLP Policies in Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Run a Child Flow](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [Power Platform Center of Excellence Starter Kit](https://learn.microsoft.com/en-us/power-platform/guidance/coe/starter-kit)
