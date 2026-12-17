# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 2: Build an Intelligent Data Validation Pipeline (Step-by-Step Guide)

This guide walks you through building an Intelligent Data Validation Pipeline. You will pre-create OneDrive folders, provision the destination SharePoint list, set file triggers, build line split variables, configure loops with concurrency, compose capitalization casing and phone standardizations, run duplicates checks, ingest records, output batch reports, and log exceptions.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create three folders:
    *   `IncomingLeads` (folder for incoming CSV files)
    *   `Archive`
    *   `Archive/InvalidLeads` (folder for invalid record dumps)
    *   `SyncLogs` (folder for summary JSON files and exceptions)
5.  Confirm target directories exist.

---

### Step 2: Execute SharePoint Destination Table Provisioning Script

Create the database table to store validated leads.

1.  Open your database query tool.
2.  Execute the following script to provision the table:
    **List Column Specifications (`VerifiedLeads`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **LeadID** | `LeadID` | Single line of text | Target field |
| **FirstName** | `FirstName` | Single line of text | Target field |
| **LastName** | `LastName` | Single line of text | Target field |
| **EmailAddress** | `EmailAddress` | Single line of text | Target field |
| **PhoneNumber** | `PhoneNumber` | Single line of text | Target field |
| **Revenue** | `Revenue` | Currency / Number | Target field |
| **IngestTime** | `IngestTime` | Date and Time | Target field |

3.  Confirm the table is provisioned.

---

### Step 3: Initialize Scheduled Flow and Summary Variables

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Automated**.
4.  Configure parameters:
    *   **Flow name:** `LeadsValidationPipeline`
    *   **Trigger:** Search and select **When a file is created (properties only) - OneDrive for Business**.
5.  Click **Create**.
6.  Configure trigger parameters:
    *   **Folder:** Select `/PowerAutomateWork/IncomingLeads`.
7.  Click **+ New step** -> select **Get file content - OneDrive for Business**.
    *   **File Identifier:** Map to trigger **File identifier** dynamic token.
8.  Click **+ New step** -> select **Initialize variable - Variables**.
    *   **Name:** `VarSuccessCount`
    *   **Type:** Select **Integer**.
    *   **Value:** Type `0`.
9.  Click **+ New step** -> select **Initialize variable - Variables**.
    *   **Name:** `VarFailureCount`
    *   **Type:** Select **Integer**.
    *   **Value:** Type `0`.

---

### Step 4: Configure CSV Rows Split and Parallel Loop

Parse the CSV file content into an array and iterate through records in parallel.

1.  Click **+ New step** below variables -> select **Compose - Data Operations**. Rename it: `ComposeRowsArray`.
    *   **Inputs:** Select **Expression (fx)** -> type:
        `split(outputs('Get_file_content')?['body'], decodeUriComponent('%0A'))`
        Click **OK**.
2.  Click **+ New step** -> select **Apply to each - Control**. Rename it: `LoopCSVRows`.
    *   **Select an output:** Map to outputs of `ComposeRowsArray`.
3.  **Enable Concurrency:**
    *   Click the three dots (`...`) on the `LoopCSVRows` card -> select **Settings**.
    *   Toggle **Concurrency Control** to **On**.
    *   Set the **Degree of Parallelism** slider to `20`.
    *   Click **Done**.

---

### Step 5: Configure Columns Splitting and Header Filters

1.  Inside `LoopCSVRows`, click **Add an action** -> select **Compose - Data Operations**. Rename it: `SplitRowColumns`.
    *   **Inputs:** Select **Expression (fx)** -> type: `split(item(), ',')`. Click **OK**.
2.  Click **Add an action** -> select **Condition - Control**. Rename it: `SkipHeader`.
    *   **Left Value:** Select **Expression (fx)** -> type: `outputs('Split_Row_Columns')?[0]`. Click **OK**.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `'LeadID'`.
3.  Configure `SkipHeader` branches:
    *   **If Yes (Header Row):** Do nothing.
    *   **If No (Data Row - Run Validation Checks):**
        *   Proceed to Step 6 by adding all subsequent actions inside this **If No** container.

---

### Step 6: Configure Syntax and Revenue Range Validation Gates

1.  Inside `SkipHeader`'s **If No** branch, click **Add an action** -> select **Condition - Control**. Rename it: `CheckLeadQuality`.
    *   Configure validation rules (And logic):
        *   **Row 1 (ID check):** Left: `empty(outputs('Split_Row_Columns')?[0])` is equal to `false`.
        *   **Row 2 (Name check):** Left: `empty(outputs('Split_Row_Columns')?[1])` is equal to `false`.
        *   **Row 3 (Email check):** Left: `empty(outputs('Split_Row_Columns')?[3])` is equal to `false`.
        *   **Row 4 (Email Domain check):** Left: `outputs('Split_Row_Columns')?[3]` contains `@`.
        *   **Row 5 (Min Revenue check):** Left: `float(outputs('Split_Row_Columns')?[5])` is greater than or equal to `1000`.
2.  Configure `CheckLeadQuality` branches:
    *   **If No (Invalid Lead - Log error and count):**
        *   Add action: **Append to text file - OneDrive for Business**.
            *   **File Path:** Specify `/PowerAutomateWork/Archive/InvalidLeads/invalid_leads_log.txt`.
            *   **File Content:** Select **Expression (fx)** -> type:
                `concat('Row ID: ', outputs('Split_Row_Columns')?[0], ' - Error: Mandatory checks or revenue threshold drop - Time: ', utcNow(), decodeUriComponent('%0A'))`
                Click **OK**.
        *   Add action: **Increment variable - Variables**. Set `VarFailureCount` by `1`.
    *   **If Yes (Valid Format - Proceed to duplicates lookup in Step 7):**
        *   Add actions inside this branch.

---

### Step 7: Configure SharePoint Duplicates Lookup and Database Ingestion

1.  Inside `CheckLeadQuality`'s **If Yes** branch, click **Add an action** -> select **Get items - SharePoint**. Rename it: `QuerySharePointDuplicates`.
    *   Select Server, Database, and Table `Tbl_VerifiedLeads`.
    *   **Filter Query:** Type: `EmailAddress eq '@{outputs('Split_Row_Columns')?[3]}'`.
2.  Click **Add an action** -> select **Condition - Control**. Rename it: `CheckDuplicateStatus`.
    *   **Left Value:** Select **Expression (fx)** -> type: `length(outputs('QuerySharePointDuplicates')?['body/value'])`. Click **OK**.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `0`.
3.  Configure `CheckDuplicateStatus` branches:
    *   **If Yes (New Lead - Insert clean data):**
        *   Add action: **Create item - SharePoint**. Select table `Tbl_VerifiedLeads`.
        *   **LeadID:** `outputs('Split_Row_Columns')?[0]`
        *   **FirstName (Title Case expression):** `concat(toUpper(substring(outputs('Split_Row_Columns')?[1], 0, 1)), toLower(substring(outputs('Split_Row_Columns')?[1], 1)))`
        *   **LastName (Title Case expression):** `concat(toUpper(substring(outputs('Split_Row_Columns')?[2], 0, 1)), toLower(substring(outputs('Split_Row_Columns')?[2], 1)))`
        *   **EmailAddress:** `outputs('Split_Row_Columns')?[3]`
        *   **PhoneNumber (E.164 expression):** `concat('+1-', substring(replace(replace(outputs('Split_Row_Columns')?[4], ' ', ''), '-', ''), 0, 3), '-', substring(replace(replace(outputs('Split_Row_Columns')?[4], ' ', ''), '-', ''), 3, 3), '-', substring(replace(replace(outputs('Split_Row_Columns')?[4], ' ', ''), '-', ''), 6, 4))`
        *   **Revenue:** `float(outputs('Split_Row_Columns')?[5])`
        *   **IngestTime:** `utcNow()`
        *   Add action: **Increment variable - Variables**. Set `VarSuccessCount` by `1`.
    *   **If No (Duplicate Lead - Update details):**
        *   Add action: **Update item - SharePoint**. Select table `Tbl_VerifiedLeads`.
        *   **Row ID:** `outputs('Split_Row_Columns')?[0]` (or target primary key ID). Map fields using identical Title Case and E.164 expressions.
        *   Add action: **Increment variable - Variables**. Set `VarSuccessCount` by `1`.

---

### Step 8: Write Batch Summary JSON File and Exceptions

1.  **Below the LoopCSVRows loop** (outside the loop at the very bottom), click **Add an action** -> select **Create file - OneDrive for Business**. Rename it: `WriteBatchReport`.
    *   **Folder Path:** Select `/PowerAutomateWork/SyncLogs`.
    *   **File Name:** Type `leads_validation_summary.json`.
    *   **File Content:** Paste the following JSON, mapping variable outputs:
        ```json
        {
          "BatchRunTime": "@{utcNow()}",
          "SuccessRows": @{variables('VarSuccessCount')},
          "FailureRows": @{variables('VarFailureCount')},
          "TotalProcessed": @{add(variables('VarSuccessCount'), variables('VarFailureCount'))}
        }
        ```
2.  Click **+ New step** -> select **Append to text file - OneDrive for Business**. Rename it: `LogPipelineErrors`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/validation_pipeline_errors.txt`.
    *   **File Content:** Select **Expression (fx)** -> type:
        `concat('Critical: Leads data validation pipeline crashed. Status: FAILED - Time: ', utcNow(), decodeUriComponent('%0A'))`
        Click **OK**.
3.  **Configure Run After:**
    *   Click the three dots (`...`) icon on `LogPipelineErrors` -> select **Configure run after**.
    *   Check: **has failed**, **is skipped**, and **has timed out** on the preceding `WriteBatchReport` card.
    *   Uncheck **is successful** and click **Done**.
4.  Click **Save**.

---

### Step 9: E2E Validation Run

1.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
2.  Create a sample lead CSV locally:
    ```csv
    LeadID,FirstName,LastName,Email,PhoneNumber,Revenue
    L-901,aLBERT,wESKER,albert@umbrella.corp,123 456 7890,2500.00
    L-902,AdAda,,invalidemail,987-654-3210,500.00
    ```
3.  Upload the CSV to OneDrive folder `/PowerAutomateWork/IncomingLeads/`.
4.  Verify flow trace executes:
    *   Row 1 is valid: Title Case formats name to `Albert Wesker`, phone converts to `+1-123-456-7890`, SharePoint inserts the row, and success count increases.
    *   Row 2 is invalid (missing LastName, bad email, revenue < 1000): routes to Reject, logs error to `invalid_leads_log.txt`, and failure count increases.
5.  Check OneDrive folder `/SyncLogs/`. Confirm `leads_validation_summary.json` is created containing processed counts.

---

### Step 10: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Apply to each fails: input value is not an array** | The split rows array returned null or a single string. | Ensure CSV files contain line break splits. If files originate from Mac/Linux platforms, carriage returns may vary. Use expression: `split(replace(outputs('Get_file_content')?['body'], decodeUriComponent('%0D%0A'), decodeUriComponent('%0A')), decodeUriComponent('%0A'))`. |
| **SharePoint Update fails: ID does not exist** | Row key lookup error. | In the SharePoint Update action, ensure the Row ID field maps to the primary key index matching the SharePoint list. |

*For general troubleshooting support, consult [Microsoft Learn: Troubleshooting flow run issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
