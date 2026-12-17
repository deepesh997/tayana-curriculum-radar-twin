> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PaymentRecoveryPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 8: Real-Time Payment Failure & Recovery System

This guide walks you through building an enterprise-grade Payment Failure & Recovery System. You will provision Dataverse transaction tables, configure Dataverse audit columns, create an event-driven flow triggered by payment failure webhooks, manage loop variables, construct a Do Until loop block running up to 3 retries, integrate API calls to mock gateways, configure wait delays, post channel alerts to Teams, and capture pipeline exceptions.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `Payments` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/Payments/SyncLogs`.

---

### Step 2: Provision Dataverse Failed Transaction Table

Create the Dataverse table to track failed payments, dunning recovery attempts, and resolution states.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the sidebar -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `FailedTransaction`
    *   **Schema name:** `crd6a_failedtransaction`
    *   Click **Save**.
4.  Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **TransactionID** | `crd6a_transactionid` | Single Line of Text | Transaction identifier |
| **OrderID** | `crd6a_orderid` | Single Line of Text | Order number |
| **Amount** | `crd6a_amount` | Currency / Decimal | Transaction amount due |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Customer email address |
| **TransactionStatus** | `crd6a_transactionstatus` | Choice | `Failed`, `Retrying`, `Recovered`, `Abandoned` |
| **RetryCount** | `crd6a_retrycount` | Whole Number | Cumulative recovery attempts |
| **LastChecked** | `crd6a_lastchecked` | Date and Time | Last gateway check timestamp |

5.  Click **Save Table**.

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse table to store final recovery outcomes.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure parameters:
    *   **Display name:** `PaymentRecoveryAudit`
    *   **Schema name:** `crd6a_paymentrecoveryaudit`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **TransactionID Column:** Click **+ New column** -> Name: `TransactionID` -> Type: **Single line of text** -> click **Save**.
    *   **Attempts Column:** Click **+ New column** -> Name: `Attempts` -> Type: **Whole number** -> click **Save**.
    *   **Outcome Column:** Click **+ New column** -> Name: `Outcome` -> Type: **Choice**.
        *   Create choices: `Recovered`, `Escalated`, `Error`.
        *   Default value: `Recovered`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and HTTP Request Webhook Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your custom developer Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Instant**.
4.  Configure flow parameters:
    *   **Flow name:** `PaymentRecoveryPipeline`
    *   **Trigger:** Search and select **When an HTTP request is received - Request**.
5.  Click **Create**.
6.  Rename the trigger card to: `ReceivePaymentFailureWebhook`.
7.  **Request Body JSON Schema:** Paste the schema below:
    ```json
    {
        "type": "object",
        "properties": {
            "TransactionID": { "type": "string" },
            "OrderID": { "type": "string" },
            "Amount": { "type": "number" },
            "CustomerEmail": { "type": "string" },
            "FailureReason": { "type": "string" }
        },
        "required": ["TransactionID", "OrderID", "Amount", "CustomerEmail", "FailureReason"]
    }
    ```
8.  Click **Save** to generate the unique HTTP POST URL.

---

### Step 5: Configure Variable Initializations & Initial Dataverse Insertion

1.  Click **+ New step** -> search for and select **Parse JSON - Data Operations**. Rename card to: `ParseFailurePayload`.
    *   **Content:** Dynamic Content -> select **Body** from trigger.
    *   **Schema:** Click **Use sample payload to generate schema** -> paste:
        `{"TransactionID":"TXN-101","OrderID":"ORD-400","Amount":150.00,"CustomerEmail":"buyer@example.com","FailureReason":"InsufficientFunds"}` -> Click **Done**.
2.  Click **+ New step** -> search for and select **Add a new row - Microsoft Dataverse**. Rename card to: `LogInitialFailure`.
    *   Select Server, Database, Table `crd6a_failedtransaction`.
    *   **TransactionID:** `TransactionID` dynamic token.
    *   **OrderID:** `OrderID` dynamic token.
    *   **Amount:** `Amount` dynamic token.
    *   **CustomerEmail:** `CustomerEmail` dynamic token.
    *   **TransactionStatus:** Type `PendingRetry`.
    *   **RetryCount:** Type `0`.
3.  Click **+ New step** -> search for and select **Initialize variable - Variables**. Rename card to: `InitializeRetryCounter`.
    *   **Name:** Type `RetryCounter`.
    *   **Type:** Select **Integer**.
    *   **Value:** Type `0`.
4.  Click **+ New step** -> search for and select **Initialize variable - Variables**. Rename card to: `InitializeResolvedFlag`.
    *   **Name:** Type `IsPaymentResolved`.
    *   **Type:** Select **Boolean**.
    *   **Value:** Select **Expression (fx)** -> type `false` -> click **OK**.

---

### Step 6: Construct the Retry Do Until Loop Block

1.  Click **+ New step** -> search for and select **Do until - Control**. Rename block to: `RetryTransactionLoop`.
2.  **Define Loop Condition (OData Expression):**
    *   **Left Value:** Click dynamic content -> select `IsPaymentResolved` variable token.
    *   **Operator:** Select **is equal to**.
    *   **Right Value (Expression):** Type `true` -> click **OK**.
    *   *Note:* In advanced limits settings of `RetryTransactionLoop`, ensure **Count** is set to `3` (default is 60).

Inside the `RetryTransactionLoop` container block, build the transaction logic:

3.  Click **Add an action** -> select **HTTP - HTTP**. Rename to: `RetryPaymentCharge`.
    *   **Method:** Select **POST**.
    *   **URI:** Type: `https://jsonplaceholder.typicode.com/posts`.
    *   **Body:** Type the charge request payload:
        ```json
        {
            "TransactionID": "@{body('ParseFailurePayload')?['TransactionID']}",
            "Amount": @{body('ParseFailurePayload')?['Amount']}
        }
        ```
4.  Click **Add an action** -> select **Condition - Control**. Rename to: `CheckRetryResponse`.
    *   **Left Value:** Click expression box -> type: `outputs('RetryPaymentCharge')?['statusCode']` -> click **OK**.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `201` (simulates successful charge creations).

##### Loop Sub-Branch: [If Yes (Recovered Path)]
Inside **If yes** of payment condition block:
1.  Add action: **Set variable - Variables**. Rename to: `SetResolvedFlagToTrue`.
    *   **Name:** Select `IsPaymentResolved`.
    *   **Value:** Select expression -> type `true`.
2.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `MarkTransactionRecovered`.
    *   Select Server, Database, Table `crd6a_failedtransaction`.
    *   **Row ID:**
        > **Critical Rule:** Row ID must be the record primary GUID:
        `outputs('CreateFailedRecord')?['body/crd6a_failedtransactionid']` (or select FailedTransaction unique identifier from `CreateFailedRecord`).
    *   **TransactionStatus:** Type `Recovered`.
    *   **RetryCount:** Select dynamic content -> `RetryCounter` variable.
3.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterSuccessRecoveryAudit`.
    *   Select Table `PaymentRecoveryAudits`. Map TransactionID, Attempts (`RetryCounter`), and set Outcome to **Recovered**.
4.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendRecoverySuccessEmail`.
    *   **To:** `CustomerEmail`.
    *   **Subject:** `Invoice Payment Successful - Order @{body('ParseFailurePayload')?['OrderID']}`.
    *   **Body:** `Your payment transaction was recovered successfully. No service disruption occurred.`

##### Loop Sub-Branch: [If No (Attempt Failed Path)]
Inside **If no** of payment condition block:
1.  Add action: **Increment variable - Variables**. Rename to: `IncrementRetryCount`.
    *   **Name:** Select `RetryCounter`.
    *   **Value:** Type `1`.
2.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `IncrementRetryLedger`.
    *   Select Server, Database, Table `crd6a_failedtransaction`.
    *   **Row ID:** `outputs('CreateFailedRecord')?['body/crd6a_failedtransactionid']`.
    *   Set `RetryCount` column to `RetryCounter` variable.
3.  Add action: **Delay - Schedule**. Rename to: `WaitBeforeNextRetry`.
    *   **Count:** Type `15`.
    *   **Unit:** Select **Second**.

---

### Step 7: Configure Post-Loop Escalation Rules

1.  **Below the outer `RetryTransactionLoop` block**, click **+ New step** -> select **Condition - Control**. Rename to: `EvaluateFinalLoopStatus`.
2.  **Condition:**
    *   **Left Value:** Select `IsPaymentResolved` variable.
    *   **Operator:** Select **is equal to**.
    *   **Right Value (Expression):** Type `false` -> click **OK**.

#### Branch 7.1: [If Yes (Exhausted / Unresolved Failed Path)]
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `MarkTransactionFailed`.
    *   Select table `crd6a_failedtransaction`.
    *   **Row ID:** `outputs('CreateFailedRecord')?['body/crd6a_failedtransactionid']`.
    *   Set `TransactionStatus` to `Failed`.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterFailedRecoveryAudit`.
    *   Select Table `PaymentRecoveryAudits`. Map TransactionID, Attempts (`RetryCounter`). Set Outcome to **Escalated**.
3.  Add action: **Post message in a chat or channel - Microsoft Teams**. Rename to: `PostEscalationToTeams`.
    *   **Post as:** Select **Flow bot**.
    *   **Post in:** Select **Channel**.
    *   Specify Team and Channel ID.
    *   **Message:** Type: `ALERT: Payment recovery attempts exhausted for Transaction ID: @{body('ParseFailurePayload')?['TransactionID']}. Status: Escalated. Amount: @{body('ParseFailurePayload')?['Amount']}.`
4.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendServiceSuspendedEmail`.
    *   **To:** `CustomerEmail`.
    *   **Subject:** `Action Required: Payment Suspended - @{body('ParseFailurePayload')?['OrderID']}`.
    *   **Body:** `We were unable to process your payment after 3 retry attempts. Your account services are suspended.`

---

### Step 8: Configure Try-Catch Error Log Boundaries

1.  At the very bottom, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/Payments/SyncLogs/recovery_failures.txt`.
    *   **File Content:** Expression:
        `concat('Runtime Crash - TransactionID: ', body('ParseFailurePayload')?['TransactionID'], ' - Timestamp: ', utcNow(), decodeUriComponent('%0A'))`
3.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterSystemErrorAudit`.
    *   Select Table `PaymentRecoveryAudits`. Map TransactionID, Attempts (`RetryCounter`). Set Outcome to **Error**.
4.  **Configure Run After (Critical Configuration):**
    *   Click the three dots (`...`) on `Catch_Exception_Scope` -> select **Configure run after**.
    *   ❌ **UNCHECK "is successful"** *(Ensures exception logger does not run on normal executions)*.
    *   ✅ **CHECK "has failed"**
    *   ✅ **CHECK "is skipped"**
    *   ✅ **CHECK "has timed out"**
    *   Click **Done**.

---

### Step 9: Test and Verify the Workflow

1.  Click **Save** in the top-right corner.
2.  Click **Test** -> select **Manually** -> click **Test**.
3.  Use postman or curl to trigger the webhook URL with a failure event:
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"TransactionID":"TXN-505","OrderID":"ORD-444","Amount":99.50,"CustomerEmail":"buyer@example.com","FailureReason":"ExpiredCard"}' "YOUR_HTTP_POST_URL"
    ```
4.  **Simulate Success on Retry:** Because the mock API endpoint `https://jsonplaceholder.typicode.com/posts` always returns `201 Created` for POST requests, the first loop attempt will succeed. Verify that:
    *   The loop runs exactly once.
    *   `crd6a_failedtransaction` updates status to `Recovered` and `RetryCount` stays at `0`.
    *   Outlook sends recovery success notification.
5.  **Simulate Permanent Failure Escalation:** To test the escalation branch, edit the HTTP payment card `RetryPaymentCharge` inside your designer to query a broken URI (e.g. `https://jsonplaceholder.typicode.com/invalid404`). Trigger the test again.
    *   Verify that the loop executes exactly 3 times.
    *   Verify that `crd6a_failedtransaction` status changes to `Failed`.
    *   Verify that MS Teams channel receives the incident message and the client receives the suspension notice.

---

### Step 10: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Loop runs infinitely / bypasses 3 runs** | Loop advanced limits parameter "Count" is left at default (60). | Expand the **Change limits** section of trigger loop card `RetryTransactionLoop` and manually type `3` in the **Count** field limit. |
| **HTTP Action fails: 400 Bad Request** | Body parameters are not matching expected payment gate schema properties. | Verify that the JSON body payload keys match: `TransactionID`, `Amount`. |
| **Teams action fails: ChannelNotFound** | Connection reference does not have access permissions to post in the specified Teams channel. | Verify that the flow owner has been added as a member to the Target Team and has active posting permissions. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 8: Real-Time Payment Failure & Recovery System** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **InitializeRetryCounter (Initialize variable)** | `Value` | `0` | Initializes integer retry counter variable 'RetryCount' to 0. |
| **InitializeResolvedFlag (Initialize variable)** | `Value` | `false` | Initializes boolean flag 'IsPaymentResolved' to false. |
| **RetryTransactionLoop (Until)** | `Condition Expression` | `or(equals(variables('IsPaymentResolved'), true), greaterOrEquals(variables('RetryCount'), 3))` | Loops Until payment charge succeeds OR retry counter reaches 3 maximum retry attempts. |
| **IncrementRetryCount (Set variable)** | `Value` | `add(variables('RetryCount'), 1)` | Increments the retry attempt variable by 1 on each loop iteration. |
| **EvaluateFinalLoopStatus (Condition)** | `Condition Expression` | `equals(variables('IsPaymentResolved'), false)` | Validates if all retries were exhausted without success, triggering account suspension. |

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
