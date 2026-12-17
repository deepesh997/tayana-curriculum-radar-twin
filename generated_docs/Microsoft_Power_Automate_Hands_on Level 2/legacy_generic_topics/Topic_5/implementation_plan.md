# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 5: Build a Document Processing Pipeline (Step-by-Step Guide)

This guide walks you through building an Intelligent Document Processing Pipeline. You will pre-create OneDrive folders, provision target SharePoint lists, set file creation triggers, configure AI OCR text reading, build Category classifiers, construct Switches evaluating documents, configure invoice/receipt extractions, set approvals gateways, catalogue data, route failed runs, and archive files.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create the following subfolders:
    *   `IncomingDocuments` (folder for inbound PDF/Image document uploads)
    *   `Archive`
    *   `Archive/FailedDocs` (folder for classification outliers)
    *   `SyncLogs` (folder for exceptions log files)
5.  Confirm target directories exist.

---

### Step 2: Provision SharePoint Target Lists

Set up three target lists to store document metadata.

1.  Navigate to your SharePoint Site home portal.
2.  Create List 1: **EnterpriseInvoices**
    *   Columns: `Title` (Invoice ID), `CustomerName` (Single line of text), `InvoiceTotal` (Number), `InvoiceDate` (Date and time).
3.  Create List 2: **EnterpriseReceipts**
    *   Columns: `Title` (Merchant Name), `ReceiptTotal` (Number), `ReceiptDate` (Date and time).
4.  Create List 3: **EnterprisePurchaseOrders**
    *   Columns: `Title` (PO Number), `RequestedBy` (Single line of text), `TotalAmount` (Number), `ApprovalDate` (Date and time).
*   *Official Reference:* [Create a list in SharePoint](https://learn.microsoft.com/en-us/sharepoint/sharepoint-lists).

---

### Step 3: Initialize flow, OCR text reader, and Text Classifier

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Automated**.
4.  Configure parameters:
    *   **Flow name:** `DocumentProcessingPipeline`
    *   **Trigger:** Search and select **When a file is created (properties only) - OneDrive for Business**.
5.  Click **Create**.
6.  Configure trigger parameters:
    *   **Folder:** Select `/PowerAutomateWork/IncomingDocuments`.
7.  Click **+ New step** -> select **Get file content - OneDrive for Business**.
    *   **File Identifier:** Map to trigger **File identifier** dynamic token.
8.  Click **+ New step** -> select **Extract text from images or PDF documents (OCR) - AI Builder**.
    *   **Image/PDF File:** Select dynamic token **File Content** output from the preceding card.
9.  Click **+ New step** -> select **Classify text into categories with one of your custom models - AI Builder**.
    *   **Model:** Select your custom Text Classification model.
    *   **Text:** Map to **Text** dynamic token from the preceding OCR card.
*   *Official Reference:* [AI Builder Text Recognition Connector Details](https://learn.microsoft.com/en-us/ai-builder/prebuilt-text-recognition).

---

### Step 4: Configure the Category Switch Block

1.  Click **+ New step** -> select **Switch - Control**.
2.  **On:** Select dynamic token **Category** (or classification result value) from the Classifier model card.
3.  Configure Case branches:
    *   **Case 1 (Invoices):** Value matches `Invoice`
    *   **Case 2 (Receipts):** Value matches `Receipt`
    *   **Case 3 (Purchase Orders):** Value matches `PurchaseOrder`

---

### Step 5: Configure Case 1 (Invoices Extraction)

1.  Inside **Case 1 (Invoice)**:
    *   Click **Add an action** -> select **Extract information from invoices - AI Builder**.
        *   **Invoice file:** Map to OneDrive **File Content** dynamic token.
    *   Click **Add an action** -> select **Condition - Control**. Rename it: `CheckInvoiceValidation`.
        *   **Left Value:** Select expression -> type: `float(outputs('Extract_information_from_invoices')?['body/responsev2/predictionv2/invoiceTotal'])`. Click **OK**.
        *   **Operator:** Select **is greater than**.
        *   **Right Value:** Type `0`.
        *   **If Yes (Valid Invoice):**
            *   Add action: **Create item - SharePoint**. Select list `EnterpriseInvoices`.
                *   **Title:** Map to invoice model `Invoice ID`.
                *   **CustomerName:** Map to invoice model `Vendor name`.
                *   **InvoiceTotal:** Map to invoice model `Invoice total`.
                *   **InvoiceDate:** Map to invoice model `Invoice date`.
        *   **If No (Invalid Invoice):**
            *   Add action: **Copy file - OneDrive for Business** to destination `/Archive/FailedDocs`.
            *   Add action: **Delete file - OneDrive for Business** on trigger file ID.
*   *Official Reference:* [Prebuilt Invoice Processing Model in AI Builder](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing).

---

### Step 6: Configure Case 2 (Receipts Extraction)

1.  Inside **Case 2 (Receipt)**:
    *   Click **Add an action** -> select **Extract information from receipts - AI Builder**.
        *   **Receipt file:** Map to OneDrive **File Content** dynamic token.
    *   Click **Add an action** -> select **Condition - Control**. Rename it: `CheckReceiptValidation`.
        *   **Left Value:** Select expression -> type: `float(outputs('Extract_information_from_receipts')?['body/responsev2/predictionv2/receiptTotal'])`. Click **OK**.
        *   **Operator:** Select **is greater than**.
        *   **Right Value:** Type `0`.
        *   **If Yes (Valid Receipt):**
            *   Add action: **Create item - SharePoint**. Select list `EnterpriseReceipts`.
                *   **Title:** Map to receipt model `Merchant name`.
                *   **ReceiptTotal:** Map to receipt model `Receipt total`.
                *   **ReceiptDate:** Map to receipt model `Transaction date`.
        *   **If No (Invalid Receipt):**
            *   Add action: **Copy file - OneDrive for Business** to `/Archive/FailedDocs`, then add **Delete file**.
*   *Official Reference:* [Prebuilt Receipt Processing Model in AI Builder](https://learn.microsoft.com/en-us/ai-builder/prebuilt-receipt-processing).

---

### Step 7: Configure Case 3 (Purchase Orders - Approvals Gateway)

1.  Inside **Case 3 (PurchaseOrder)**:
    *   Click **Add an action** -> select **Start and wait for an approval - Approvals**.
        *   **Approval Type:** Select `Approve/Reject - First to respond`.
        *   **Title:** Type `New Purchase Order Review - [Assign Number]`.
        *   **Assigned To:** Type your email.
    *   Click **Add an action** -> select **Condition - Control**. Rename it: `CheckPOApproval`.
        *   **Left Value:** Select dynamic token **Outcome** from the approvals card.
        *   **Operator:** Select **is equal to**.
        *   **Right Value:** Type `Approve`.
        *   **If Yes (Approved):**
            *   Add action: **Create item - SharePoint**. Select list `EnterprisePurchaseOrders`. Map details and set ApprovalDate to `utcNow()`.
        *   **If No (Rejected):**
            *   Add action: **Copy file - OneDrive for Business** to `/Archive/FailedDocs`, then add **Delete file**.
*   *Official Reference:* [Start and wait for an approval connector reference](https://learn.microsoft.com/en-us/connectors/approvals/#start-and-wait-for-an-approval).

---

### Step 8: Update Default Case and Configure exceptions

1.  Inside the Switch **Default** branch (if classification is unknown):
    *   Add action: **Copy file - OneDrive for Business** to `/Archive/FailedDocs`.
    *   Add action: **Delete file - OneDrive for Business** on trigger file ID.
2.  **Below the Switch block** (outside the switch container at the very bottom), click **+ New step** -> select **Append to text file - OneDrive for Business**. Rename it: `LogPipelineFailure`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/classification_errors.txt`.
    *   **File Content:** Select expression -> type:
        `concat('Failed document sync transaction - Time: ', utcNow(), decodeUriComponent('%0A'))`
        Click **OK**.
3.  **Configure Run After:**
    *   Click the three dots (`...`) icon on `LogPipelineFailure` -> select **Configure run after**.
    *   Check: **has failed**, **is skipped**, and **has timed out** on the preceding **Switch** block.
    *   Uncheck **is successful** and click **Done**.
4.  Click **Save**.

---

### Step 9: E2E Validation Run

1.  Navigate to SharePoint, open lists `EnterpriseInvoices` and `EnterpriseReceipts`. Ensure they are blank.
2.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
3.  Upload a sample invoice PDF (containing a clear Invoice Total and vendor name) to OneDrive folder `/PowerAutomateWork/IncomingDocuments/`.
4.  Confirm flow triggers. Verify OCR extracts text, the classifier tags it as `Invoice`, Case 1 executes, and SharePoint `EnterpriseInvoices` updates with metadata.
5.  **Test Purchase Order:** Upload a PO document. Confirm the flow halts and sends an Approval request card to your email/Teams. Click **Approve**. Confirm SharePoint list `EnterprisePurchaseOrders` creates the record.
6.  **Test Failure:** Upload an unknown PDF. Confirm the Switch routes to Default, archives the file in `/Archive/FailedDocs`, and logs categories errors to OneDrive.

---

### Step 10: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **OCR Action fails: bad file payload** | File is locked or content stream is null. | Ensure you use **Get file content** prior to OCR, and map the **File Content** dynamic token rather than the file properties Name. |
| **Classifier returns confidence score below threshold** | Unclear text inputs. | Verify documents contain clear printed text. For low confidence categorization, configure a Condition path inside Default branch checking if OCR body text contains keywords (e.g. "Receipt"). |

*For general troubleshooting support, consult [Microsoft Learn: Troubleshooting flow run issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
