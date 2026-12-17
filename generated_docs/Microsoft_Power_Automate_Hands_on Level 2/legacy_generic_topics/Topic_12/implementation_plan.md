# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 12: Build a Multi-Source Business Data Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Implementation Plan: Level 2 - Topic 12 - Build a Multi-Source Business Data Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Overview

This implementation plan provides step-by-step instructions for building a **Multi-Source Business Data Integration Workflow** in Microsoft Power Automate. The flow collects employee data from five distinct sources, normalizes the records to a common schema, inserts them into a unified SharePoint master list, logs each source run, and sends a daily summary email.

**Sources and Connectors Used:**

| Source | Connector | Action |
| :--- | :--- | :--- |
| SharePoint Online | SharePoint Online (Premium) | Get rows (V2) |
| Excel (OneDrive) | Excel Online (Business) | List rows present in a table |
| Dataverse | Microsoft Dataverse (Premium) | List rows |
| SharePoint | SharePoint Online | Get items |
| REST API | HTTP (Premium) | HTTP GET + Parse JSON |

---

### 3. Pre-Implementation Setup

#### Step 1: Prepare the SharePoint Online Table
1.  Connect to your Azure SharePoint Online instance using **Power Apps Maker portal** or the **Power Apps Maker portal**.
2.  Create the `Employees` table:
    **List Column Specifications (`Employees`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **EmployeeID** | `EmployeeID` | Number | Target field |
| **FullName** | `FullName` | Single line of text | Target field |
| **Department** | `Department` | Single line of text | Target field |
| **JoiningDate** | `JoiningDate` | Date and Time | Target field |


#### Step 2: Prepare the Excel File
1.  Open **OneDrive for Business** and navigate to `/PowerAutomateWork/DataSources/`. Create the folders if they do not exist.
2.  Create a new Excel file named `employees.xlsx`.
3.  In Sheet1, enter the following data:

    | EmployeeID | Name | Role | Location |
    | :--- | :--- | :--- | :--- |
    | 101 | Diana Evans | Designer | London |
    | 102 | Eric Foster | Developer | New York |
    | 103 | Fiona Grant | Analyst | Sydney |

4.  Select the data range (A1:D4) and click **Insert → Table**. Confirm **My table has headers**. Name the table `EmployeeTable`.
5.  Save and close the file.

#### Step 3: Prepare the Dataverse Table
1.  Open [https://make.powerapps.com](https://make.powerapps.com) and select your developer environment.
2.  Click **Tables → New table**. Name it `Employee Data` (schema name: `pa_EmployeeData`).
3.  Add the following columns:
    *   `pa_EmployeeID` — Autonumber or Text.
    *   `pa_Name` — Text (required).
    *   `pa_Team` — Text.
    *   `pa_StartDate` — Date only.
4.  Add 3 sample rows using the **Edit data** view.

#### Step 4: Prepare the SharePoint List (HRRecords)
1.  Open your developer SharePoint site.
2.  Create a new list named `HRRecords`.
3.  Add columns:
    *   `Title` (default) — rename label to `Employee ID`.
    *   `EmployeeName` — Single line of text.
    *   `Office` — Single line of text.
    *   `HireDate` — Date and Time.
4.  Add 3 sample items manually.

#### Step 5: Create the Target SharePoint Lists
1.  Create list **`UnifiedEmployeeRegistry`** with columns:
    *   `Title` (Unified ID), `FullName` (Text), `Department` (Text), `Source` (Choice: SharePoint / Excel / Dataverse / SharePoint / API), `SyncTime` (Date and Time).
2.  Create list **`IntegrationRunLog`** with columns:
    *   `Title` (Source Name), `RecordCount` (Number), `RunStatus` (Choice: Success / Failed / Partial), `RunTime` (Date and Time), `Notes` (Multiple lines of text).

---

### 4. Build the Flow

#### Step 6: Create the Flow with a Recurrence Trigger
1.  Open Power Automate → **Create → Scheduled cloud flow**.
2.  Configure:
    *   **Flow name**: `Multi-Source Data Integration`
    *   **Starting**: Today's date
    *   **Repeat every**: `1 Day`
    *   **At these hours**: `8` (08:00 UTC)
3.  Click **Create**.

---

### 5. Source Block 1 — SharePoint Online

#### Step 7: Fetch SharePoint Online Records
1.  Click **+ New step** → search for **SharePoint Online** → select **Get rows (V2)**.
2.  Configure:
    *   **Server name**: Your Azure SharePoint Online address.
    *   **Database name**: Your database name.
    *   **Table name**: `[dbo].[Employees]`
3.  Rename to `Fetch SharePoint records`.

#### Step 8: Loop and Insert SharePoint records
1.  Click **+ New step** → **Apply to each**.
2.  In **Select an output from previous steps**, select `value` (from `Fetch SharePoint records`).
3.  Rename to `Loop SharePoint records`.
4.  **Inside the loop**, click **Add an action** → **Condition**.
    *   **Left side**: Expression → `item()?['EmployeeID']`
    *   **Operator**: `is not equal to`
    *   **Right side**: Expression → `null`
    *   Rename to `Validate SharePoint record`.
5.  In the **If Yes** branch, add **SharePoint → Create item**:
    *   **Site Address**: Your SharePoint site.
    *   **List Name**: `UnifiedEmployeeRegistry`
    *   **Title**: Expression → `string(item()?['EmployeeID'])`
    *   **FullName**: Dynamic content → `FullName` (current item).
    *   **Department**: Dynamic content → `Department` (current item).
    *   **Source Value**: `SharePoint`
    *   **SyncTime**: Expression → `utcNow()`
    *   Rename to `Insert SharePoint record`.

#### Step 9: Log SharePoint Source Run
1.  After the `Loop SharePoint records` block, click **+ New step** → **SharePoint → Create item**.
2.  Configure:
    *   **List Name**: `IntegrationRunLog`
    *   **Title**: `SharePoint Online`
    *   **RecordCount**: Expression → `length(body('Fetch_SharePoint_Records')?['value'])`
    *   **RunStatus Value**: `Success`
    *   **RunTime**: Expression → `utcNow()`
    *   **Notes**: `SharePoint Online records processed successfully.`
3.  Rename to `Log SharePoint Run`.

---

### 6. Source Block 2 — Excel

#### Step 10: Fetch Excel Records
1.  Click **+ New step** → search for **Excel Online (Business)** → select **List rows present in a table**.
2.  Configure:
    *   **Location**: OneDrive for Business.
    *   **Document Library**: `OneDrive`.
    *   **File**: `/PowerAutomateWork/DataSources/employees.xlsx`
    *   **Table**: `EmployeeTable`
3.  Rename to `Fetch Excel Records`.

#### Step 11: Loop and Insert Excel Records
1.  Click **+ New step** → **Apply to each**.
2.  Select `value` output from `Fetch Excel Records`. Rename to `Loop Excel Records`.
3.  **Inside the loop**, add a **Condition** → validate `item()?['EmployeeID']` is not null. Rename to `Validate Excel Record`.
4.  In the **If Yes** branch, add **SharePoint → Create item** for `UnifiedEmployeeRegistry`:
    *   **Title**: Expression → `string(item()?['EmployeeID'])`
    *   **FullName**: Dynamic content → `Name`
    *   **Department**: Dynamic content → `Role`
    *   **Source Value**: `Excel`
    *   **SyncTime**: Expression → `utcNow()`
    *   Rename to `Insert Excel Record`.

#### Step 12: Log Excel Source Run
1.  After the loop, add **SharePoint → Create item** for `IntegrationRunLog`:
    *   **Title**: `Excel`
    *   **RecordCount**: Expression → `length(body('Fetch_Excel_Records')?['value'])`
    *   **RunStatus Value**: `Success`
    *   **RunTime**: Expression → `utcNow()`
2.  Rename to `Log Excel Run`.

---

### 7. Source Block 3 — Dataverse

#### Step 13: Fetch Dataverse Records
1.  Click **+ New step** → search for **Microsoft Dataverse** → select **List rows**.
2.  Configure:
    *   **Table name**: `pa_EmployeeData` (or your Dataverse table display name).
3.  Rename to `Fetch Dataverse Records`.

#### Step 14: Loop and Insert Dataverse Records
1.  Add **Apply to each** → select `value` from `Fetch Dataverse Records`. Rename to `Loop Dataverse Records`.
2.  Inside loop, add **Condition**: validate `item()?['pa_employeeid']` is not null. Rename to `Validate Dataverse Record`.
3.  In **If Yes**, add **SharePoint → Create item** for `UnifiedEmployeeRegistry`:
    *   **Title**: Dynamic content → `pa_employeeid`.
    *   **FullName**: Dynamic content → `pa_name`.
    *   **Department**: Dynamic content → `pa_team`.
    *   **Source Value**: `Dataverse`
    *   **SyncTime**: Expression → `utcNow()`
    *   Rename to `Insert Dataverse Record`.

#### Step 15: Log Dataverse Source Run
1.  After loop, add **SharePoint → Create item** for `IntegrationRunLog`:
    *   **Title**: `Dataverse`
    *   **RecordCount**: Expression → `length(body('Fetch_Dataverse_Records')?['value'])`
    *   **RunStatus Value**: `Success`
    *   **RunTime**: Expression → `utcNow()`
2.  Rename to `Log Dataverse Run`.

---

### 8. Source Block 4 — SharePoint HRRecords

#### Step 16: Fetch SharePoint HRRecords
1.  Click **+ New step** → **SharePoint → Get items**.
2.  Configure:
    *   **Site Address**: Your developer SharePoint site.
    *   **List Name**: `HRRecords`
3.  Rename to `Fetch SharePoint HRRecords`.

#### Step 17: Loop and Insert SharePoint Records
1.  Add **Apply to each** → select `value` from `Fetch SharePoint HRRecords`. Rename to `Loop SharePoint Records`.
2.  Inside loop, add **Condition**: validate `item()?['Title']` is not empty. Rename to `Validate SharePoint Record`.
3.  In **If Yes**, add **SharePoint → Create item** for `UnifiedEmployeeRegistry`:
    *   **Title**: Dynamic content → `Title` (Employee ID from HRRecords).
    *   **FullName**: Dynamic content → `EmployeeName`.
    *   **Department**: Dynamic content → `Office`.
    *   **Source Value**: `SharePoint`
    *   **SyncTime**: Expression → `utcNow()`
    *   Rename to `Insert SharePoint Record`.

#### Step 18: Log SharePoint Source Run
1.  After loop, add **SharePoint → Create item** for `IntegrationRunLog`:
    *   **Title**: `SharePoint`
    *   **RecordCount**: Expression → `length(body('Fetch_SharePoint_HRRecords')?['value'])`
    *   **RunStatus Value**: `Success`
    *   **RunTime**: Expression → `utcNow()`
2.  Rename to `Log SharePoint Run`.

---

### 9. Source Block 5 — REST API

#### Step 19: Fetch API Records
1.  Click **+ New step** → **HTTP** (Premium connector).
2.  Configure:
    *   **Method**: `GET`
    *   **URI**: `https://jsonplaceholder.typicode.com/users`
3.  Rename to `Fetch API Users`.

#### Step 20: Parse API Response
1.  Click **+ New step** → **Parse JSON** (Data Operation).
2.  Configure:
    *   **Content**: Dynamic content → `Body` (from `Fetch API Users`).
    *   **Schema**: Click **Generate from sample** and paste:
        ```json
        [{"id":1,"name":"Leanne Graham","email":"Sincere@april.biz","phone":"1-770-736-0988 x56442","company":{"name":"Romaguera-Crona"}}]
        ```
3.  Rename to `Parse API Response`.

#### Step 21: Loop and Insert API Records
1.  Add **Apply to each** → select `Body` from `Parse API Response`. Rename to `Loop API Records`.
2.  Inside loop, add **Condition**: validate `item()?['id']` is not null. Rename to `Validate API Record`.
3.  In **If Yes**, add **SharePoint → Create item** for `UnifiedEmployeeRegistry`:
    *   **Title**: Expression → `string(item()?['id'])`
    *   **FullName**: Dynamic content → `name`.
    *   **Department**: Expression → `item()?['company']?['name']`
    *   **Source Value**: `API`
    *   **SyncTime**: Expression → `utcNow()`
    *   Rename to `Insert API Record`.

#### Step 22: Log API Source Run
1.  After loop, add **SharePoint → Create item** for `IntegrationRunLog`:
    *   **Title**: `REST API`
    *   **RecordCount**: Expression → `length(body('Parse_API_Response'))`
    *   **RunStatus Value**: `Success`
    *   **RunTime**: Expression → `utcNow()`
2.  Rename to `Log API Run`.

---

### 10. Configure Error Continuity

#### Step 23: Apply Run-After for Each Source Block
For the **Fetch** action of each source after Source 1 (i.e., `Fetch Excel Records`, `Fetch Dataverse Records`, `Fetch SharePoint HRRecords`, `Fetch API Users`):
1.  Click the `...` menu on the action.
2.  Select **Configure run-after**.
3.  Check **has failed** and **has timed out** (in addition to **is successful**).
4.  Click **Done**.

This ensures that if SharePoint fetch fails, the Excel fetch still runs — and so on for all subsequent sources.

---

### 11. Add the Summary Email

#### Step 24: Send Summary Email
1.  After all five source blocks, click **+ New step** → **Send an email (V2)** (Office 365 Outlook).
2.  Configure:
    *   **To**: Your M365 email address.
    *   **Subject**: `Daily Integration Report - [utcNow()]` — insert `utcNow()` via Expression.
    *   **Body** (HTML):
        ```
        Daily Multi-Source Integration Summary
        =======================================
        Run Time: [utcNow()]

        SharePoint Online Records:   [length(body('Fetch_SharePoint_Records')?['value'])]
        Excel Records:        [length(body('Fetch_Excel_Records')?['value'])]
        Dataverse Records:    [length(body('Fetch_Dataverse_Records')?['value'])]
        SharePoint Records:   [length(body('Fetch_SharePoint_HRRecords')?['value'])]
        API Records:          [length(body('Parse_API_Response'))]

        Please review IntegrationRunLog for source-level details.
        ```
        Insert each count via **Expression** tab.
3.  Rename to `Send Integration Summary Email`.
4.  Click **Save**.

---

### 12. Test the Flow

#### Step 25: Run and Verify
1.  Click **Test → Manually → Run flow**.
2.  After completion, verify:
    *   All five source fetch actions show **Succeeded** in run history.
    *   `UnifiedEmployeeRegistry` contains records with correct **Source** tags for all five systems.
    *   `IntegrationRunLog` contains five new entries — one per source.
    *   Summary email received with accurate record counts.

---

### 13. Complete Flow Architecture

```
[Recurrence: Daily 08:00 UTC]
  → [Fetch SharePoint records]       → [Loop SharePoint records]       → [Log SharePoint Run]
  → [Fetch Excel Records]     → [Loop Excel Records]     → [Log Excel Run]
  → [Fetch Dataverse Records] → [Loop Dataverse Records] → [Log Dataverse Run]
  → [Fetch SharePoint Records]→ [Loop SharePoint Records]→ [Log SharePoint Run]
  → [Fetch API Users]
  → [Parse API Response]      → [Loop API Records]       → [Log API Run]
  → [Send Integration Summary Email]

All Fetch actions 2–5: Configure run-after = Succeeded + Failed + Timed Out
All Loop blocks: Condition (validate ID) → If Yes: SP Create item (UnifiedEmployeeRegistry)
```

---

### 14. References
*   [SharePoint Online connector – Get rows (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Excel Online (Business) – List rows present in a table](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/#list-rows-present-in-a-table)
*   [Microsoft Dataverse – List rows](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#list-rows)
*   [SharePoint – Get items Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-items)
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Parse JSON Action](https://learn.microsoft.com/en-us/power-automate/data-operations#parse-json)
