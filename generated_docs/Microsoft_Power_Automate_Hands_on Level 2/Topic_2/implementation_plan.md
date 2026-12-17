> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/CloudCostMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 2: Real-Time Cloud Cost & Resource Monitoring Platform

This guide walks you through building an automated Cloud Cost & Resource Monitoring Platform. You will execute database script installations, configure Dataverse audit columns, create a scheduled cloud flow using Recurrence triggers, retrieve cloud usage metrics, query Dataverse repository baseline views, execute cost and deviation comparisons in-memory, branch transaction status writes, email alert notifications, post warnings to Teams, and configure Try/Catch pipelines.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `FinOps` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/FinOps/SyncLogs`.

---

### Step 2: Provision Dataverse Daily Cloud Costs Table & Seed Baseline Data

Create the Dataverse table to log daily infrastructure usage costs and seed historical baseline records.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  In the left sidebar, click **Tables** -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `DailyCloudCosts`
    *   **Schema name:** `crd6a_dailycloudcosts`
    *   Click **Save**.
4.  Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **LogDate** | `crd6a_logdate` | Date and Time | Log date timestamp |
| **TotalCostDecimal** | `crd6a_totalcostdecimal` | Currency / Decimal | Daily total spend |
| **VMCount** | `crd6a_vmcount` | Whole Number | Active virtual machines count |
| **StorageBytes** | `crd6a_storagebytes` | Decimal number | Storage consumed (bytes) |
| **NetworkOutGB** | `crd6a_networkoutgb` | Decimal number | Egress network traffic (GB) |
| **AnomalyFlag** | `crd6a_anomalyflag` | Yes/No (Boolean) | Set to Yes if threshold exceeded |

5.  Click **Save Table**.
6.  **Seed Historical Cost Data:**
    *   Insert 5 historical days into `DailyCloudCosts` (via **Edit in Excel** or **+ New row**) to establish the 7-day rolling baseline:

| LogDate | TotalCostDecimal | VMCount | StorageBytes | NetworkOutGB | AnomalyFlag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-08-15` | $450.00 | 12 | 1048576000 | 250 | No |
| `2026-08-16` | $465.50 | 12 | 1073741824 | 260 | No |
| `2026-08-17` | $480.20 | 13 | 1100000000 | 275 | No |
| `2026-08-18` | $455.00 | 12 | 1080000000 | 255 | No |
| `2026-08-19` | $890.00 | 18 | 1500000000 | 580 | Yes |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure parameters:
    *   **Display name:** `FinOpsAlertLog`
    *   **Schema name:** `crd6a_finopsalertlog`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **LogDate Column:** Click **+ New column** -> Name: `LogDate` -> Type: **Date only** -> click **Save**.
    *   **CostAmount Column:** Click **+ New column** -> Name: `CostAmount` -> Type: **Currency** -> click **Save**.
    *   **BaselineAmount Column:** Click **+ New column** -> Name: `BaselineAmount` -> Type: **Currency** -> click **Save**.
    *   **DeviationPercent Column:** Click **+ New column** -> Name: `DeviationPercent` -> Type: **Decimal number** -> click **Save**.
    *   **AlertStatus Column:** Click **+ New column** -> Name: `AlertStatus` -> Type: **Choice**.
        *   Create choices: `Normal`, `ActionRequired`, `Error`.
        *   Default value: `Normal`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and Recurrence Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Scheduled**.
4.  Configure flow parameters:
    *   **Flow name:** `CloudCostMonitoringPipeline`
    *   **Starting:** Select current date, set time to current hour.
    *   **Repeat every:** Select **1 Day**.
5.  Click **Create**.
6.  Rename the trigger card to: `DailyFinOpsScheduler`.

---

### Step 5: Query Mock Cloud API Metrics & Parse JSON

1.  Click **+ New step** -> search for and select **HTTP - HTTP**. Rename card to: `FetchCloudUsageMetrics`.
    *   **Method:** Select **GET**.
    *   **URI:** Type (Mock cloud payload provider):
        ```text
        https://jsonplaceholder.typicode.com/todos/1
        ```
2.  Click **+ New step** -> search for and select **Parse JSON - Data Operations**. Rename card to: `ParseCloudMetrics`.
    *   **Content:** Select **Body** dynamic content from `FetchCloudUsageMetrics`.
    *   **Schema:** Click **Use sample payload to generate schema** -> paste the JSON below and click **Done**:
        ```json
        {
            "userId": 1,
            "id": 1,
            "title": "delectus aut autem",
            "completed": false
        }
        ```

---

### Step 6: Query Dataverse Baseline view and Execute Cost Calculations

1.  Click **+ New step** -> search for and select **List rows - Microsoft Dataverse**. Rename card to: `FetchRollingAverage`.
    *   Select Table `DailyCloudCosts` and sort by LogDate desc.
2.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `GetRollingAverageRow`.
    *   **Inputs (Expression):** Type:
        ```text
        first(outputs('FetchRollingAverage')?['body/value'])
        ```
3.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `CalculateCurrentDayCost`.
    *   **Inputs (Expression):** Type the cost calculation ($50 per VM count + $25.50 flat network charges):
        ```text
        add(mul(float(body('ParseCloudMetrics')?['id']), 50.0), 25.5)
        ```
4.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `CalculateCostDeviation`.
    *   **Inputs (Expression):** Type the deviation percentage calculation:
        ```text
        mul(div(sub(outputs('CalculateCurrentDayCost'), float(outputs('GetRollingAverageRow')?['SevenDayAverageCost'])), float(outputs('GetRollingAverageRow')?['SevenDayAverageCost'])), 100.0)
        ```
5.  Click **+ New step** -> search for and select **Condition - Control**. Rename card to: `EvaluateFinOpsThresholds`.
6.  **Condition:**
    *   **Left Value (Expression):** Type the logical check matching cost > $500 OR deviation > 150%:
        ```text
        or(greater(outputs('CalculateCurrentDayCost'), 500.0), greater(outputs('CalculateCostDeviation'), 150.0))
        ```
    *   **Operator:** Select **is equal to**.
    *   **Right Value (Expression):** Type `true` -> click **OK**.

#### Branch 6.1: [If Yes (Overage / Anomaly Path)]
Inside **If yes**:
1.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `LogDailyCostAnomaly`.
    *   Select Table `DailyCloudCosts` (`crd6a_dailycloudcosts`).
    *   **LogDate:** Expression `utcNow()`.
    *   **TotalCostDecimal:** **Outputs** of `CalculateCurrentDayCost`.
    *   **VMCount:** `id` dynamic token from `ParseCloudMetrics`.
    *   **StorageBytes:** `1000000000`.
    *   **NetworkOutGB:** `250`.
    *   **AnomalyFlag:** Select **Yes** (or type `1`).
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterFinOpsAnomalyAudit`.
    *   Select Table `FinOpsAlertLog` (`crd6a_finopsalertlog`). Map LogDate (`utcNow()`), CostAmount (`CalculateCurrentDayCost`), BaselineAmount (`SevenDayAverageCost` from `GetRollingAverageRow`), DeviationPercent (`CalculateCostDeviation`), and set AlertStatus to **ActionRequired**.
3.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendFinOpsAlertEmail`.
    *   **To:** Type your FinOps team mailbox.
    *   **Subject:** `FINOPS ALERT: Cloud Cost Anomaly Detected - Deviation: @{outputs('CalculateCostDeviation')}%`.
    *   **Body:** `Daily Cloud Cost reached @{outputs('CalculateCurrentDayCost')}, exceeding baseline @{outputs('GetRollingAverageRow')?['SevenDayAverageCost']} (Deviation: @{outputs('CalculateCostDeviation')}%). Anomaly has been flagged.`
4.  Add action: **Post message in a chat or channel - Teams**. Rename to: `PostAnomalyToFinOpsTeams`.
    *   **Post as:** Select **Flow bot**. **Post in:** Select **Channel**. Specify Team and Channel ID.
    *   **Message:** Type: `FINOPS WARNING: Cloud cost spiked to @{outputs('CalculateCurrentDayCost')} (baseline: @{outputs('GetRollingAverageRow')?['SevenDayAverageCost']}). Deviation: @{outputs('CalculateCostDeviation')}%.`

#### Branch 6.2: [If No (Normal Path)]
Inside **If no**:
1.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `LogDailyCostNormal`.
    *   Select Table `DailyCloudCosts` (`crd6a_dailycloudcosts`). Map LogDate, TotalCostDecimal (`CalculateCurrentDayCost`), VMCount (`id`), StorageBytes, NetworkOutGB, set AnomalyFlag to **No** (or `0`).
2.  Add action: **Add a new row - Dataverse**. Rename to: `RegisterFinOpsNormalAudit`.
    *   Select Table `FinOpsAlertLog` (`crd6a_finopsalertlog`). Map LogDate, CostAmount, BaselineAmount, DeviationPercent. Set AlertStatus to **Normal**.

---

### Step 7: Configure Try-Catch Exception Scope

1.  **Below the outer `EvaluateFinOpsThresholds` block**, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/FinOps/SyncLogs/finops_failures.txt`.
    *   **File Content:** Expression:
        `concat('FinOps Pipeline Error - Date: ', utcNow(), decodeUriComponent('%0A'))`
3.  **Configure Run After (Critical Configuration):**
    *   Click the three dots (`...`) on `Catch_Exception_Scope` -> select **Configure run after**.
    *   ❌ **UNCHECK "is successful"** *(Ensures exception logger does not run on normal executions)*.
    *   ✅ **CHECK "has failed"**
    *   ✅ **CHECK "is skipped"**
    *   ✅ **CHECK "has timed out"**
    *   Click **Done**.

---

### Step 8: Test and Verify the Workflow

1.  Click **Save** in the top-right corner.
2.  Click **Test** -> select **Manually** -> click **Test**.
3.  **Test Case 1 (Normal Cost):** Point HTTP card parameters to retrieve todo `1` (id = 1).
    *   *Calculation:* Cost = (1 * 50) + 25.50 = $75.50. Baseline is $152.00 (from views). Deviation is -50%.
    *   Verify: Flow executes `If no` branch, inserts Dataverse row with AnomalyFlag = `0` and logs Dataverse status `Normal`.
4.  **Test Case 2 (Overage / Anomaly):** Temporarily modify the HTTP request URL to fetch todo `12` (id = 12 representing VMCount = 12):
    *   *Calculation:* Cost = (12 * 50) + 25.50 = $625.50. Deviation: (625.50 - 152.00) / 152.00 * 100 = 311.51%.
    *   Verify: Cost exceeds $500 budget and deviation is > 150%. Flow executes `If yes` branch, flags Dataverse table AnomalyFlag = `1`, writes Dataverse status `ActionRequired`, emails warnings, and posts warning cards to Teams.
5.  Verify database state: Run SELECT queries on Dataverse tables to verify inputs.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Logic check fails: String vs float comparison** | The OData Dataverse view value for `SevenDayAverageCost` is processed as a string, causing comparison failures. | Wrap variables inside `float()` or `decimal()` casts: e.g., `float(outputs('GetRollingAverageRow')?['SevenDayAverageCost'])`. |
| **View query fails: Table Tbl_DailyCloudCosts empty** | If the base table is empty, the AVG view function returns NULL, causing division errors. | Ensure your setup script inserts the 5 baseline historical cost values prior to running the flow. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 2: Real-Time Cloud Cost & Resource Monitoring Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **GetRollingAverageRow (Compose)** | `Inputs` | `first(outputs('FetchRollingAverage')?['body/value'])` | Extracts the most recent 7-day baseline spend row from the Dataverse list query. |
| **CalculateCurrentDayCost (Compose)** | `Inputs` | `add(add(mul(float(body('ParseCloudMetrics')?['virtualMachineCount']), 25.5), mul(float(body('ParseCloudMetrics')?['storageGigabytes']), 0.02)), mul(float(body('ParseCloudMetrics')?['networkEgressGB']), 0.08))` | Calculates total daily spend using rate multipliers ($25.50/VM, $0.02/GB storage, $0.08/GB egress). |
| **CalculateCostDeviation (Compose)** | `Inputs` | `sub(outputs('CalculateCurrentDayCost'), float(outputs('GetRollingAverageRow')?['crd6a_totalcostdecimal']))` | Computes absolute dollar variance between current day spend and the historical baseline average. |
| **EvaluateFinOpsThresholds (Condition)** | `Condition Expression` | `or(greater(outputs('CalculateCurrentDayCost'), 500.0), greater(outputs('CalculateCostDeviation'), 150.0))` | Triggers alert condition if current cost exceeds $500 OR deviation exceeds $150 threshold. |
| **RegisterFinOpsAnomalyAudit (Dataverse)** | `crd6a_deviationpercent` | `div(mul(outputs('CalculateCostDeviation'), 100), float(outputs('GetRollingAverageRow')?['crd6a_totalcostdecimal']))` | Calculates percentage cost deviation: ((CostDeviation * 100) / BaselineAmount). |
| **LogDailyCostAnomaly (Dataverse)** | `crd6a_name` | `concat('DailyCost-', utcNow('yyyy-MM-dd'))` | Generates ISO-date formatted ledger title for Dataverse daily spend logging. |

#### 💡 How to Enter Expressions in Power Automate Maker Portal
1. Click on the action input field or parameter where the expression is required.
2. In the dynamic content popup menu that appears on the right side, switch from **Dynamic content** to the **Expression** tab (`fx`).
3. Type or paste the exact formula string shown in the table above **WITHOUT** typing an `@` sign at the beginning (Power Automate automatically handles the `@` prefix).
4. Click **OK** or **Add** to insert the pink expression token into the input parameter.
5. For text fields combining plain text and expressions (e.g. email bodies or subject lines), type your text directly in the box and insert dynamic tokens inline using the syntax `@Ellipsis`.

#### ⚠️ Critical Expression Gotchas & Rules
* **OData Filter String Literals:** In Dataverse `$filter` expressions, string comparisons **must be enclosed in single quotes** (e.g. `crd6a_category eq '@Ellipsis'`). Numeric comparisons (such as status codes or integer counts) must **never** be quoted (e.g. `crd6a_ticketstatus eq 878550000`).
* **Lowercased Schema Names:** Always use the lowercase schema name (e.g. `crd6a_category`), never user-facing display names (`Category`).
* **Safe Navigation Operator (`?`):** Always include `?` before indexing JSON keys (e.g. `body('ParseJSON')?['Field']`) to prevent flow crashes when an optional property is null.
* **Timestamp Comparisons:** For date calculations, convert date strings to integer ticks using `ticks(timestamp_string)`. One tick equals 100 nanoseconds (10,000,000 ticks = 1 second; 36,000,000,000 ticks = 1 hour).
