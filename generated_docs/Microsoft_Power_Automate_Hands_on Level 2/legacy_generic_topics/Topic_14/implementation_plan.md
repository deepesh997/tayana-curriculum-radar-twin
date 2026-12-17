# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 14: Build an End-to-End Enterprise Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Implementation Plan: Level 2 - Topic 14 - Build an End-to-End Enterprise Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Overview

This plan guides you through building **two flows** that together form a complete enterprise solution:

| Flow | Trigger | Purpose |
| :--- | :--- | :--- |
| `EI_VendorInvoiceOrchestrator` | SharePoint file upload | Main pipeline: AI extract → validate → PO match → approve → post → log |
| `EI_DailySummaryReport` | Recurrence (daily 09:00 UTC) | Read run log → compose report → email Finance Director |

**Integrated systems:**

| System | Action in Flow |
| :--- | :--- |
| SharePoint Online | Trigger, file retrieval, list writes (InvoiceRegistry, PipelineRunLog) |
| AI Builder | Invoice field extraction |
| REST API (HTTP) | Vendor validation lookup |
| SharePoint Online | Purchase order lookup |
| Power Automate Approvals | Manager sign-off for invoices > $5,000 |
| Microsoft Dataverse | Approved invoice ledger write |
| OneDrive | Audit log file append |
| Office 365 Outlook | Email notifications (vendor, manager, finance) |

---

### 3. Pre-Implementation Setup

#### Step 1: Create SharePoint Resources
On your developer SharePoint site:

1.  **Document Library – `VendorInvoices`**: Click **New → Document library**. Name it `VendorInvoices`.
2.  **List – `InvoiceRegistry`**: Click **New → List → Blank List**. Add columns:
    *   `Title` (Invoice ID), `VendorName` (Text), `AmountDue` (Number, 2 decimals), `PONumber` (Text), `Status` (Choice: `Pending` / `Approved` / `Rejected` / `Error`; default: `Pending`), `ProcessedTime` (Date & Time), `ApprovedBy` (Text).
3.  **List – `PipelineRunLog`**: Click **New → List → Blank List**. Add columns:
    *   `Title` (Invoice ID), `RunStatus` (Choice: `Success` / `Failed` / `Rejected` / `Error`), `AmountDue` (Number), `VendorName` (Text), `RunDuration` (Text), `RunTime` (Date & Time).

#### Step 2: Create the OneDrive Audit Log Folder
1.  Open OneDrive for Business → navigate to `/PowerAutomateWork/`.
2.  Create folder `AuditLogs`. The audit log file `audit_log.txt` will be created automatically on the first flow run.

#### Step 3: Create the SharePoint Online Table
Connect to your Azure SharePoint Online and run:
**List Column Specifications (`PurchaseOrders`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **POID** | `POID` | Number | Target field |
| **PONumber** | `PONumber` | Single line of text | Target field |
| **VendorName** | `VendorName` | Single line of text | Target field |
| **AuthorizedAmount** | `AuthorizedAmount` | Currency / Number | Target field |
| **Status** | `Status` | Single line of text | Target field |
| **VALUES** | `VALUES` | Single line of text | Target field |
| **VALUES** | `VALUES` | Single line of text | Target field |


#### Step 4: Create the Dataverse Table
1.  Open [https://make.powerapps.com](https://make.powerapps.com) → **Tables → New table**.
2.  Name: `Approved Invoices` (schema name: `pa_ApprovedInvoices`).
3.  Add columns: `pa_InvoiceID` (Text), `pa_VendorName` (Text), `pa_AmountDue` (Currency), `pa_PONumber` (Text), `pa_ApprovedBy` (Text), `pa_ApprovedDate` (Date only).

#### Step 5: Create a Power Platform Solution
1.  Open Power Automate → **Solutions → New solution**.
2.  Name: `EnterpriseInvoiceSolution`. Create and open it.
3.  All flows built in this topic must be created **inside this solution**.

#### Step 6: Prepare a Sample Invoice PDF
1.  Create or download a sample invoice PDF containing: Invoice Number (e.g., `INV-2026-001`), Vendor Name (`Leanne Graham`), and Amount Due (`$3,200.00`).
2.  Save as `sample_invoice_test.pdf`.

---

### 4. Build Flow 1 — EI_VendorInvoiceOrchestrator

#### Step 7: Create the Flow
1.  Inside `EnterpriseInvoiceSolution`, click **New → Automation → Cloud flow → Automated**.
2.  **Flow name**: `EI_VendorInvoiceOrchestrator`.
3.  Trigger: **SharePoint – When a file is created (properties only)**.
4.  Click **Create**.
5.  Configure trigger:
    *   **Site Address**: Your SharePoint site.
    *   **Library Name**: `VendorInvoices`
6.  Rename trigger to `New Vendor Invoice Uploaded`.

---

#### Step 8: Get File Content
1.  **+ New step** → **SharePoint – Get file content**.
    *   **Site Address**: Your SharePoint site.
    *   **File Identifier**: Dynamic content → `Identifier` (from trigger).
2.  Rename to `Get Invoice File`.

---

#### Step 9: AI Builder Extraction
1.  **+ New step** → **AI Builder – Extract information from documents**.
    *   **AI model**: `Invoice Processing`
    *   **Form type**: `PDF Document`
    *   **Form**: Dynamic content → `File Content` (from `Get Invoice File`).
2.  Rename to `AI Extract Invoice Data`.

---

#### Step 10: Write Audit Log — AI Extraction Stage
1.  **+ New step** → **OneDrive for Business – Append file**.
    *   **File Path**: `/PowerAutomateWork/AuditLogs/audit_log.txt`
    *   **Content**: Expression →
        ```
        concat('[', utcNow(), '] | Stage: AI Extraction | InvoiceID: ', outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString'], ' | Status: OK | Notes: Confidence=', string(outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/confidence']), decodeUriComponent('%0A'))
        ```
        *(The `decodeUriComponent('%0A')` appends a newline character.)*
2.  Rename to `Log: AI Extraction`.

---

#### Step 11: Confidence Gate Condition
1.  **+ New step** → **Condition**.
    *   **Left side**: Expression →
        `outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/confidence']`
    *   **Operator**: `is greater than or equal to`
    *   **Right side**: `0.8`
2.  Rename to `Check AI Confidence`.

**In the "If No" branch (low confidence):**
1.  Add **SharePoint – Create item** → `InvoiceRegistry`:
    *   **Title**: Dynamic content → `Name` (file name from trigger).
    *   **Status Value**: `Error`
    *   **ProcessedTime**: Expression → `utcNow()`
2.  Add **OneDrive – Append file** to `audit_log.txt`:
    *   **Content**: `concat('[', utcNow(), '] | Stage: Confidence Gate | Status: FAIL | Notes: Confidence below 0.80 - document rejected', decodeUriComponent('%0A'))`
3.  Add **Send an email (V2)**: Notify the uploader email that the invoice was rejected due to low extraction confidence.

All subsequent steps are **inside the "If Yes" branch** of `Check AI Confidence`.

---

#### Step 12: Vendor Validation via REST API (Inside "If Yes")
1.  **Add an action** → **HTTP** (Premium).
    *   **Method**: `GET`
    *   **URI**: `https://jsonplaceholder.typicode.com/users/1` *(simulating a vendor registry lookup)*
2.  Rename to `Validate Vendor via API`.
3.  After this action, add **OneDrive – Append file** to audit log:
    *   **Content**: `concat('[', utcNow(), '] | Stage: Vendor Validation | InvoiceID: ', outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString'], ' | Status: OK | Notes: Vendor API responded ', string(outputs('Validate_Vendor_via_API')?['statusCode']), decodeUriComponent('%0A'))`
4.  Rename log action to `Log: Vendor Validation`.

---

#### Step 13: SharePoint Online — PO Lookup
1.  Add **SharePoint Online – Get rows (V2)**:
    *   **Server / Database**: Your SharePoint Online details.
    *   **Table name**: `[dbo].[PurchaseOrders]`
    *   **Filter Query**: Expression →
        `concat('VendorName eq ''', outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/VendorName/valueString'], '''')`
2.  Rename to `Lookup PO in SharePoint`.
3.  Add audit log append:
    *   **Content**: `concat('[', utcNow(), '] | Stage: PO Lookup | Status: OK | Notes: Query executed', decodeUriComponent('%0A'))`
4.  Rename log action to `Log: PO Lookup`.

---

#### Step 14: PO Match Check Condition
1.  Add **Condition**:
    *   **Left side**: Expression → `length(body('Lookup_PO_in_Dataverse')?['value'])`
    *   **Operator**: `is greater than`
    *   **Right side**: `0`
2.  Rename to `Check PO Found`.

**In the "If No" branch (no PO match):**
1.  Add **SharePoint – Create item** → `InvoiceRegistry` with `Status = Error`, `ProcessedTime = utcNow()`.
2.  Add audit log entry: `'Stage: PO Check | Status: FAIL | Notes: No matching PO found'`
3.  Add **Send an email (V2)**: Notify finance team — no PO found for this vendor.

All subsequent steps are **inside the "If Yes" branch** of `Check PO Found`.

---

#### Step 15: Send Vendor Acknowledgement Email
1.  Inside `Check PO Found` **If Yes**: Add **Send an email (V2)**:
    *   **To**: Your M365 email (representing the vendor contact).
    *   **Subject**: Expression → `concat('Invoice Received: ', outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString'])`
    *   **Body**: `Your invoice has been received and is under review. You will be notified of the outcome shortly.`
2.  Rename to `Email: Vendor Acknowledgement`.
3.  Add audit log entry: `'Stage: Vendor Notified | Status: OK | Notes: Acknowledgement sent'`

---

#### Step 16: Approval Routing Condition
1.  Add **Condition**:
    *   **Left side**: Expression →
        `float(coalesce(outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value'], '0'))`
    *   **Operator**: `is greater than`
    *   **Right side**: `5000`
2.  Rename to `Check Approval Required`.

**In the "If Yes" branch (approval required):**

1.  Add **Approvals – Start and wait for an approval**:
    *   **Approval type**: `Approve/Reject - First to respond`
    *   **Title**: Expression → `concat('Invoice Approval Required: ', outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString'])`
    *   **Assigned to**: Your M365 email address (representing the manager).
    *   **Details**: Expression →
        `concat('Vendor: ', outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/VendorName/valueString'], '\nAmount Due: $', string(outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value']), '\nFile: ', triggerOutputs()?['body/Name'])`
2.  Rename to `Manager Approval Request`.
3.  After the approval action, add **Condition**:
    *   **Left side**: Dynamic content → `Outcome` (from `Manager Approval Request`).
    *   **Operator**: `is equal to`
    *   **Right side**: `Approve`
4.  Rename to `Check Approval Outcome`.

In the **If No (Rejected)** branch of `Check Approval Outcome`:
1.  Add **SharePoint – Create item** → `InvoiceRegistry` with Status `Rejected`, `ApprovedBy = Manager`.
2.  Add **Send an email (V2)** → vendor rejection notification.
3.  Add audit log: `'Stage: Approval | Status: REJECTED | Notes: Manager rejected'`

**In the "If No" branch of `Check Approval Required` (auto-approve ≤ $5,000):**
All posting steps below also run here — duplicate them or use the approved path below for both branches.

---

#### Step 17: Post to Dataverse (Approved Path)
*(This step runs in both: the "Approve" outcome of `Check Approval Outcome` AND the "If No" branch of `Check Approval Required`.)*

1.  Add **Microsoft Dataverse – Add a new row**:
    *   **Table name**: `pa_ApprovedInvoices`
    *   **pa_InvoiceID**: Expression → `outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString']`
    *   **pa_VendorName**: Expression → `outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/VendorName/valueString']`
    *   **pa_AmountDue**: Expression → `float(outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value'])`
    *   **pa_PONumber**: Expression → `body('Lookup_PO_in_Dataverse')?['value']?[0]?['PONumber']`
    *   **pa_ApprovedBy**: `Power Automate Auto-Approved` (or `Manager` if approval was required).
    *   **pa_ApprovedDate**: Expression → `utcNow()`
2.  Rename to `Post to Dataverse Ledger`.

---

#### Step 18: Post to SharePoint InvoiceRegistry
1.  Add **SharePoint – Create item** → `InvoiceRegistry`:
    *   **Title**: Expression → `outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString']`
    *   **VendorName**: Expression → `outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/VendorName/valueString']`
    *   **AmountDue**: Expression → `float(outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value'])`
    *   **PONumber**: Expression → `body('Lookup_PO_in_Dataverse')?['value']?[0]?['PONumber']`
    *   **Status Value**: `Approved`
    *   **ProcessedTime**: Expression → `utcNow()`
2.  Rename to `Post to SP InvoiceRegistry`.
3.  Add audit log: `'Stage: Dual Write | Status: OK | Notes: Written to Dataverse and SharePoint'`

---

#### Step 19: Final Approval Notification
1.  Add **Send an email (V2)**:
    *   **To**: Your M365 email.
    *   **Subject**: Expression → `concat('Invoice Approved & Posted: ', outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString'])`
    *   **Body**: Include invoice ID, vendor, amount, PO number, and processing timestamp.
2.  Rename to `Email: Final Approval Notification`.

---

#### Step 20: Create Pipeline Run Log Entry (End of Flow)
1.  At the **top level** of the flow (after all branches), add **SharePoint – Create item** → `PipelineRunLog`:
    *   **Title**: Dynamic content → `Name` (file name from trigger).
    *   **RunStatus Value**: `Success`
    *   **AmountDue**: Expression → `float(coalesce(outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value'], '0'))`
    *   **VendorName**: Expression → `outputs('AI_Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/VendorName/valueString']`
    *   **RunTime**: Expression → `utcNow()`
2.  Rename to `Create Pipeline Run Log`.
3.  Add a final audit log entry: `'Stage: Pipeline Complete | Status: OK | Notes: All stages completed successfully'`
4.  Click **Save**.

---

#### Step 21: Configure Run-After for Error Handling
For each of the following actions, configure **run-after** to also execute on **has failed** and **has timed out**:
*   `Validate Vendor via API`
*   `Lookup PO in SharePoint`
*   `Post to Dataverse Ledger`
*   `Post to SP InvoiceRegistry`

On each failure path, add a `PipelineRunLog` entry with `RunStatus = Error` and an audit log entry with `Status: FAIL`.

---

### 5. Build Flow 2 — EI_DailySummaryReport

#### Step 22: Create the Report Flow
1.  Inside `EnterpriseInvoiceSolution`, click **New → Automation → Cloud flow → Scheduled**.
2.  **Flow name**: `EI_DailySummaryReport`.
3.  **Repeat every**: 1 Day. **At hours**: 9 (09:00 UTC). Click **Create**.

#### Step 23: Query PipelineRunLog
1.  **+ New step** → **SharePoint – Get items**:
    *   **Site Address**: Your SharePoint site.
    *   **List Name**: `PipelineRunLog`
    *   **Filter Query**: Expression →
        `concat('RunTime ge ''', addDays(utcNow(), -1), '''')`
2.  Rename to `Get Yesterday Run Logs`.

#### Step 24: Compose Summary Counts
1.  Add **Compose** (Data Operation):
    *   **Inputs**: Expression →
        `concat('Total Processed: ', string(length(body('Get_Yesterday_Run_Logs')?['value'])), decodeUriComponent('%0A'), 'Approved: ', string(length(filter(body('Get_Yesterday_Run_Logs')?['value'], item => equals(item?['RunStatus']?['Value'], 'Success')))), decodeUriComponent('%0A'), 'Rejected/Error: ', string(length(filter(body('Get_Yesterday_Run_Logs')?['value'], item => not(equals(item?['RunStatus']?['Value'], 'Success'))))))`
2.  Rename to `Compose Daily Summary`.

#### Step 25: Send Daily Report Email
1.  Add **Send an email (V2)**:
    *   **To**: Your M365 email (representing the Finance Director).
    *   **Subject**: Expression → `concat('Daily Invoice Processing Report - ', formatDateTime(utcNow(), 'yyyy-MM-dd'))`
    *   **Body**: Dynamic content → `Outputs` from `Compose Daily Summary`.
2.  Rename to `Send Daily Report`.
3.  Click **Save**.

---

### 6. Complete Flow Architecture Summary

```
EI_VendorInvoiceOrchestrator:
  [File Upload Trigger]
    → [Get Invoice File]
    → [AI Extract Invoice Data] → [Log: AI Extraction]
    → [Check AI Confidence ≥ 0.80]
        If No: → [InvoiceRegistry: Error] → [Log: Rejected] → [Email]
        If Yes:
          → [Validate Vendor via API] → [Log: Vendor Validation]
          → [Lookup PO in SharePoint]        → [Log: PO Lookup]
          → [Check PO Found]
              If No: → [InvoiceRegistry: Error] → [Log] → [Email]
              If Yes:
                → [Email: Vendor Acknowledgement] → [Log]
                → [Check Approval Required (AmountDue > $5,000)]
                    If Yes: → [Manager Approval Request]
                                → [Check Approval Outcome]
                                    If Rejected: → [InvoiceRegistry: Rejected] → [Email]
                                    If Approved: → (posting steps below)
                    If No (≤$5,000): → (posting steps below)
                → [Post to Dataverse Ledger]    → [Log: Dual Write]
                → [Post to SP InvoiceRegistry]
                → [Email: Final Approval Notification]
    → [Create Pipeline Run Log]
    → [Log: Pipeline Complete]

EI_DailySummaryReport:
  [Recurrence: 09:00 UTC Daily]
    → [Get Yesterday Run Logs]
    → [Compose Daily Summary]
    → [Send Daily Report]
```

---

### 7. References
*   [AI Builder – Invoice Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [Power Automate Approvals Documentation](https://learn.microsoft.com/en-us/power-automate/modern-approvals)
*   [SharePoint Online connector – Get rows (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Microsoft Dataverse – Add a new row](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#create-a-new-row)
*   [SharePoint Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Power Platform ALM and Deployment](https://learn.microsoft.com/en-us/power-platform/alm/overview-alm)
