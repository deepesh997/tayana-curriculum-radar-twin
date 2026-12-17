# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 14: Build an End-to-End Enterprise Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Level 2 - Topic 14 - Build an End-to-End Enterprise Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Test Objectives

This test plan verifies that the **End-to-End Enterprise Integration Workflow** (the Level 2 capstone) meets all functional and non-functional requirements across both flows. Tests confirm that:
*   The main orchestrator correctly sequences all nine integration stages.
*   Each decision gate (confidence, PO match, approval threshold) routes correctly.
*   The approval workflow delivers requests to the manager and processes responses correctly.
*   Approved invoices are written to both Dataverse and SharePoint.
*   Every stage produces an audit log entry.
*   Every run produces a `PipelineRunLog` entry.
*   The daily report flow queries the run log and delivers the summary email.
*   Integration failures are caught without silently dropping invoices.

---

### 3. Preconditions

| # | Precondition | Expected State |
| :--- | :--- | :--- |
| 1 | SharePoint library `VendorInvoices` created | Accessible on developer SharePoint site |
| 2 | SharePoint list `InvoiceRegistry` created with all 7 columns | List visible with correct column types |
| 3 | SharePoint list `PipelineRunLog` created with all 6 columns | List visible with correct column types |
| 4 | OneDrive folder `/PowerAutomateWork/AuditLogs/` created | Folder exists (file created on first run) |
| 5 | SharePoint Online `PurchaseOrders` table populated with 2+ test rows | Rows for `Leanne Graham` and `Contoso Supplies Ltd.` present |
| 6 | Dataverse table `pa_ApprovedInvoices` created with all columns | Table accessible in developer environment |
| 7 | Both flows created inside `EnterpriseInvoiceSolution` and saved | Both flows visible in solution without designer errors |
| 8 | AI Builder credits available (≥ 10) | Confirmed in AI Builder credit usage summary |
| 9 | Premium licenses active | SharePoint Online, Dataverse, HTTP, AI Builder actions available |
| 10 | Sample invoice PDFs prepared | At least 2: one matching vendor (Leanne Graham, $3,200), one high-value (Contoso Supplies Ltd., $7,500) |

---

### 4. Test Cases — Main Orchestrator

---

#### TC-001: Verify Flow Triggers on Invoice Upload

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-001 |
| **Requirement** | FR-001 |
| **Test Type** | Functional Test |
| **Objective** | Confirm `EI_VendorInvoiceOrchestrator` triggers automatically when an invoice is uploaded |

**Steps:**
1.  Upload `sample_invoice_test.pdf` to the SharePoint `VendorInvoices` library.
2.  Open Power Automate → **My flows** → `EI_VendorInvoiceOrchestrator` → **Run history**.
3.  Wait up to 3 minutes.

**Expected Result:** A new run entry appears within 3 minutes. The run was triggered automatically (not manually).

---

#### TC-002: Verify AI Builder Extracts Invoice Fields

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-002 |
| **Requirement** | FR-003, FR-004 |
| **Test Type** | Functional Test (AI) |
| **Objective** | Confirm AI Builder extracts key invoice fields and the confidence score is available |

**Steps:**
1.  After TC-001 run completes, open the run history details.
2.  Expand `AI Extract Invoice Data`.
3.  Inspect the output for: `InvoiceId`, `VendorName`, `AmountDue`, `InvoiceDate`, `confidence`.

**Expected Result:**
*   Action status: **Succeeded**.
*   All four fields contain non-empty extracted values.
*   `confidence` is a decimal value between 0 and 1.

---

#### TC-003: Verify Vendor Validation API Call

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-003 |
| **Requirement** | FR-005 |
| **Test Type** | Functional Test |
| **Objective** | Confirm the HTTP action calls the vendor registry API and receives a 200 response |

**Steps:**
1.  In the run history, expand `Validate Vendor via API`.
2.  Check status code and response body.

**Expected Result:**
*   HTTP status: `200`.
*   Response body contains a user object with `name`, `email`, and `company` fields.

---

#### TC-004: Verify SharePoint PO Lookup

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-004 |
| **Requirement** | FR-006, FR-007 |
| **Test Type** | Functional Test |
| **Objective** | Confirm the SharePoint OData query returns the matching purchase order for the extracted vendor name |

**Steps:**
1.  Upload the invoice for vendor `Leanne Graham` ($3,200).
2.  After the run, expand `Lookup PO in SharePoint`.
3.  Inspect the `value` array in the output.

**Expected Result:**
*   Action status: **Succeeded**.
*   `value` array contains at least one row with `VendorName = Leanne Graham` and the matching `PONumber`.

---

#### TC-005: Verify PO Not Found — Rejection Path

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-005 |
| **Requirement** | FR-007 |
| **Test Type** | Negative Test |
| **Objective** | Confirm the flow logs a rejection and stops processing when no PO is found |

**Steps:**
1.  Create an invoice PDF with vendor name `Unknown Vendor Co.` (no PO exists in SharePoint for this vendor).
2.  Upload it to `VendorInvoices` and wait for the run.
3.  Inspect the run history and check both SharePoint lists.

**Expected Result:**
*   `Check PO Found` → **No branch** executed.
*   `InvoiceRegistry`: New item with `Status = Error` and the file name in `Title`.
*   No item created in `pa_ApprovedInvoices` (Dataverse).
*   Finance team notification email received with "No PO found" message.

---

#### TC-006: Verify Vendor Acknowledgement Email

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-006 |
| **Requirement** | FR-013 |
| **Test Type** | Functional Test |
| **Objective** | Confirm the vendor acknowledgement email is sent when a valid PO is found |

**Steps:**
1.  Upload the valid `Leanne Graham` invoice ($3,200).
2.  After the run, check the email inbox.

**Expected Result:**
*   Email received with subject containing the extracted invoice number.
*   Body contains: "Your invoice has been received and is under review."

---

#### TC-007: Verify Auto-Approval for Invoices ≤ $5,000

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-007 |
| **Requirement** | FR-009, FR-010 |
| **Test Type** | End-to-End Functional Test (Low Value) |
| **Objective** | Confirm invoices ≤ $5,000 bypass the approval step and are posted directly |

**Steps:**
1.  Upload the `Leanne Graham` invoice ($3,200).
2.  After the run, inspect `InvoiceRegistry` and Dataverse `pa_ApprovedInvoices`.
3.  Check that no approval email was sent to the manager.

**Expected Result:**
*   `Check Approval Required` → **No branch** (auto-approve path).
*   No approval request email sent to manager.
*   New item in `InvoiceRegistry` with `Status = Approved`.
*   New row in `pa_ApprovedInvoices` with correct invoice details.
*   Final approval notification email received by finance team.

---

#### TC-008: Verify Manager Approval Request for Invoices > $5,000

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-008 |
| **Requirement** | FR-008 |
| **Test Type** | End-to-End Functional Test (High Value — Approval Required) |
| **Objective** | Confirm invoices > $5,000 trigger a manager approval email |

**Steps:**
1.  Upload the `Contoso Supplies Ltd.` invoice ($7,500).
2.  After the flow reaches the approval step, check the manager's email inbox.
3.  Do not approve or reject yet — simply verify the approval request arrives.

**Expected Result:**
*   `Check Approval Required` → **Yes branch**.
*   `Manager Approval Request` action: **Running** (awaiting response).
*   Approval request email received with invoice ID, vendor name, and amount.
*   Email includes **Approve** and **Reject** action buttons.

---

#### TC-009: Verify Invoice Approved by Manager — Dual Write

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-009 |
| **Requirement** | FR-010 |
| **Test Type** | End-to-End Approval Test (Approve Path) |
| **Objective** | Confirm clicking Approve results in dual write to Dataverse and SharePoint |

**Steps:**
1.  Continuing from TC-008: click **Approve** in the approval email.
2.  Wait for the flow to resume (up to 2 minutes).
3.  Check `InvoiceRegistry` and `pa_ApprovedInvoices`.

**Expected Result:**
*   `Check Approval Outcome` → **Yes (Approve) branch**.
*   New row in `pa_ApprovedInvoices` with all fields populated.
*   New item in `InvoiceRegistry` with `Status = Approved` and `ApprovedBy` populated.
*   Final approval email sent to finance team.

---

#### TC-010: Verify Invoice Rejected by Manager

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-010 |
| **Requirement** | FR-011 |
| **Test Type** | End-to-End Approval Test (Reject Path) |
| **Objective** | Confirm clicking Reject updates the registry and notifies the vendor |

**Steps:**
1.  Upload a second high-value invoice (create a new PDF for `Contoso Supplies Ltd.`, $6,000).
2.  When the approval email arrives, click **Reject**.
3.  After the flow resumes, check `InvoiceRegistry` and email inbox.

**Expected Result:**
*   `Check Approval Outcome` → **No (Reject) branch**.
*   `InvoiceRegistry` item updated with `Status = Rejected`.
*   No row created in `pa_ApprovedInvoices`.
*   Vendor rejection notification email sent.

---

#### TC-011: Verify Audit Log Entries Written at Every Stage

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-011 |
| **Requirement** | FR-012, NFR-003 |
| **Test Type** | Audit Verification |
| **Objective** | Confirm the OneDrive `audit_log.txt` contains timestamped entries for every pipeline stage |

**Steps:**
1.  After a successful end-to-end run (TC-009), open OneDrive → `/PowerAutomateWork/AuditLogs/audit_log.txt`.
2.  Review the file content.

**Expected Result:** The log file contains entries for each of the following stages, each with a UTC timestamp:
*   `AI Extraction`
*   `Vendor Validation`
*   `PO Lookup`
*   `Vendor Notified`
*   `Dual Write`
*   `Pipeline Complete`

Each entry follows the format: `[Timestamp] | Stage: [Name] | InvoiceID: [ID] | Status: OK | Notes: [details]`

---

#### TC-012: Verify Pipeline Run Log Entry Created

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-012 |
| **Requirement** | FR-014, NFR-003 |
| **Test Type** | Functional Test |
| **Objective** | Confirm one `PipelineRunLog` item is created per flow run |

**Steps:**
1.  Note the item count in `PipelineRunLog` before testing.
2.  Complete one full successful run (TC-009).
3.  Open `PipelineRunLog` and check for a new entry.

**Expected Result:**
*   One new item in `PipelineRunLog` with `Title` = invoice file name, `RunStatus = Success`, `VendorName`, `AmountDue`, and `RunTime` populated.

---

#### TC-013: Verify Integration Failure Does Not Drop Invoice

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-013 |
| **Requirement** | NFR-001 |
| **Test Type** | Resilience / Error Handling Test |
| **Objective** | Confirm that a Dataverse write failure still produces a run log entry and audit log entry |

**Steps:**
1.  Temporarily rename the Dataverse table in the `Post to Dataverse Ledger` action to an invalid table name.
2.  Upload a valid invoice and wait for the run.
3.  Inspect the run history and `PipelineRunLog`.

**Expected Result:**
*   `Post to Dataverse Ledger`: **Failed**.
*   Configure run-after error path executes: `PipelineRunLog` entry with `RunStatus = Error`.
*   Audit log entry written: `Stage: Posting | Status: FAIL`.
*   Invoice is NOT silently dropped — it appears in `PipelineRunLog`.
4.  Restore the correct Dataverse table name after the test.

---

### 5. Test Cases — Daily Report Flow

---

#### TC-014: Verify Daily Report Query and Email

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-014 |
| **Requirement** | FR-015, NFR-004 |
| **Test Type** | Scheduled Flow Test |
| **Objective** | Confirm `EI_DailySummaryReport` queries `PipelineRunLog` and sends a formatted daily report |

**Steps:**
1.  Ensure `PipelineRunLog` contains at least 3 items from today's test runs.
2.  Open `EI_DailySummaryReport` → click **Test → Manually → Run flow**.
3.  Check the Finance Director email inbox.

**Expected Result:**
*   Flow status: **Succeeded**.
*   Email received with subject containing today's date (e.g., `Daily Invoice Processing Report - 2026-07-28`).
*   Email body shows total processed count, approved count, and rejected/error count — matching the items in `PipelineRunLog`.

---

### 6. Test Execution Summary

| Test ID | Requirement | Test Type | Expected Outcome |
| :--- | :--- | :--- | :--- |
| TC-001 | FR-001 | Functional | Flow auto-triggers within 3 minutes of upload |
| TC-002 | FR-003, FR-004 | Functional (AI) | Invoice fields + confidence extracted |
| TC-003 | FR-005 | Functional | Vendor API returns HTTP 200 |
| TC-004 | FR-006, FR-007 | Functional | SharePoint PO found for known vendor |
| TC-005 | FR-007 | Negative | Unknown vendor → InvoiceRegistry Error + email |
| TC-006 | FR-013 | Functional | Vendor acknowledgement email received |
| TC-007 | FR-009, FR-010 | E2E (Low Value) | $3,200 invoice auto-approved; dual write executed |
| TC-008 | FR-008 | E2E (High Value) | $7,500 invoice → manager approval request email |
| TC-009 | FR-010 | Approval (Approve) | Manager approves → Dataverse + SharePoint written |
| TC-010 | FR-011 | Approval (Reject) | Manager rejects → registry Rejected + vendor email |
| TC-011 | FR-012, NFR-003 | Audit Verification | audit_log.txt has entries for all 6 pipeline stages |
| TC-012 | FR-014, NFR-003 | Functional | PipelineRunLog entry created per run |
| TC-013 | NFR-001 | Resilience Test | Dataverse failure → RunLog Error entry; no silent drop |
| TC-014 | FR-015, NFR-004 | Scheduled Flow | Daily report email received with correct counts |

---

### 7. References
*   [AI Builder – Invoice Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [Power Automate Approvals Documentation](https://learn.microsoft.com/en-us/power-automate/modern-approvals)
*   [SharePoint Online connector – Get rows (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Microsoft Dataverse – Add a new row](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#create-a-new-row)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Power Platform ALM and Deployment](https://learn.microsoft.com/en-us/power-platform/alm/overview-alm)
