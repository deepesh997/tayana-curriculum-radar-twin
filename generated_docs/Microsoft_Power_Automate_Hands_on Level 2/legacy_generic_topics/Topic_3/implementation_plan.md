# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 3: Build a Bulk Data Migration Engine (Step-by-Step Guide)

This guide walks you through building a Bulk Data Migration Engine. You will pre-create OneDrive folders, provision SharePoint employee tables, set trigger properties, configure Excel row reader paginations, build Select maps, run Filter Array in-memory duplicate checks, set loop concurrency bounds to 50, execute concurrent database writes, archive workbooks, and write migration JSON metrics.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create the following subfolders:
    *   `MigrationQueue` (folder for incoming migration spreadsheets)
    *   `Archive`
    *   `Archive/Migrations` (folder for archived sheets)
    *   `SyncLogs` (folder for report JSON logs and exceptions)
5.  Confirm target directories exist.

---

### Step 2: Execute SharePoint Employees Table Provisioning Script

Create the database table to store migrated employees.

1.  Open your database query tool.
2.  Execute the following script to provision the table:
    **List Column Specifications (`Employees`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **EmployeeID** | `EmployeeID` | Single line of text | Target field |
| **FirstName** | `FirstName` | Single line of text | Target field |
| **LastName** | `LastName` | Single line of text | Target field |
| **EmailAddress** | `EmailAddress` | Single line of text | Target field |
| **Department** | `Department` | Single line of text | Target field |
| **Salary** | `Salary` | Currency / Number | Target field |
| **MigrationDate** | `MigrationDate` | Date and Time | Target field |

3.  Confirm the table is provisioned.

---

### Step 3: Initialize flow and Excel Online Row Reader

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Automated**.
4.  Configure flow parameters:
    *   **Flow name:** `BulkMigrationEngine`
    *   **Trigger:** Search and select **When a file is created (properties only) - OneDrive for Business**.
5.  Click **Create**.
6.  Configure trigger parameters:
    *   **Folder:** Select `/PowerAutomateWork/MigrationQueue`.
7.  Click **+ New step** -> select **List rows present in a table - Excel Online (Business)**.
    *   **Location:** Select **OneDrive for Business**.
    *   **Document Library:** Select **OneDrive**.
    *   **File:** Map to trigger **File identifier** dynamic token.
    *   **Table:** Type: `MigrationData`.
8.  **Enable Pagination Settings:**
    *   Click the three dots (`...`) on the **List rows present in a table** card -> select **Settings**.
    *   Toggle **Pagination** to **On**.
    *   Type `5000` in the **Threshold** text input.
    *   Click **Done**.
*   *Official Reference:* [Excel Online (Business) Connector action guides](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/).

---

### Step 4: Retrieve Validation Keys in Bulk

Fetch all current employee records from the legacy database in a single query.

1.  Click **+ New step** below Excel card -> select **Get items - SharePoint**. Rename it: `QueryExistingEmployees`.
    *   Select Server, Database, and Table `Tbl_Employees`.
2.  Click **+ New step** -> select **Select - Data Operations**. Rename it: `SelectEmailsArray`.
    *   **From:** Select the **value** dynamic token from the `QueryExistingEmployees` card.
    *   **Map:**
        *   Left (Key): Type `EmailAddress`.
        *   Right (Value): Select **Expression (fx)** -> type: `item()?['EmailAddress']`. Click **OK**.
*   *Official Reference:* [Data Operations Select Action Reference](https://learn.microsoft.com/en-us/power-automate/data-operations#use-the-select-action).

---

### Step 5: Filter New and Duplicate Records in Memory

1.  Click **+ New step** below Select card -> select **Filter array - Data Operations**. Rename it: `FilterNewInserts`.
    *   **From:** Select the **value** dynamic token from the Excel **List rows present in a table** card.
    *   **Condition:**
        *   Left: Select **Expression (fx)** -> type: `body('Select_Emails_Array')`. Click **OK**.
        *   Operator: Select **does not contain**.
        *   Right: Select **Expression (fx)** -> type: `item()?['Email']`. Click **OK**.
2.  Click **+ New step** -> select **Filter array - Data Operations**. Rename it: `FilterDuplicateUpdates`.
    *   **From:** Select the **value** dynamic token from the Excel **List rows present in a table** card.
    *   **Condition:**
        *   Left: Select **Expression (fx)** -> type: `body('Select_Emails_Array')`. Click **OK**.
        *   Operator: Select **contains**.
        *   Right: Select **Expression (fx)** -> type: `item()?['Email']`. Click **OK**.
*   *Official Reference:* [Data Operations Filter Array action details](https://learn.microsoft.com/en-us/power-automate/data-operations#use-the-filter-array-action).

---

### Step 6: Configure Loops and Concurrent SharePoint Writes

1.  Click **+ New step** below Filter cards -> select **Apply to each - Control**. Rename it: `LoopInserts`.
    *   **Select an output:** Map to outputs of `FilterNewInserts`.
    *   **Enable Concurrency settings:** Click `...` on `LoopInserts` -> select **Settings** -> toggle Concurrency Control to **On** -> set Parallelism slider to `50` -> click **Done**.
    *   **Inside LoopInserts:**
        *   Add action: **Create item - SharePoint**. Select table `Tbl_Employees`.
        *   **EmployeeID:** Select expression -> `item()?['EmployeeID']`.
        *   **FirstName:** Select expression -> `item()?['FirstName']`.
        *   **LastName:** Select expression -> `item()?['LastName']`.
        *   **EmailAddress:** Select expression -> `item()?['Email']`.
        *   **Department:** Select expression -> `item()?['Department']`.
        *   **Salary:** Select expression -> `float(item()?['Salary'])`.
        *   **MigrationDate:** Select expression -> `utcNow()`.
2.  Click **+ New step** below `LoopInserts` loop -> select **Apply to each - Control**. Rename it: `LoopUpdates`.
    *   **Select an output:** Map to outputs of `FilterDuplicateUpdates`.
    *   **Enable Concurrency settings:** Click `...` on `LoopUpdates` -> select **Settings** -> toggle Concurrency Control to **On** -> set Parallelism slider to `50` -> click **Done**.
    *   **Inside LoopUpdates:**
        *   Add action: **Update item - SharePoint**. Select table `Tbl_Employees`.
        *   **Row ID:** Select expression -> `item()?['EmployeeID']` (primary key). Map other columns using identical properties.

---

### Step 7: Archive Worksheets and Output Run Metrics

1.  Click **+ New step** below the `LoopUpdates` loop -> select **Copy file - OneDrive for Business**.
    *   **File:** Map to trigger **File identifier** token.
    *   **Destination Folder:** Specify `/PowerAutomateWork/Archive/Migrations`.
2.  Click **+ New step** -> select **Delete file - OneDrive for Business**.
    *   **File Identifier:** Map to trigger **File identifier** token.
3.  Click **+ New step** -> select **Create file - OneDrive for Business**. Rename it: `WriteMigrationReport`.
    *   **Folder Path:** Select `/PowerAutomateWork/SyncLogs`.
    *   **File Name:** Select expression -> `concat('migration_report_', utcNow('yyyyMMdd_HHmmss'), '.json')`.
    *   **File Content:** Paste the following JSON, mapping filter outputs:
        ```json
        {
          "MigrationRunTime": "@{utcNow()}",
          "NewInsertsLoaded": @{length(body('Filter_New_Inserts'))},
          "DuplicateUpdatesMerged": @{length(body('Filter_Duplicate_Updates'))},
          "TotalImported": @{length(outputs('List_rows_present_in_a_table')?['body/value'])}
        }
        ```
4.  Click **+ New step** -> select **Append to text file - OneDrive for Business**. Rename it: `LogMigrationErrors`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/migration_errors.txt`.
    *   **File Content:** Select expression -> `concat('Critical: Bulk migration pipeline crashed - Time: ', utcNow(), decodeUriComponent('%0A'))`.
    *   Configure Run After: Click `...` on `LogMigrationErrors` -> select **Configure run after** -> check **has failed**, **is skipped**, and **has timed out** on `WriteMigrationReport` -> click **Done**.
5.  Click **Save**.

---

### Step 8: Test and Verify the Migration Engine

1.  Create a sample Excel workbook locally with a table named `MigrationData` containing:
    | EmployeeID | FirstName | LastName | Email | Department | Salary |
    | :--- | :--- | :--- | :--- | :--- | :--- |
    | E-001 | Ada | Lovelace | ada@computing.org | R&D | 95000.00 |
    | E-002 | Charles | Babbage | charles@difference.org | Hardware | 85000.00 |
2.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
3.  Upload the workbook to OneDrive `/PowerAutomateWork/MigrationQueue/`.
4.  Confirm the flow triggers and executes.
5.  Check SharePoint: `SELECT * FROM Tbl_Employees;`. Confirm both employee rows are inserted.
6.  Upload another Excel workbook where `E-001` has Salary set to `105000.00` and containing a new employee `E-003`.
7.  Run the test. Verify that:
    *   `E-003` is inserted.
    *   `E-001` has their salary updated to `105000.00` without duplicating the row.
    *   The processed workbook is moved to `/Archive/Migrations/`.
    *   `migration_report_datetime.json` is generated inside `/SyncLogs/`.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **List rows fails: Table not found** | Table name does not match. | Verify that the table inside the Excel worksheet is named exactly `MigrationData`. Highlighting cells and selecting "Format as Table" in Excel assigns a table name. Check this name in Excel's Table Design tab. |
| **SharePoint Insert fails: Concurrency locks** | High concurrency (50 threads) locks SharePoint indexes. | If your SharePoint Online repository experiences lock contention, reduce the parallelism slider on the loops from `50` to `20` or `10` in settings. |

*For general troubleshooting support, consult [Microsoft Learn: Troubleshooting flow run issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
