# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 5: Build a Document Processing Pipeline

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **DocumentProcessingPipeline** automated classification and extraction workflow.

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **SharePoint Access:** Active developer credentials to a SharePoint site. The lists `EnterpriseInvoices`, `EnterpriseReceipts`, and `EnterprisePurchaseOrders` must be provisioned.
*   **AI Builder Credits:** Valid subscription containing active AI Builder processing credits.
*   **M365 Accounts:** User is authenticated in Power Automate, Outlook, Teams, and OneDrive.
*   *Reference:* [Microsoft 365 Environment Setup Overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Test Cases

#### Test Case 1: OneDrive Folder Setup Verification
*   **ID:** `TC-001` (Req: `REQ-004`, `FR-001`, `FR-009`, `FR-010`)
*   **Description:** Confirm folder creation in OneDrive for Business.
*   **Steps:**
    1. Navigate to OneDrive via `portal.office.com`.
    2. Open: `My files > PowerAutomateWork`.
    3. Confirm the following folders exist:
        *   `IncomingDocuments`
        *   `Archive/FailedDocs`
        *   `SyncLogs`
*   **Expected Result:** Relative paths `/IncomingDocuments`, `/Archive/FailedDocs`, and `/SyncLogs` exist on OneDrive.
*   **Priority:** High

---

#### Test Case 2: SharePoint List Schema Verification
*   **ID:** `TC-002` (Req: `TR-001`)
*   **Description:** Verify table columns and fields inside SharePoint Online.
*   **Steps:**
    1. Navigate to your SharePoint site.
    2. Verify list column schemas:
        *   `EnterpriseInvoices`: Title (Invoice ID), CustomerName, InvoiceTotal, InvoiceDate.
        *   `EnterpriseReceipts`: Title (Merchant Name), ReceiptTotal, ReceiptDate.
        *   `EnterprisePurchaseOrders`: Title (PO Number), RequestedBy, TotalAmount, ApprovalDate.
*   **Expected Result:** SharePoint Lists schemas match requirements.
*   **Priority:** High

---

#### Test Case 3: Flow Trigger & AI OCR Text Reader Settings
*   **ID:** `TC-003` (Req: `REQ-001`, `FR-001`, `FR-002`, `TR-002`)
*   **Description:** Verify file trigger paths and OCR text extraction actions.
*   **Steps:**
    1. Open `DocumentProcessingPipeline` in flow Edit mode.
    2. Check the trigger folder. Verify it points to `/IncomingDocuments`.
    3. Expand the AI OCR action. Verify it maps the **File Content** dynamic token.
*   **Expected Result:** Trigger points to the queue directory, and OCR maps file stream inputs.
*   *Reference:* [AI Builder Text Recognition Connector Details](https://learn.microsoft.com/en-us/ai-builder/prebuilt-text-recognition).

---

#### Test Case 4: Category Switch Routing Verification
*   **ID:** `TC-004` (Req: `FR-003`, `FR-004`, `TR-003`)
*   **Description:** Verify Switch branches and classifier categories.
*   **Steps:**
    1. Expand the AI Classifier card. Verify input evaluates OCR text.
    2. Expand the **Switch** block. Confirm the input evaluates category results.
    3. Verify three case branches are created for values: `Invoice`, `Receipt`, and `PurchaseOrder`.
*   **Expected Result:** Switch branches evaluate category tokens dynamically.
*   **Priority:** High

---

#### Test Case 5: Invoice & Receipt specialized models extraction
*   **ID:** `TC-005` (Req: `FR-005`, `FR-006`)
*   **Description:** Verify prebuilt models extractions and validation conditions.
*   **Steps:**
    1. Expand Case `Invoice` -> verify it calls prebuilt invoice processor and checks invoiceTotal > 0.
    2. Expand Case `Receipt` -> verify it calls prebuilt receipt processor and checks receiptTotal > 0.
    3. Verify both branches map extracted fields to corresponding SharePoint Create Item actions.
*   **Expected Result:** Invoice/receipt models map dynamic outputs to target columns.
*   *Reference:* [Prebuilt Invoice Processing Model in AI Builder](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing).

---

#### Test Case 6: Purchase Order Approvals routing
*   **ID:** `TC-006` (Req: `FR-007`, `FR-008`, `TR-004`)
*   **Description:** Verify manager approvals outcomes checks.
*   **Steps:**
    1. Expand Case `PurchaseOrder`.
    2. Verify it calls **Start and wait for an approval (V2)**. Check title resolves PO details and Assignee maps your email.
    3. Verify condition check Outcome is equal to `Approve` before creating a SharePoint list item.
*   **Expected Result:** Approvals route, and outcomes gate PO writes.
*   *Reference:* [Approvals Connector Reference](https://learn.microsoft.com/en-us/connectors/approvals/).

---

#### Test Case 7: End-to-End Document Ingestion Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-005`, `FR-006`, `FR-007`, `FR-009`, `FR-010`)
*   **Description:** Upload invoice, receipt, PO, and invalid documents, auditing SharePoint entries, approval cards, file movements, and logs.
*   **Steps:**
    1.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
    2.  Upload sample invoice PDF. Verify SharePoint `EnterpriseInvoices` adds new row matching data.
    3.  Upload receipt file. Verify SharePoint `EnterpriseReceipts` adds new row.
    4.  Upload Purchase Order sheet. Verify flow pauses and Teams/Outlook alerts display. Click **Approve**. Verify SharePoint list updates.
    5.  Upload random PDF (e.g. ebook page). Verify file is moved to `/Archive/FailedDocs/` and `classification_errors.txt` logs the category dropout.
*   **Expected Result:** Documents process matching types, approvals alert, lists update, and failed swept files log.
*   **Priority:** High
