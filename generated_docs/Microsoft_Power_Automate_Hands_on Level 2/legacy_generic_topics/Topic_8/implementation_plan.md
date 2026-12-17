# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 8: Build a Scalable File Processing Workflow (Step-by-Step Guide)

This guide walks you through building a Scalable Inbound Document Gateway. You will pre-create OneDrive folders, provision the SharePoint registry list, set file triggers, build substring extension variables, configure size and format validation gates, write Switch routers, execute catalog registrations, send success/failure emails, and capture execution outages.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create the following subfolders:
    *   `IncomingUploads` (folder for incoming files)
    *   `Archive`
    *   `Archive/DataSheets` (folder for Excel files)
    *   `Archive/Reports` (folder for PDF files)
    *   `Archive/Texts` (folder for TXT and Word files)
    *   `Archive/Corrupt` (folder for oversized or bad format files)
    *   `SyncLogs` (folder for exception log files)
5.  Confirm target directories exist.

---

### Step 2: Provision SharePoint Registry List

Set up the central list to catalogue processed document logs.

1.  Navigate to your SharePoint Site home portal.
2.  Create a list named: **DocumentRegistry**
3.  Add custom columns to the list:
    *   `FileSize` Column: Type **Number** -> click Save.
    *   `Category` Column: Type **Single line of text** -> click Save.
    *   `StoragePath` Column: Type **Single line of text** -> click Save.
    *   `UploadedBy` Column: Type **Single line of text** -> click Save.
    *   `UploadTime` Column: Type **Date and time** -> click Save.
4.  Confirm list is ready.
*   *Official Reference:* [Create a list in SharePoint](https://learn.microsoft.com/en-us/sharepoint/sharepoint-lists).

---

### Step 3: Initialize flow and Configure Extension Extractors

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Automated**.
4.  Configure parameters:
    *   **Flow name:** `InboundDocumentGateway`
    *   **Trigger:** Search and select **When a file is created (properties only) - OneDrive for Business**.
5.  Click **Create**.
6.  Configure trigger parameters:
    *   **Folder:** Select `/PowerAutomateWork/IncomingUploads`.
7.  Click **+ New step** -> select **Initialize variable - Variables**.
    *   **Name:** `VarExtension`
    *   **Type:** Select **String**.
8.  Click **+ New step** -> select **Initialize variable - Variables**.
    *   **Name:** `VarCategory`
    *   **Type:** Select **String**.
9.  Click **+ New step** -> select **Compose - Data Operations**. Rename it: `ExtractFileExtension`.
    *   **Inputs:** Select expression -> type:
        `toLower(last(split(triggerBody()?['Name'], '.')))`
        Click **OK`.
10. Click **+ New step** -> select **Set variable - Variables**. Set `VarExtension` to outputs of `ExtractFileExtension`.
11. Click **Save**.

---

### Step 4: Configure File Size and Format Validation Gates

Verify file boundaries (10KB to 5MB) and check if format is supported.

1.  Click **+ New step** -> select **Condition - Control**. Rename it: `CheckFileSizeAndFormat`.
    *   **And Logic:**
        *   **Row 1 (Min Size):** Left: `triggerBody()?['Size']` is greater than or equal to `10000` (10KB).
        *   **Row 2 (Max Size):** Left: `triggerBody()?['Size']` is less than or equal to `5000000` (5MB).
        *   **Row 3 (Extension list):**
            *   Left: Select expression -> type: `contains(createArray('pdf', 'txt', 'docx', 'xlsx'), variables('VarExtension'))`. Click **OK**.
            *   Operator: **is equal to**.
            *   Right: Select expression -> type `true` -> click **OK**.
2.  Configure `CheckFileSizeAndFormat` branches:
    *   **If No (Validation Failed - Reject):**
        *   Add action: **Copy file - OneDrive for Business** to `/PowerAutomateWork/Archive/Corrupt`.
        *   Add action: **Delete file - OneDrive for Business** on trigger file ID.
        *   Add action: **Send an email (V2) - Office 365 Outlook**.
            *   **To:** `triggerBody()?['Author']` (uploader).
            *   **Subject:** `File Ingestion Rejected - @{triggerBody()?['Name']}`.
            *   **Body:** State that the file was rejected because it exceeded 5MB, was smaller than 10KB, or used an unsupported format.
    *   **If Yes (Validation Passed - Process):**
        *   Configure Switch and catalog actions inside this branch in Step 5.

---

### Step 5: Configure switch Categories Routing

1.  Inside `CheckFileSizeAndFormat`'s **If Yes** branch, click **Add an action** -> select **Switch - Control**.
    *   **On:** Map to `variables('VarExtension')`.
    *   Configure Case branches:
        *   **Case 1 (Excel Sheets):**
            *   Value matches: `xlsx`
            *   Add action: **Set variable**. Set `VarCategory` to `Data`.
            *   Add action: **Copy file** to `/PowerAutomateWork/Archive/DataSheets`.
        *   **Case 2 (PDF Reports):**
            *   Value matches: `pdf`
            *   Add action: **Set variable**. Set `VarCategory` to `Reports`.
            *   Add action: **Copy file** to `/PowerAutomateWork/Archive/Reports`.
        *   **Case 3 (Text Files):**
            *   Value matches: `txt`
            *   Add action: **Set variable**. Set `VarCategory` to `Documents`.
            *   Add action: **Copy file** to `/PowerAutomateWork/Archive/Texts`.
        *   **Case 4 (Word Documents):**
            *   Value matches: `docx`
            *   Add action: **Set variable**. Set `VarCategory` to `Documents`.
            *   Add action: **Copy file** to `/PowerAutomateWork/Archive/Texts`.
2.  Below the Switch container (still inside the **If Yes** branch):
    *   Add action: **Delete file - OneDrive for Business** on trigger file ID (completes the move).
    *   Add action: **Create item - SharePoint**. Select site and list `DocumentRegistry`.
        *   **Title:** `triggerBody()?['Name']`
        *   **FileSize:** `triggerBody()?['Size']`
        *   **Category:** `variables('VarCategory')`
        *   **StoragePath:** `concat('/PowerAutomateWork/Archive/', variables('VarCategory'))`
        *   **UploadedBy:** `triggerBody()?['Author']` (or email token)
        *   **UploadTime:** `utcNow()`
    *   Add action: **Send an email (V2) - Office 365 Outlook**.
        *   **To:** `triggerBody()?['Author']`
        *   **Subject:** `File Processed Successfully - @{triggerBody()?['Name']}`
        *   **Body:** Detail file parameters, size, category, and target path.

---

### Step 6: Configure Exception Log captures

1.  **Below the CheckFileSizeAndFormat card** (at the very bottom of the flow canvas), click **Add an action** -> select **Append to text file - OneDrive for Business**. Rename it: `LogGatewayErrors`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/processing_errors.txt`.
    *   **File Content:** Select expression -> type:
        `concat('Failed gateway execution for file: ', triggerBody()?['Name'], ' - Time: ', utcNow(), decodeUriComponent('%0A'))`
        Click **OK**.
2.  **Configure Run After:**
    *   Click the three dots (`...`) icon on `LogGatewayErrors` -> select **Configure run after**.
    *   Check: **has failed**, **is skipped**, and **has timed out** on `CheckFileSizeAndFormat`.
    *   Uncheck **is successful** and click **Done**.
3.  Click **Save**.

---

### Step 7: Test and Verify the Gateway

1.  Open your SharePoint site list `DocumentRegistry`. Ensure it is empty.
2.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
3.  Create a sample text file `notes.txt` containing some dummy text (ensure size is > 10KB, e.g. repeat sentences).
4.  Upload `notes.txt` to OneDrive `/PowerAutomateWork/IncomingUploads/`.
5.  Confirm flow triggers:
    *   Verify name is split and extension returns `txt`.
    *   Verify size checks pass, Case 3 executes, file moves to `/Archive/Texts/`, and deletes from queue.
    *   Confirm SharePoint list adds registry log, and a success confirmation email arrives in your inbox.
6.  **Test Format Rejection:** Upload `image.png` (unsupported format). Confirm the flow rejects the file, moves it to `/Archive/Corrupt/`, and sends a rejection email.
7.  **Test Size Rejection:** Upload a blank text file (0 bytes). Confirm the flow rejects the file and sends a rejection email.

---

### Step 8: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Extension splitter returns bad casing** | Capitalized upload names (e.g. `DATA.XLSX`) mismatch Case branches. | In the extension composition formula, wrap variables in lowercase converters: `toLower(last(split(triggerBody()?['Name'], '.')))`. |
| **Send Email fails: Null author parameters** | The trigger didn't catch Author fields. | For service accounts uploads, Author tokens can return null. Configure a fallback email parameter in the To field: `coalesce(triggerBody()?['Author'], 'admin@yourdomain.com')`. |

*For general troubleshooting support, consult [Microsoft Learn: Troubleshooting flow run issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
