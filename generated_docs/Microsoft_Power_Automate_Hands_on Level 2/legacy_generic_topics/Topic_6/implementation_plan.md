# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 6: Build a Multi-API Data Aggregation Workflow (Step-by-Step Guide)

This guide walks you through building a Multi-API Data Aggregation Workflow. You will pre-create OneDrive folders, provision SharePoint metrics log tables, set instant triggers accepting Customer ID parameters, configure HTTP GET clients targeting three endpoints, parse JSON schemas, filter tasks arrays, select ticket arrays, run mathematical rate calculations, compile unified JSON objects, save files, and capture api outages.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create the following subfolders:
    *   `ConsolidatedData` (folder for output JSON data snapshots)
    *   `SyncLogs` (folder for exception log files)
5.  Confirm target directories exist.

---

### Step 2: Execute SharePoint Customer Metrics Table Provisioning Script

Create the relational table to log aggregated client metrics.

1.  Open your database query tool.
2.  Execute the following script to provision the table:
    **List Column Specifications (`CustomerMetrics`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **CustomerID** | `CustomerID` | Number | Target field |
| **FullName** | `FullName` | Single line of text | Target field |
| **EmailAddress** | `EmailAddress` | Single line of text | Target field |
| **TotalTickets** | `TotalTickets` | Number | Target field |
| **CompletionRate** | `CompletionRate` | Single line of text | Target field |
| **LogTime** | `LogTime` | Date and Time | Target field |

3.  Confirm the table is provisioned.

---

### Step 3: Initialize Instant Flow and Configure HTTP API Queries

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Instant**.
4.  Configure flow parameters:
    *   **Flow name:** `MultiApiAggregator`
    *   **Trigger:** Select **Manually trigger a flow**.
5.  Click **Create**.
6.  Inside the manual trigger card, click **+ Add an input** -> select **Number** -> name the input field: `CustomerID`.
7.  Click **+ New step** -> select **HTTP - HTTP**. Rename it: `GetCustomerProfile`.
    *   **Method:** Select **GET**.
    *   **URI:** Type: `https://jsonplaceholder.typicode.com/users/@{triggerBody()?['number']}`.
8.  Click **+ New step** -> select **HTTP - HTTP**. Rename it: `GetCustomerActivity`.
    *   **Method:** Select **GET**.
    *   **URI:** Type: `https://jsonplaceholder.typicode.com/posts?userId=@{triggerBody()?['number']}`.
9.  Click **+ New step** -> select **HTTP - HTTP**. Rename it: `GetCustomerTasks`.
    *   **Method:** Select **GET**.
    *   **URI:** Type: `https://jsonplaceholder.typicode.com/todos?userId=@{triggerBody()?['number']}`.
*   *Official Reference:* [HTTP Web Connector reference details](https://learn.microsoft.com/en-us/connectors/http/).

---

### Step 4: Add Parse JSON Cards for Response Bodies

Extract properties from the raw responses to expose distinct dynamic tokens.

1.  Click **+ New step** -> select **Parse JSON - Data Operations**. Rename it: `ParseProfile`.
    *   **Content:** Select dynamic token **Body** from `GetCustomerProfile`.
    *   Click **Generate from sample** -> paste a sample profile payload -> click **Done**.
2.  Click **+ New step** -> select **Parse JSON - Data Operations**. Rename it: `ParseActivity`.
    *   **Content:** Select dynamic token **Body** from `GetCustomerActivity`.
    *   Click **Generate from sample** -> paste a sample list of posts -> click **Done**.
3.  Click **+ New step** -> select **Parse JSON - Data Operations**. Rename it: `ParseTasks`.
    *   **Content:** Select dynamic token **Body** from `GetCustomerTasks`.
    *   Click **Generate from sample** -> paste a sample list of task objects -> click **Done**.
*   *Official Reference:* [Parse JSON action details in Power Automate](https://learn.microsoft.com/en-us/power-automate/data-operations#use-the-parse-json-action).

---

### Step 5: Filter Completed Tasks and Select ticket Titles

Filter array objects and clean list properties in memory without loops.

1.  Click **+ New step** -> select **Filter array - Data Operations**. Rename it: `FilterCompletedTasks`.
    *   **From:** Select the outputs of `ParseTasks` (or `Body` token value array).
    *   **Condition:**
        *   Left: Select dynamic token **completed** from `ParseTasks`.
        *   Operator: Select **is equal to**.
        *   Right: Select **Expression (fx)** -> type `true` -> click **OK**.
2.  Click **+ New step** -> select **Select - Data Operations**. Rename it: `SelectTicketTitles`.
    *   **From:** Select the outputs of `ParseActivity` (value array).
    *   **Map:**
        *   Left (Key): Type `Title`.
        *   Right (Value): Select **Expression (fx)** -> type: `item()?['title']` -> click **OK**.

---

### Step 6: Compute completion Rates and Compose Unified JSON

1.  Click **+ New step** -> select **Compose - Data Operations**. Rename it: `CalculateCompletionRate`.
    *   **Inputs:** Select **Expression (fx)** -> type:
        `if(equals(length(body('ParseTasks')), 0), '0', string(mul(div(float(length(body('FilterCompletedTasks'))), float(length(body('ParseTasks')))), 100)))`
        Click **OK** (calculates completion rate percentage safely).
2.  Click **+ New step** -> select **Compose - Data Operations**. Rename it: `ComposeUnifiedDataset`.
    *   **Inputs:** Paste the following JSON, mapping dynamically:
        ```json
        {
          "CustomerID": @{triggerBody()?['number']},
          "ConsolidatedTime": "@{utcNow()}",
          "Profile": {
            "FullName": "@{body('ParseProfile')?['name']}",
            "Email": "@{body('ParseProfile')?['email']}",
            "Company": "@{body('ParseProfile')?['company/name']}"
          },
          "Activity": {
            "RecentTickets": @{body('SelectTicketTitles')},
            "TotalTicketsCount": @{length(body('ParseActivity'))}
          },
          "Metrics": {
            "TotalTasks": @{length(body('ParseTasks'))},
            "CompletedTasks": @{length(body('FilterCompletedTasks'))},
            "CompletionRate": "@{outputs('CalculateCompletionRate')}%"
          }
        }
        ```

---

### Step 7: Load SNAPSHOTS to OneDrive and SharePoint Online

1.  Click **+ New step** -> select **Create file - OneDrive for Business**. Rename it: `SaveConsolidatedJSON`.
    *   **Folder Path:** Select `/PowerAutomateWork/ConsolidatedData`.
    *   **File Name:** Type `customer_health_summary_@{triggerBody()?['number']}.json`.
    *   **File Content:** Map outputs of `ComposeUnifiedDataset`.
    *   *Note: Set Overwrite to True.*
2.  Click **+ New step** -> select **Create item - SharePoint**.
    *   Select Server, Database, and Table `Tbl_CustomerMetrics`.
    *   **CustomerID:** `triggerBody()?['number']`
    *   **FullName:** `body('ParseProfile')?['name']`
    *   **EmailAddress:** `body('ParseProfile')?['email']`
    *   **TotalTickets:** `length(body('ParseActivity'))`
    *   **CompletionRate:** `outputs('CalculateCompletionRate')`
    *   **LogTime:** `utcNow()`
3.  Click **+ New step** -> select **Append to text file - OneDrive for Business**. Rename it: `LogAggregationErrors`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/aggregation_errors.txt`.
    *   **File Content:** Select expression -> type:
        `concat('Failed data aggregation for Customer ID: ', triggerBody()?['number'], ' - Time: ', utcNow(), decodeUriComponent('%0A'))`
        Click **OK`.
4.  **Configure Run After:**
    *   Click the three dots (`...`) icon on `LogAggregationErrors` -> select **Configure run after**.
    *   Check: **has failed**, **is skipped**, and **has timed out** on `SaveConsolidatedJSON`.
    *   Uncheck **is successful** and click **Done**.
5.  Click **Save**.

---

### Step 8: E2E Verification Run

1.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
2.  In the trigger prompt, type `CustomerID` value: `1` -> click **Run flow**.
3.  Confirm flow executes successfully:
    *   HTTP GET pulls profile, posts, and tasks metrics for user ID `1`.
    *   JSON schemas parse cleanly.
    *   Filter Array extracts completed tasks count, and Select extracts ticket titles.
    *   Completion rate computes.
    *   Unified JSON is written to OneDrive `/ConsolidatedData/customer_health_summary_1.json`.
    *   `Tbl_CustomerMetrics` inserts a log row matching user ID 1.
4.  **Test Failure:** Run again, type ID `999` (non-existent customer code). Confirm the HTTP card returns 404, the Switch exception catches the failure, writes trace entries to `aggregation_errors.txt` on OneDrive, and fails gracefully.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Parse JSON fails: Schema validation error** | Endpoint returned array but schema expected object. | When writing schemas manually, ensure array outputs match bracket arrays patterns `[ ... ]`. To resolve schemas differences, run the query once, copy the HTTP body result, and click "Generate from sample" in Parse JSON card. |
| **CalculateCompletionRate fails: Division by zero** | Customer has 0 tasks loaded. | Wrap division calculations in conditional logic checks: `if(equals(length(body('ParseTasks')), 0), '0', ...)`. This bypasses division operations if denominator evaluates to 0. |

*For general troubleshooting support, consult [Microsoft Learn: Troubleshooting flow run issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
