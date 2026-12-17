> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/SaaSUsageMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Real-Time SaaS Subscription & Usage Monitoring Platform

This guide walks you through building an automated SaaS Subscription & Usage Monitoring Platform. You will execute database script installations, configure Dataverse audit tables, create a scheduled cloud flow using Recurrence triggers, apply concurrent loops to request live usage metrics, compare values in-memory, branch billing updates, and log pipeline dropouts.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `SaaS` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/SaaS/SyncLogs`.

---

### Step 2: Provision Dataverse SaaS Subscription Table & Seed Customer Accounts

Create the Dataverse table to maintain active customer subscription tiers, usage quotas, and billing statuses.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the sidebar -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `SaaSSubscription`
    *   **Schema name:** `crd6a_saassubscription`
    *   Click **Save**.
4.  Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **SubscriptionID** | `crd6a_subscriptionid` | Single Line of Text | Unique account subscription ID |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Customer administrator email |
| **PlanType** | `crd6a_plantype` | Choice | `Starter`, `Pro`, `Enterprise` |
| **UsageLimit** | `crd6a_usagelimit` | Whole Number | Quota limit per billing cycle |
| **CurrentUsage** | `crd6a_currentusage` | Whole Number | Aggregated usage units |
| **BillingStatus** | `crd6a_billingstatus` | Choice | `Active`, `OverQuota`, `Suspended` |
| **LastUpdated** | `crd6a_lastupdated` | Date and Time | Last usage sync timestamp |

5.  Click **Save Table**.
6.  **Seed Active Customer Accounts:**
    *   Insert three test customer accounts into `SaaSSubscription`:

| SubscriptionID | CustomerEmail | PlanType | UsageLimit | CurrentUsage | BillingStatus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SUB-001` | dev@startup.io | Starter | 10000 | 8500 | Active |
| `SUB-002` | ops@enterprise.org | Pro | 50000 | 54200 | OverQuota |
| `SUB-003` | admin@fintech.net | Enterprise | 200000 | 112000 | Active |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure parameters:
    *   **Display name:** `UsageOverageAudit`
    *   **Schema name:** `crd6a_usageoverageaudit`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **SubscriptionID Column:** Click **+ New column** -> Name: `SubscriptionID` -> Type: **Single line of text** -> click **Save**.
    *   **OverageAmount Column:** Click **+ New column** -> Name: `OverageAmount` -> Type: **Whole number** -> click **Save**.
    *   **WarningSentDate Column:** Click **+ New column** -> Name: `WarningSentDate` -> Type: **Date and time** -> click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and Recurrence Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Scheduled**.
4.  Configure flow parameters:
    *   **Flow name:** `SaaSUsageMonitoringPipeline`
    *   **Starting:** Select current date, set time to current hour.
    *   **Repeat every:** Select **1 Day**.
5.  Click **Create**.
6.  Rename the trigger card to: `DailyUsageScheduler`.

---

### Step 5: Query Subscriptions and Configure Pagination

1.  Click **+ New step** -> search for and select **List rows - Microsoft Dataverse**. Rename card to: `FetchActiveSubscriptions`.
2.  Select Server, Database, Table `crd6a_saassubscription` (`SaaSSubscription`).
3.  Expand **Advanced options**.
4.  **Filter rows:** Leave blank to retrieve all seeded subscription accounts (or filter using exact column logical name: `crd6a_subscriptionid ne null`).
5.  **Enable Pagination:**
    *   Click the three dots (`...`) on `FetchActiveSubscriptions` -> select **Settings**.
    *   Toggle **Pagination** to **On**.
    *   **Threshold:** Type `5000` -> click **Done**.

---

### Step 6: Configure Concurrent Processing Loop

1.  Click **+ New step** -> search for and select **Apply to each - Control**. Rename card to: `ProcessSubscriptionUsage`.
2.  **Select an output from previous steps:** Click input -> select **value** dynamic content token from `FetchActiveSubscriptions`.
3.  **Configure Loop Concurrency:**
    *   Click the three dots (`...`) on `ProcessSubscriptionUsage` header -> select **Settings**.
    *   Toggle **Concurrency Control** to **On**.
    *   **Degree of Parallelism:** Drag slider to `20` -> click **Done**.

Inside the `ProcessSubscriptionUsage` loop block, configure the processing actions:

4.  Click **Add an action** -> select **HTTP - HTTP**. Rename card to: `QueryUsageMetricsAPI`.
    *   **Method:** Select **GET**.
    *   **URI:** Type the mock API address (fetches mock usage metrics payload):
        ```text
        https://jsonplaceholder.typicode.com/todos/1
        ```
5.  Click **Add an action** -> select **Parse JSON - Data Operations**. Rename card to: `ParseAPIUsageResponse`.
    *   **Content:** Select **Body** dynamic content from `QueryUsageMetricsAPI`.
    *   **Schema:** Click **Use sample payload to generate schema** -> paste the JSON below and click **Done**:
        ```json
        {
            "userId": 1,
            "id": 1,
            "title": "delectus aut autem",
            "completed": false
        }
        ```
6.  Click **Add an action** -> select **Compose - Data Operations**. Rename card to: `ExtractCurrentUsage`.
    *   **Inputs (Expression):** Type the expression below to calculate usage (multiplies parsed metric ID by 12,500 to simulate realistic usage exceeding the 10,000 threshold):
        ```text
        mul(int(body('ParseAPIUsageResponse')?['id']), 12500)
        ```
7.  Click **Add an action** -> select **Condition - Control**. Rename card to: `EvaluateUsageOverage`.
    *   **Left Value:** Select **Outputs** from `ExtractCurrentUsage`.
    *   **Operator:** Select **is greater than**.
    *   **Right Value:** Select **UsageLimit** dynamic token under `ProcessSubscriptionUsage` (or expression: `int(items('ProcessSubscriptionUsage')?['crd6a_usagelimit'])`).

#### Loop Branch: [If Yes (Overage Detected Path)]
Inside **If yes** of overage condition:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `MarkOverageStatus`.
    *   Select server, database, and table `crd6a_saassubscription` (`SaaSSubscription`).
    *   **Row ID:**
        > **Critical Rule:** Row ID must be the record primary GUID:
        Select **SaaSSubscription** unique identifier from `ProcessSubscriptionUsage` dynamic content (or expression: `items('ProcessSubscriptionUsage')?['crd6a_saassubscriptionid']`).
    *   **CurrentUsage:** Map to **Outputs** of `ExtractCurrentUsage` compose card.
    *   **BillingStatus:** Select **OverQuota** from the Choice dropdown.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterOverageAudit`.
    *   Select Table `UsageOverageAudit` (`crd6a_usageoverageaudit`).
    *   **SubscriptionID:** Select **SubscriptionID** dynamic token from `ProcessSubscriptionUsage` loop.
    *   **OverageAmount (Expression):** Subtract limit from current usage:
        ```text
        sub(outputs('ExtractCurrentUsage'), int(items('ProcessSubscriptionUsage')?['crd6a_usagelimit']))
        ```
    *   **WarningSentDate:** Expression: `utcNow()`.
3.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendOverageAlertEmail`.
    *   **To:** Select **CustomerEmail** dynamic token from `ProcessSubscriptionUsage` loop.
    *   **Subject:** `URGENT: SaaS Plan Overage Alert - Subscription @{items('ProcessSubscriptionUsage')?['crd6a_subscriptionid']}` (or select **SubscriptionID** from Dynamic Content).
    *   **Body:** `Your account usage has reached @{outputs('ExtractCurrentUsage')} units, exceeding your plan limit of @{items('ProcessSubscriptionUsage')?['crd6a_usagelimit']}. Overage rates will apply.`

#### Loop Branch: [If No (Normal Operation Path)]
Inside **If no** of overage condition:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `UpdateCurrentUsageNormal`.
    *   Select server, database, table `crd6a_saassubscription` (`SaaSSubscription`).
    *   **Row ID:** Select **SaaSSubscription** unique identifier (or expression: `items('ProcessSubscriptionUsage')?['crd6a_saassubscriptionid']`).
    *   **CurrentUsage:** Map to **Outputs** of `ExtractCurrentUsage`.
    *   **BillingStatus:** Select **Active** from the Choice dropdown.

---

### Step 7: Configure Try-Catch Exception Scope

1.  **Below the outer `ProcessSubscriptionUsage` loop block**, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/SaaS/SyncLogs/usage_check_failures.txt`.
    *   **File Content:** Expression:
        `concat('Usage Check Crash - Date: ', utcNow(), decodeUriComponent('%0A'))`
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
3.  Verify the flow run history:
    *   The loop runs 3 times (since we have 3 seeded accounts).
    *   **Check normal path:** SUB-001 (limit 1000) retrieves API usage value `1` (from json todo ID). 1 <= 1000, so it updates Dataverse status to `Normal`.
    *   **Check overage path:** SUB-002 (limit 1) retrieves API usage value `2`. 2 > 1, so it updates Dataverse status to `Overage`, writes a Dataverse row, and emails an overage notice.
4.  Verify Dataverse state: Run database query: `Verify customer accounts in Power Apps Maker portal.`. Check status and counts.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Apply to each fails: Type mismatch on limit check** | The OData Dataverse row value for `UsageLimit` is processed as a string, causing errors during integer check operations. | Wrap the Dataverse loop variable inside an `int()` expression: `int(items('ProcessSubscriptionUsage')?['UsageLimit'])`. |
| **Flow runs out of memory or times out on loop** | Concurrency parallelism degree is set too high for connection resources. | Open `ProcessSubscriptionUsage` settings, verify **Degree of Parallelism** is set between `10` and `20`. |
| **HTTP Action fails: 429 Too Many Requests** | Target API rates are throttled due to high concurrency. | Reduce loop parallelism to `5` or add a short delay inside the loop block. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 10: Real-Time SaaS Subscription & Usage Monitoring Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **ExtractCurrentUsage (Compose)** | `Inputs` | `mul(int(body('ParseAPIUsageResponse')?['usageUnits']), 1)` | Extracts integer usage units consumed from customer API response. |
| **EvaluateUsageOverage (Condition)** | `Condition Expression` | `greater(outputs('ExtractCurrentUsage'), int(items('ProcessSubscriptionUsage')?['crd6a_usagelimit']))` | Evaluates if metered consumption has exceeded the customer's allocated plan quota. |
| **RegisterOverageAudit (Dataverse)** | `crd6a_overageamount` | `sub(outputs('ExtractCurrentUsage'), int(items('ProcessSubscriptionUsage')?['crd6a_usagelimit']))` | Calculates billable overage units: (CurrentUsage - UsageLimit). |
| **RegisterOverageAudit (Dataverse)** | `crd6a_warningsentdate` | `utcNow()` | Records exact timestamp when quota overage warning was dispatched. |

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
