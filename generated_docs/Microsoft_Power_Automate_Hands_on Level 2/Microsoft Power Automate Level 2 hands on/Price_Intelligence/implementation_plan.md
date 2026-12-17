> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PriceIntelligencePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Real-Time Price & Competitor Intelligence Platform

This guide walks you through building an automated Price & Competitor Intelligence Platform. You will execute database script installations, configure Dataverse audit columns, create a scheduled cloud flow using Recurrence triggers, apply concurrent loops to request competitor pricing web services, calculate pricing differentials and percentage deviations in-memory, write historical ledgers, flag pricing alerts in Dataverse, and email price warnings.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `Pricing` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/Pricing/SyncLogs`.

---

### Step 2: Provision Dataverse Product Catalog & Competitor Price History Tables

Create the Dataverse tables to maintain the internal product catalog and record competitor pricing observations.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the sidebar -> click **+ New table** -> select **New table**.
3.  **Table 1: Product Catalog (`crd6a_productcatalog`):**
    *   **Display name:** `ProductCatalog`
    *   **Schema name:** `crd6a_productcatalog`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ProductSKU** | `crd6a_productsku` | Single Line of Text | Product SKU |
| **ProductName** | `crd6a_productname` | Single Line of Text | Product title |
| **OurPrice** | `crd6a_ourprice` | Currency / Decimal | Internal baseline price |
| **MinMarkupDecimal** | `crd6a_minmarkupdecimal` | Decimal number | Minimum acceptable markup ratio |

    *   Click **Save Table**.

4.  **Table 2: Competitor Price History (`crd6a_competitorpricehistory`):**
    *   Click **+ New table** -> select **New table**.
    *   **Display name:** `CompetitorPriceHistory`
    *   **Schema name:** `crd6a_competitorpricehistory`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **AuditID** | `crd6a_auditid` | Single Line of Text | Audit record ID |
| **ProductSKU** | `crd6a_productsku` | Single Line of Text | Associated SKU |
| **CompetitorName** | `crd6a_competitorname` | Single Line of Text | Competitor merchant name |
| **CompetitorPrice** | `crd6a_competitorprice` | Currency / Decimal | Observed competitor price |
| **PriceDifference** | `crd6a_pricedifference` | Currency / Decimal | Price variance |
| **LastCheckedDate** | `crd6a_lastcheckeddate` | Date and Time | Web scrape timestamp |

    *   Click **Save Table**.

5.  **Seed Product Catalog:**
    *   In the table view for `ProductCatalog`, insert seed catalog products:

| ProductSKU | ProductName | OurPrice | MinMarkupDecimal |
| :--- | :--- | :--- | :--- |
| `SKU-1001` | Wireless Noise-Cancelling Headphones | $149.99 | 0.15 |
| `SKU-1002` | Mechanical Gaming Keyboard | $89.99 | 0.20 |
| `SKU-1003` | 4K Gaming Monitor 32-inch | $399.99 | 0.12 |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `PriceIntelligenceAlert`
    *   **Schema name:** `crd6a_priceintelligencealert`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **ProductSKU Column:** Click **+ New column** -> Name: `ProductSKU` -> Type: **Single line of text** -> click **Save**.
    *   **DeviationPercent Column:** Click **+ New column** -> Name: `DeviationPercent` -> Type: **Decimal number** -> click **Save**.
    *   **AlertStatus Column:** Click **+ New column** -> Name: `AlertStatus` -> Type: **Choice**.
        *   Create choices: `Normal`, `ActionRequired`, `Error`.
        *   Default value: `Normal`.
        *   Click **Save**.
    *   **AlertDate Column:** Click **+ New column** -> Name: `AlertDate` -> Type: **Date and time** -> click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and Recurrence Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Scheduled**.
4.  Configure flow parameters:
    *   **Flow name:** `PriceIntelligencePipeline`
    *   **Starting:** Select current date, set time to current hour.
    *   **Repeat every:** Select **1 Hour**.
5.  Click **Create**.
6.  Rename the trigger card to: `HourlyPricingScheduler`.

---

### Step 5: Query Products and Configure Pagination

1.  Click **+ New step** -> search for and select **List rows - Microsoft Dataverse**. Rename card to: `FetchProductCatalog`.
2.  Select Server, Database, Table `crd6a_productcatalog`.
3.  **Enable Pagination:**
    *   Click the three dots (`...`) on `FetchProductCatalog` -> select **Settings**.
    *   Toggle **Pagination** to **On**.
    *   **Threshold:** Type `5000` -> click **Done**.

---

### Step 6: Configure Concurrent Processing Loop

1.  Click **+ New step** -> search for and select **Apply to each - Control**. Rename card to: `ProcessProducts`.
2.  **Select an output from previous steps:** Click input -> select **value** dynamic content token from `FetchProductCatalog`.
3.  **Configure Loop Concurrency:**
    *   Click the three dots (`...`) on `ProcessProducts` header -> select **Settings**.
    *   Toggle **Concurrency Control** to **On**.
    *   **Degree of Parallelism:** Drag slider to `15` -> click **Done**.

Inside the `ProcessProducts` loop block, configure the processing actions:

4.  Click **Add an action** -> select **HTTP - HTTP**. Rename card to: `QueryCompetitorAPI`.
    *   **Method:** Select **GET**.
    *   **URI:** Type the API address including SKU loop variable ID:
        ```text
        https://jsonplaceholder.typicode.com/posts/@{items('ProcessProducts')?['ProductSKU']}
        ```
5.  Click **Add an action** -> select **Parse JSON - Data Operations**. Rename card to: `ParseCompetitorResponse`.
    *   **Content:** Select **Body** dynamic content from `QueryCompetitorAPI`.
    *   **Schema:** Click **Use sample payload to generate schema** -> paste the JSON below and click **Done**:
        ```json
        {
            "id": 1,
            "title": "CompetitorA",
            "body": "120.00"
        }
        ```
6.  Click **Add an action** -> select **Compose - Data Operations**. Rename card to: `ExtractCompetitorPrice`.
    *   **Inputs (Expression):** Type the cast conversion statement to parse the body string (representing price):
        ```text
        float(body('ParseCompetitorResponse')?['body'])
        ```
7.  Click **Add an action** -> select **Compose - Data Operations**. Rename card to: `CalculatePriceDifference`.
    *   **Inputs (Expression):** Type the subtraction math to check difference:
        ```text
        sub(float(items('ProcessProducts')?['OurPrice']), outputs('ExtractCompetitorPrice'))
        ```
8.  Click **Add an action** -> select **Compose - Data Operations**. Rename card to: `CalculateDeviationPercentage`.
    *   **Inputs (Expression):** Type the division math to calculate deviation percentage:
        ```text
        mul(div(outputs('CalculatePriceDifference'), float(items('ProcessProducts')?['OurPrice'])), 100)
        ```
9.  Click **Add an action** -> select **Condition - Control**. Rename card to: `CheckPriceDeviation`.
    *   **Left Value:** **Outputs** of `CalculatePriceDifference`.
    *   **Operator:** Select **is greater than**.
    *   **Right Value:** Type `0` (meaning competitor is cheaper).

#### Loop Branch: [If Yes (Competitor Under-Cut / Action Required Path)]
Inside **If yes** of deviation check:
1.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `LogCompetitorPriceHistory`.
    *   Select Server, Database, Table `crd6a_competitorpricehistory`.
    *   **AuditID:** Expression: `concat('AUD-', guid())`.
    *   **ProductSKU:** `ProductSKU` dynamic token from Dataverse loop variable.
    *   **CompetitorName:** `title` dynamic token from `ParseCompetitorResponse`.
    *   **CompetitorPrice:** **Outputs** of `ExtractCompetitorPrice`.
    *   **PriceDifference:** **Outputs** of `CalculatePriceDifference`.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterPriceOverageAudit`.
    *   Select Table `PriceIntelligenceAlerts`.
    *   **ProductSKU:** `ProductSKU` dynamic token.
    *   **DeviationPercent:** **Outputs** of `CalculateDeviationPercentage`.
    *   **AlertStatus:** Select **ActionRequired**.
    *   **AlertDate:** Expression: `utcNow()`.
3.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendPriceDeviationEmail`.
    *   **To:** Type your analyst email or billing mailbox.
    *   **Subject:** `PRICING WARN: Competitor Under-cut detected on SKU @{items('ProcessProducts')?['ProductSKU']}`.
    *   **Body:** `Competitor @{body('ParseCompetitorResponse')?['title']} is selling Product @{items('ProcessProducts')?['ProductName']} for @{outputs('ExtractCompetitorPrice')}, which is cheaper than our price of @{items('ProcessProducts')?['OurPrice']} (Deviation: @{outputs('CalculateDeviationPercentage')}%).`

#### Loop Branch: [If No (Normal Pricing Path)]
Inside **If no** of deviation check:
1.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `LogNormalPriceHistory`.
    *   Select Server, Database, Table `crd6a_competitorpricehistory`. Map AuditID, ProductSKU, CompetitorName (`title`), CompetitorPrice (`ExtractCompetitorPrice`). Set `PriceDifference` to `0`.

---

### Step 7: Configure Try-Catch Exception Scope

1.  **Below the outer `ProcessProducts` loop block**, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/Pricing/SyncLogs/pricing_failures.txt`.
    *   **File Content:** Expression:
        `concat('Pricing Pipeline Crash - Date: ', utcNow(), decodeUriComponent('%0A'))`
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
3.  Verify the flow execution checks:
    *   **Verify Normal Path:** SKU 1 (OurPrice = `299.99`) queries API todo 1 (returns mock body text = `120.00`). Because the body is text representing 120.00, our cast converts it to `120.00`. PriceDifference: 299.99 - 120.00 = 179.99. 179.99 > 0, so the under-cut path runs, logging a Dataverse audit check, Dataverse alert, and email.
    *   **Verify Equal Path:** Adjust Dataverse pricing tables manually or point SKU to mock entries that return a price higher than our price to confirm no warnings are triggered.
4.  Verify database state: Run SELECT queries on both Dataverse tables to verify inputs.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Logic check fails: String vs float comparison** | The OData Dataverse row value for `OurPrice` is processed as a string, causing comparison failures. | Wrap variables inside `float()` casts: e.g., `float(items('ProcessProducts')?['OurPrice'])`. |
| **HTTP Action fails: 404 Not Found** | The mock API target SKU ID parameter is invalid or missing in the target database. | Verify that ProductSKUs in the Dataverse table correspond to valid integer IDs (1, 2, 3) matching the mock API endpoints. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 9: Real-Time Price & Competitor Intelligence Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **ExtractCompetitorPrice (Compose)** | `Inputs` | `float(first(body('ParseCompetitorResponse'))?['price'])` | Converts competitor price from API response payload string/number to a floating point number. |
| **CalculatePriceDifference (Compose)** | `Inputs` | `sub(float(items('ProcessProducts')?['crd6a_ourprice']), outputs('ExtractCompetitorPrice'))` | Calculates price variance: (OurPrice - CompetitorPrice). Positive values indicate competitor is cheaper. |
| **CalculateDeviationPercentage (Compose)** | `Inputs` | `mul(div(outputs('CalculatePriceDifference'), float(items('ProcessProducts')?['crd6a_ourprice'])), 100)` | Calculates variance percentage: ((PriceDifference / OurPrice) * 100). |
| **CheckPriceDeviation (Condition)** | `Condition Expression` | `greater(outputs('CalculateDeviationPercentage'), 10.0)` | Triggers alert condition if competitor undercuts company price by more than 10.0%. |
| **LogCompetitorPriceHistory (Dataverse)** | `crd6a_auditid` | `concat('AUD-', guid())` | Generates unique audit identifier for historical price tracking in Dataverse. |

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
