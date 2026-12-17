> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/FraudMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 4: Real-Time Fraud & Transaction Monitoring Platform

This guide walks you through building an automated Fraud & Transaction Monitoring Platform. You will execute database script installations, configure Dataverse audit columns, create an event-driven flow triggered by transaction webhooks, query Dataverse risk profiles, execute multiple logic comparison rules in-memory, branch transaction status approvals, send customer emails, post channel alerts to Teams, and catch exceptions.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `Fraud` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/Fraud/SyncLogs`.

---

### Step 2: Provision Dataverse Risk Profile & Transaction Ledger Tables

Create the Dataverse tables to represent customer fraud risk profiles and the transaction audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  **Table 1: Fraud Risk Profile (`crd6a_fraudriskprofile`):**
    *   **Display name:** `FraudRiskProfile`
    *   **Schema name:** `crd6a_fraudriskprofile`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **CardNumber** | `crd6a_cardnumber` | Single Line of Text | Card token / number |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Associated user email |
| **RiskScore** | `crd6a_riskscore` | Whole Number | Risk score (0 - 100) |
| **CountryCode** | `crd6a_countrycode` | Single Line of Text | Origin country (e.g. US, CA, GB) |
| **DailyAmountLimit** | `crd6a_dailyamountlimit` | Currency / Decimal | Maximum daily allowed amount |

    *   Click **Save Table**.

4.  **Table 2: Transaction Ledger (`crd6a_transactionledger`):**
    *   Click **+ New table** -> select **New table**.
    *   **Display name:** `TransactionLedger`
    *   **Schema name:** `crd6a_transactionledger`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **TransactionID** | `crd6a_transactionid` | Single Line of Text | Inbound transaction ID |
| **CardNumber** | `crd6a_cardnumber` | Single Line of Text | Card identifier |
| **Amount** | `crd6a_amount` | Currency / Decimal | Charged transaction amount |
| **CountryCode** | `crd6a_countrycode` | Single Line of Text | Transaction location |
| **TransactionStatus** | `crd6a_transactionstatus` | Choice | `Approved`, `Flagged`, `Blocked` |
| **FlaggedReason** | `crd6a_flaggedreason` | Single Line of Text | Reason for flagging |
| **Timestamp** | `crd6a_timestamp` | Date and Time | Processing timestamp |

    *   Click **Save Table**.

5.  **Seed Customer Risk Profiles:**
    *   In the table view for `FraudRiskProfile`, add seed profile records:

| CardNumber | CustomerEmail | RiskScore | CountryCode | DailyAmountLimit |
| :--- | :--- | :--- | :--- | :--- |
| `CARD-1111-2222` | alex@company.com | 15 | US | $5,000.00 |
| `CARD-3333-4444` | sam@global.org | 85 | CA | $1,000.00 |
| `CARD-5555-6666` | jordan@fintech.io | 40 | GB | $3,000.00 |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure parameters:
    *   **Display name:** `FraudAlertLog`
    *   **Schema name:** `crd6a_fraudalertlog`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **TransactionID Column:** Click **+ New column** -> Name: `TransactionID` -> Type: **Single line of text** -> click **Save**.
    *   **RiskFactorScore Column:** Click **+ New column** -> Name: `RiskFactorScore` -> Type: **Whole number** -> click **Save**.
    *   **TriggeredRules Column:** Click **+ New column** -> Name: `TriggeredRules` -> Type: **Single line of text** -> click **Save**.
    *   **AuditStatus Column:** Click **+ New column** -> Name: `AuditStatus` -> Type: **Choice**.
        *   Create choices: `Approved`, `Declined`, `Error`.
        *   Default value: `Approved`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and HTTP Request Webhook Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Instant**.
4.  Configure flow parameters:
    *   **Flow name:** `FraudMonitoringPipeline`
    *   **Trigger:** Search and select **When an HTTP request is received - Request**.
5.  Click **Create**.
6.  Rename the trigger card to: `ReceiveTransactionWebhook`.
7.  **Request Body JSON Schema:** Paste the schema below:
    ```json
    {
        "type": "object",
        "properties": {
            "TransactionID": { "type": "string" },
            "CardNumber": { "type": "string" },
            "Amount": { "type": "number" },
            "CountryCode": { "type": "string" }
        },
        "required": ["TransactionID", "CardNumber", "Amount", "CountryCode"]
    }
    ```
8.  Click **Save** to generate the unique HTTP POST URL.

---

### Step 5: Configure JSON Parsing & Dataverse Profile Lookup

1.  Click **+ New step** -> search for and select **Parse JSON - Data Operations**. Rename card to: `ParseTransactionJSON`.
    *   **Content:** Select **Body** dynamic content from `ReceiveTransactionWebhook`.
    *   **Schema:** Click **Use sample payload to generate schema** -> paste the JSON below and click **Done**:
        ```json
        {
            "TransactionID": "TXN-801",
            "CardNumber": "CARD-1111-2222",
            "Amount": 150.00,
            "CountryCode": "US"
        }
        ```
2.  Click **+ New step** -> search for and select **List rows - Microsoft Dataverse**. Rename card to: `QueryRiskProfile`.
    *   Select Server, Database, Table `crd6a_fraudriskprofile`.
    *   Expand **Advanced options**.
    *   **Filter Query:** Type: `CardNumber eq '@{body('ParseTransactionJSON')?['CardNumber']}'`.
3.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `GetProfileRow`.
    *   **Inputs:** Expression: `first(outputs('QueryRiskProfile')?['body/value'])`.

---

### Step 6: Configure In-Memory Rule Verification Calculations

To evaluate fraud indicators, execute three comparative checks inside Compose actions: Location Mismatch, Limit Breach, and Profile Risk Score.

1.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `EvaluateLocationMismatch`.
    *   **Inputs (Expression):** Type the comparison formula (returns true if countries mismatch):
        ```text
        not(equals(body('ParseTransactionJSON')?['CountryCode'], outputs('GetProfileRow')?['CountryCode']))
        ```
2.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `EvaluateLimitBreach`.
    *   **Inputs (Expression):** Type the limit comparison formula (returns true if amount exceeds card threshold):
        ```text
        greater(body('ParseTransactionJSON')?['Amount'], outputs('GetProfileRow')?['DailyAmountLimit'])
        ```
3.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `EvaluateRiskScore`.
    *   **Inputs (Expression):** Type the profile check (returns true if risk score > 80):
        ```text
        greater(int(outputs('GetProfileRow')?['RiskScore']), 80)
        ```
4.  Click **+ New step** -> search for and select **Condition - Control**. Rename card to: `CheckFraudRiskRules`.
5.  **Condition:**
    *   **Left Value (Expression):** Type the nested logical OR check to consolidate all rules:
        ```text
        or(or(outputs('EvaluateLocationMismatch'), outputs('EvaluateLimitBreach')), outputs('EvaluateRiskScore'))
        ```
    *   **Operator:** Select **is equal to**.
    *   **Right Value (Expression):** Type `true` -> click **OK**.

#### Branch 6.1: [If Yes (Declined Path)]
Inside the **If yes** container:
1.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `LogDeclinedTransaction`.
    *   Select table `crd6a_transactionledger`. Map fields. Set TransactionStatus to `Declined`.
    *   **FlaggedReason (Expression):** Type the conditional script to log the triggered rules:
        ```text
        if(outputs('EvaluateLocationMismatch'), 'Location Mismatch', if(outputs('EvaluateLimitBreach'), 'Limit Breach', 'High Profile Risk'))
        ```
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterFraudAudit`.
    *   Select Table `FraudAlertLogs`. Map TransactionID, RiskFactorScore (`RiskScore` from profile), TriggeredRules (`FlaggedReason` calculation), and set AuditStatus to **Declined**.
3.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendCardBlockedEmail`.
    *   **To:** `CustomerEmail` dynamic token from `GetProfileRow`.
    *   **Subject:** `URGENT: Transaction Declined & Card Blocked - ID @{body('ParseTransactionJSON')?['TransactionID']}`.
    *   **Body:** `We detected suspicious activity on your card. Transaction for @{body('ParseTransactionJSON')?['Amount']} in @{body('ParseTransactionJSON')?['CountryCode']} was declined. We have blocked your card.`
4.  Add action: **Post message in a chat or channel - Microsoft Teams**. Rename to: `PostFraudAlertToOpsTeams`.
    *   **Post as:** Select **Flow bot**. **Post in:** Select **Channel**. Specify Team and Channel ID.
    *   **Message:** Type: `FRAUD ALERT: Card @{body('ParseTransactionJSON')?['CardNumber']} declined. Reason: @{if(outputs('EvaluateLocationMismatch'), 'Location Mismatch', if(outputs('EvaluateLimitBreach'), 'Limit Breach', 'High Profile Risk'))}. Amount: @{body('ParseTransactionJSON')?['Amount']}.`

#### Branch 6.2: [If No (Approved Path)]
Inside the **If no** container:
1.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `LogApprovedTransaction`.
    *   Select table `crd6a_transactionledger`. Map fields. Set TransactionStatus to `Approved` and FlaggedReason to `None`.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterApprovedAudit`.
    *   Select Table `FraudAlertLogs`. Map TransactionID, RiskFactorScore, TriggeredRules (`None`), and set AuditStatus to **Approved**.

---

### Step 7: Configure Try-Catch Exception Scope

1.  **Below the outer `CheckFraudRiskRules` block**, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/Fraud/SyncLogs/fraud_failures.txt`.
    *   **File Content:** Expression:
        `concat('Fraud Check Error - Transaction: ', body('ParseTransactionJSON')?['TransactionID'], ' - Timestamp: ', utcNow(), decodeUriComponent('%0A'))`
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
3.  **Test Case 1 (Approved):** Post a valid payload matching CARD-1111-2222 (limit 2000, US, risk 15):
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"TransactionID":"TXN-101","CardNumber":"CARD-1111-2222","Amount":150.00,"CountryCode":"US"}' "YOUR_HTTP_POST_URL"
    ```
    *   Verify: Loop runs. Updates Dataverse to `Approved`. Logs success to Dataverse.
4.  **Test Case 2 (Location Mismatch Block):** Post a payload matching CARD-1111-2222 with CountryCode = UK:
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"TransactionID":"TXN-102","CardNumber":"CARD-1111-2222","Amount":150.00,"CountryCode":"UK"}' "YOUR_HTTP_POST_URL"
    ```
    *   Verify: Updates Dataverse to `Declined`. Reason: `Location Mismatch`. Posts Teams card. Emails warning. Logs to Dataverse.
5.  **Test Case 3 (Amount Breach Block):** Post a payload matching CARD-5555-6666 (limit 500) with amount = 600:
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"TransactionID":"TXN-103","CardNumber":"CARD-5555-6666","Amount":600.00,"CountryCode":"FR"}' "YOUR_HTTP_POST_URL"
    ```
    *   Verify: Updates Dataverse to `Declined`. Reason: `Limit Breach`.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Logic check fails: String vs Int comparison** | OData Dataverse row value for `RiskScore` is processed as string, causing errors during numerical evaluations. | Wrap the Dataverse loop variable inside an `int()` expression: `int(outputs('GetProfileRow')?['RiskScore'])`. |
| **HTTP Action fails: 400 Bad Request** | The payload sent to the webhook is missing quotes around CardNumber or contains invalid formatting. | Verify the JSON payload structure and keys matches the Parse JSON schema parameters. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 4: Real-Time Fraud & Transaction Monitoring Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **GetProfileRow (Compose)** | `Inputs` | `first(outputs('QueryRiskProfile')?['body/value'])` | Extracts customer fraud risk profile record from Dataverse list rows query. |
| **EvaluateLocationMismatch (Compose)** | `Inputs` | `not(equals(outputs('GetProfileRow')?['crd6a_countrycode'], body('ParseTransactionJSON')?['CountryCode']))` | Returns true if transaction origin country does not match cardholder registered country. |
| **EvaluateLimitBreach (Compose)** | `Inputs` | `greater(float(body('ParseTransactionJSON')?['Amount']), float(outputs('GetProfileRow')?['crd6a_dailyamountlimit']))` | Returns true if charge amount exceeds the cardholder's daily allowable spend limit. |
| **EvaluateRiskScore (Compose)** | `Inputs` | `greater(int(outputs('GetProfileRow')?['crd6a_riskscore']), 75)` | Returns true if customer baseline risk profile score exceeds high-risk threshold (75/100). |
| **CheckFraudRiskRules (Condition)** | `Condition Expression` | `or(or(outputs('EvaluateLocationMismatch'), outputs('EvaluateLimitBreach')), outputs('EvaluateRiskScore'))` | Composite boolean expression triggering transaction decline if ANY risk criteria is met. |
| **LogDeclinedTransaction (Dataverse)** | `crd6a_flaggedreason` | `concat('Fraud Rule Triggered. GeoMismatch: ', outputs('EvaluateLocationMismatch'), ', LimitBreach: ', outputs('EvaluateLimitBreach'), ', HighRiskScore: ', outputs('EvaluateRiskScore'))` | Assembles audit trail explanation string detailing which exact risk rules failed. |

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
