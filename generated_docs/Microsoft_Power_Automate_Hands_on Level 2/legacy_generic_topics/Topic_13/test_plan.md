# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 13: Build an AI-Powered Document Information Extraction Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Level 2 - Topic 13 - Build an AI-Powered Document Information Extraction Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Test Objectives

This test plan verifies that the **AI-Powered Document Information Extraction Workflow** meets all functional and non-functional requirements. Tests confirm that:
*   The flow correctly triggers on a new file upload to the SharePoint `InvoiceUploads` library.
*   The AI Builder Invoice Processing model extracts the expected fields.
*   High-confidence, rule-passing invoices are registered in `InvoiceRegistry`.
*   Low-confidence documents are routed to `DocumentReviewQueue`.
*   Business rule violations (empty ID, zero amount) are routed to `DocumentReviewQueue`.
*   AI Builder action failures are caught and routed to `DocumentReviewQueue`.
*   Finance notification emails are sent on successful registration.
*   Every uploaded document produces exactly one output — either a registry entry or a review queue entry (zero-drop guarantee).

---

### 3. Preconditions

| # | Precondition | Expected State |
| :--- | :--- | :--- |
| 1 | SharePoint library `InvoiceUploads` created | Library accessible on developer SharePoint site |
| 2 | SharePoint list `InvoiceRegistry` created with all required columns | 9 columns: Title, InvoiceDate, VendorName, SubTotal, TotalTax, AmountDue, ConfidenceScore, FileName, ProcessedTime |
| 3 | SharePoint list `DocumentReviewQueue` created with all required columns | 5 columns: Title, Reason, ConfidenceScore, UploadedTime, ReviewStatus |
| 4 | AI Builder Invoice Processing model status is **Ready** | Verified in Power Automate → AI hub → Models |
| 5 | AI Builder credits available | At least 10 credits confirmed in credit usage summary |
| 6 | Flow `AI Invoice Extraction Pipeline` saved without errors | No red error indicators in the designer |
| 7 | Sample invoice PDF files prepared | At least 3 test files: high-quality, low-quality/scanned, and a non-PDF file |

---

### 4. Test Cases

---

#### TC-001: Verify SharePoint Trigger Fires on File Upload

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-001 |
| **Requirement** | FR-001 |
| **Test Type** | Functional Test |
| **Objective** | Confirm the flow triggers automatically when a new file is uploaded to `InvoiceUploads` |

**Steps:**
1.  Open the SharePoint `InvoiceUploads` library.
2.  Upload `sample_invoice_001.pdf`.
3.  Return to Power Automate → **My flows** → `AI Invoice Extraction Pipeline` → **Run history**.
4.  Wait up to 3 minutes and observe for a new run entry.

**Expected Result:**
*   A new run entry appears in the run history within 3 minutes of the upload.
*   The run is initiated automatically (not manually).

---

#### TC-002: Verify File Content Retrieval

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-002 |
| **Requirement** | FR-002 |
| **Test Type** | Functional Test |
| **Objective** | Confirm the `Get Invoice File Content` action successfully retrieves the uploaded file binary |

**Steps:**
1.  After TC-001 run completes, open the run history details.
2.  Expand the `Get Invoice File Content` action.
3.  Inspect the output section.

**Expected Result:**
*   Action status: **Succeeded**.
*   Output contains a `$content` property (base64-encoded file binary) and `$content-type: application/pdf`.

---

#### TC-003: Verify AI Builder Invoice Data Extraction — Valid Invoice

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-003 |
| **Requirement** | FR-003, FR-004 |
| **Test Type** | Functional Test (AI Model) |
| **Objective** | Confirm the AI Builder action extracts the expected invoice fields from a high-quality PDF |

**Steps:**
1.  After uploading `sample_invoice_001.pdf`, open the completed run history.
2.  Expand the `Extract Invoice Data` action.
3.  In the output section, expand `body → responsev2 → predictionOutput → invoices → 0`.
4.  Check for the presence of: `confidence`, `fields/InvoiceId`, `fields/InvoiceDate`, `fields/VendorName`, `fields/AmountDue`.

**Expected Result:**
*   Action status: **Succeeded**.
*   `confidence` value is between 0.0 and 1.0 (a decimal number).
*   `fields/InvoiceId/valueString` contains a non-empty string (the invoice number).
*   `fields/AmountDue/value` contains a positive numeric string.
*   `fields/VendorName/valueString` contains the vendor name from the PDF.

---

#### TC-004: Verify High-Confidence Invoice Registered in InvoiceRegistry

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-004 |
| **Requirement** | FR-005, FR-006, FR-007 |
| **Test Type** | End-to-End Functional Test (Happy Path) |
| **Objective** | Confirm a high-confidence, rule-passing invoice creates a new item in `InvoiceRegistry` |

**Steps:**
1.  Use `sample_invoice_001.pdf` (a clean, digital invoice PDF).
2.  After the flow run completes, open `InvoiceRegistry` on SharePoint.
3.  Check for a new item corresponding to the uploaded invoice.

**Expected Result:**
*   New item exists in `InvoiceRegistry` with:
    *   `Title` (Invoice Number) = extracted `InvoiceId`.
    *   `VendorName` = extracted vendor name.
    *   `AmountDue` = extracted amount (positive number).
    *   `ConfidenceScore` ≥ `0.8`.
    *   `FileName` = `sample_invoice_001.pdf`.
    *   `ProcessedTime` = a recent UTC timestamp.
*   No corresponding entry in `DocumentReviewQueue` for this file.

---

#### TC-005: Verify Finance Notification Email Sent

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-005 |
| **Requirement** | FR-010 |
| **Test Type** | Functional Test |
| **Objective** | Confirm a notification email is sent to the finance team after a successful invoice registration |

**Steps:**
1.  After TC-004, check the M365 email inbox of the configured recipient.

**Expected Result:**
*   Email received with subject containing the extracted invoice number (e.g., `Invoice Registered: INV-001`).
*   Email body includes vendor name, amount due, file name, and a processing timestamp.
*   Email received within 3 minutes of the invoice upload.

---

#### TC-006: Verify Low-Confidence Invoice Routed to Review Queue

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-006 |
| **Requirement** | FR-005, FR-008 |
| **Test Type** | Negative / Routing Test |
| **Objective** | Confirm a low-quality invoice with confidence < 0.80 is routed to `DocumentReviewQueue` |

**Steps:**
1.  Upload a low-quality test invoice: use a heavily blurred, poor-contrast, or handwritten invoice image (JPEG or PNG).
2.  Save it as `low_quality_invoice.jpg` and upload it to `InvoiceUploads`.
3.  After the flow run completes, check the run history.
4.  Open `DocumentReviewQueue`.

**Expected Result:**
*   Run history: `Check Confidence Score` Condition → **No branch** executed.
*   `Queue Low Confidence` action: **Succeeded**.
*   New item in `DocumentReviewQueue` with `Title = low_quality_invoice.jpg`, `Reason` containing `Low confidence score`, and `ReviewStatus = Pending`.
*   No entry in `InvoiceRegistry` for this file.

---

#### TC-007: Verify Business Rule Failure Routed to Review Queue

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-007 |
| **Requirement** | FR-006, FR-008 |
| **Test Type** | Negative / Business Rule Test |
| **Objective** | Confirm an invoice where AmountDue = 0 is routed to the review queue even if confidence is high |

**Steps:**
1.  Create a test PDF invoice that clearly shows `$0.00` as the total amount due (e.g., a credit note or zero-amount invoice).
2.  Save as `zero_amount_invoice.pdf` and upload to `InvoiceUploads`.
3.  After the run, check the run history and `DocumentReviewQueue`.

**Expected Result:**
*   `Extract Invoice Data`: **Succeeded** with high confidence (≥ 0.80 for a clean document).
*   `Check Confidence Score`: **Yes branch** (confidence passes).
*   `Validate Business Rules`: **No branch** (AmountDue = 0 fails the rule).
*   `Queue Rule Failure`: **Succeeded**.
*   New item in `DocumentReviewQueue` with `Reason` containing `Business rule failure` and `ReviewStatus = Pending`.
*   No entry in `InvoiceRegistry` for this file.

---

#### TC-008: Verify AI Builder Failure Routed to Review Queue

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-008 |
| **Requirement** | FR-009, NFR-003 |
| **Test Type** | Negative / Error Handling Test |
| **Objective** | Confirm that an AI Builder action failure (unsupported file type) results in a review queue entry |

**Steps:**
1.  Upload a non-PDF, non-image file to `InvoiceUploads` (e.g., a `.txt` text file or `.xlsx` Excel file renamed to `test_invoice.txt`).
2.  After the flow run, open the run history.
3.  Open `DocumentReviewQueue`.

**Expected Result:**
*   `Extract Invoice Data` action: **Failed** (unsupported format).
*   `Queue AI Failure` action: **Succeeded** (triggered via configure run-after).
*   New item in `DocumentReviewQueue` with `Reason` containing `AI Builder extraction failed` and `ReviewStatus = Pending`.
*   No entry in `InvoiceRegistry` for this file.

---

#### TC-009: Verify Zero-Drop Guarantee

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-009 |
| **Requirement** | NFR-003 |
| **Test Type** | Architecture Verification |
| **Objective** | Confirm every uploaded file results in exactly one outcome — either a registry entry or a review queue entry |

**Steps:**
1.  Note the total item count across both `InvoiceRegistry` and `DocumentReviewQueue` before testing.
2.  Upload 5 files: 2 valid invoices, 1 low-quality invoice, 1 zero-amount invoice, 1 unsupported format file.
3.  After all 5 flow runs complete, count new items in both lists.

**Expected Result:**
*   Total new items across both lists = **5** (one per uploaded file).
*   `InvoiceRegistry`: 2 new items (from valid invoices).
*   `DocumentReviewQueue`: 3 new items (low confidence, zero amount, AI failure).
*   No uploaded file is unaccounted for (zero-drop guarantee verified).

---

#### TC-010: Verify Confidence Score Stored Correctly

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-010 |
| **Requirement** | FR-004, FR-005 |
| **Test Type** | Data Accuracy Test |
| **Objective** | Confirm the confidence score stored in SharePoint matches the value in the AI Builder output |

**Steps:**
1.  After TC-004, open the run history for the successful invoice extraction run.
2.  Expand `Extract Invoice Data` → note the exact confidence value (e.g., `0.9423`).
3.  Open `InvoiceRegistry` → find the corresponding item → check the `ConfidenceScore` column.

**Expected Result:**
*   The `ConfidenceScore` value in `InvoiceRegistry` matches (to at least 2 decimal places) the confidence value shown in the AI Builder run output.

---

### 5. Test Execution Summary

| Test ID | Requirement | Test Type | Expected Outcome |
| :--- | :--- | :--- | :--- |
| TC-001 | FR-001 | Functional | Flow triggers automatically within 3 minutes of file upload |
| TC-002 | FR-002 | Functional | Get file content returns PDF binary successfully |
| TC-003 | FR-003, FR-004 | Functional (AI) | All invoice fields extracted with confidence score present |
| TC-004 | FR-005, FR-006, FR-007 | E2E Happy Path | Invoice registered in `InvoiceRegistry` with correct field values |
| TC-005 | FR-010 | Functional | Finance notification email received with invoice details |
| TC-006 | FR-005, FR-008 | Negative / Routing | Low-confidence invoice → `DocumentReviewQueue` |
| TC-007 | FR-006, FR-008 | Business Rule | Zero-amount invoice → `DocumentReviewQueue` despite high confidence |
| TC-008 | FR-009, NFR-003 | Error Handling | AI failure → `DocumentReviewQueue` via configure run-after |
| TC-009 | NFR-003 | Architecture | 5 uploads → 5 total entries across both lists (zero-drop) |
| TC-010 | FR-004, FR-005 | Data Accuracy | Confidence score in SharePoint matches AI Builder run output |

---

### 6. References
*   [AI Builder – Invoice Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [AI Builder – Extract information from documents Action](https://learn.microsoft.com/en-us/ai-builder/form-processing-model-in-flow)
*   [AI Builder Licensing and Credits](https://learn.microsoft.com/en-us/ai-builder/administer-licensing)
*   [SharePoint – When a file is created Trigger](https://learn.microsoft.com/en-us/connectors/sharepointonline/#when-a-file-is-created-(properties-only))
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [SharePoint – Get file content Action](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-file-content)
