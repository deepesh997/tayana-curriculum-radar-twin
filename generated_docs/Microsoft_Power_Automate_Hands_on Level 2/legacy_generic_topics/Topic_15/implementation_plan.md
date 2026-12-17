# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 15: Production-Ready Business Automation Capstone

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Implementation Plan: Level 2 - Topic 15 - Production-Ready Business Automation Capstone |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Solution Overview

**Solution Name**: `ExpenseAutomationSolution`
**Flows to Build**: 6 total (3 child flows + 3 parent/orchestrator flows)

| Flow | Type | Role |
| :--- | :--- | :--- |
| `CF_ValidateExpense` | Child Flow | Validates expense total and category |
| `CF_LogAuditEntry` | Child Flow | Writes to SystemAuditLog (centralized logging) |
| `CF_SendExpenseNotification` | Child Flow | Sends contextual emails |
| `CAP_ExpenseOrchestrator` | Automated Cloud Flow | Main pipeline orchestrator |
| `CAP_ErrorRecoveryHandler` | Scheduled Cloud Flow | Hourly retry of failed ErrorQueue items |
| `CAP_DailySummaryReport` | Scheduled Cloud Flow | Daily audit log query and email report |

---

### 3. Phase 1 — Infrastructure Setup

#### Step 1: Create SharePoint Resources
On your developer SharePoint site, create the following in sequence:

**a. Document Library – `ExpenseReceipts`**: New → Document library → Name: `ExpenseReceipts`.

**b. List – `ExpenseRegister`**: New → List → Blank List. Add columns:
- `Title` (default), `MerchantName` (Text), `TransactionDate` (Date), `Total` (Number, 2dp), `Category` (Choice: Travel / Meals / Office / Software / Other), `Status` (Choice: Pending / Approved / Rejected / Error; default: Pending), `SubmittedBy` (Text), `ProcessedTime` (Date & Time).

**c. List – `SystemAuditLog`**: New → Blank List. Add columns:
- `Title` (Stage Name), `FlowRunID` (Text), `Status` (Choice: OK / FAIL / WARN), `Notes` (Multiple lines of text), `Timestamp` (Date & Time).

**d. List – `OperationsDashboard`**: New → Blank List. Add columns:
- `Title` (Report Date — use today's date as default), `TotalRuns` (Number, default: 0), `Successful` (Number, default: 0), `Failed` (Number, default: 0), `Pending` (Number, default: 0), `LastUpdated` (Date & Time).
- Manually create one item with `Title = 2026-07-28` to serve as the dashboard record that Power Automate will update.

**e. List – `ErrorQueue`**: New → Blank List. Add columns:
- `Title` (Receipt File Name), `FailureStage` (Text), `ErrorMessage` (Multiple lines), `RetryCount` (Number, default: 0), `RetryStatus` (Choice: Pending / Retried / Resolved / Abandoned; default: Pending), `QueuedTime` (Date & Time).

#### Step 2: Create SharePoint Online Table
Connect to your Azure SharePoint Online and run:
**List Column Specifications (`Expenses`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ExpenseID** | `ExpenseID` | Number | Target field |
| **ReceiptFileName** | `ReceiptFileName` | Single line of text | Target field |
| **MerchantName** | `MerchantName` | Single line of text | Target field |
| **TransactionDate** | `TransactionDate` | Date and Time | Target field |
| **Total** | `Total` | Currency / Number | Target field |
| **Category** | `Category` | Single line of text | Target field |
| **SubmittedBy** | `SubmittedBy` | Single line of text | Target field |
| **ApprovedBy** | `ApprovedBy` | Single line of text | Target field |
| **ProcessedDate** | `ProcessedDate` | Date and Time | Target field |


#### Step 3: Create Dataverse Table
1.  Open [https://make.powerapps.com](https://make.powerapps.com) → **Tables → New table**.
2.  **Display name**: `Expense Records` (schema name: `pa_ExpenseRecords`).
3.  Add columns: `pa_ReceiptFileName` (Text), `pa_MerchantName` (Text), `pa_Total` (Currency), `pa_Category` (Text), `pa_ApprovedBy` (Text), `pa_ProcessedDate` (Date only).

#### Step 4: Create the Power Platform Solution and Environment Variables
1.  Open Power Automate → **Solutions → New solution**.
2.  **Display Name**: `ExpenseAutomationSolution`. Publisher: Your developer publisher. Click **Create**.
3.  Inside the solution, click **New → More → Environment variable**. Create three:

| Display Name | Schema Name | Type | Default Value |
| :--- | :--- | :--- | :--- |
| `Expense Approval Threshold` | `ExpenseApprovalThreshold` | Decimal number | `500` |
| `Manager Email Address` | `ManagerEmailAddress` | Text | Your M365 email |
| `Budget API Endpoint` | `BudgetAPIEndpoint` | Text | `https://jsonplaceholder.typicode.com/todos/1` |

---

### 4. Phase 2 — Build Child Flows

> **Critical**: All child flows must be created inside `ExpenseAutomationSolution`.

---

#### Step 5: Build CF_ValidateExpense

1.  Inside the solution: **New → Cloud flow → Instant → Manually trigger a flow**. Name: `CF_ValidateExpense`.
2.  Add inputs: `Total` (Number), `Category` (Text).
3.  Add a **Condition** action:
    *   Expression: `and(greater(triggerBody()?['number'], 0), lessOrEquals(triggerBody()?['number'], 2000), or(equals(triggerBody()?['text'], 'Travel'), equals(triggerBody()?['text'], 'Meals'), equals(triggerBody()?['text'], 'Office'), equals(triggerBody()?['text'], 'Software')))`
    *   Operator: `is equal to`, Right side: `true`
4.  **If Yes** branch → **Respond to a Power App or flow**:
    *   Yes/No output: `IsValid` = `true`
    *   Text output: `FailReason` = `Expense is valid.`
5.  **If No** branch → **Respond to a Power App or flow**:
    *   `IsValid` = `false`
    *   `FailReason` = `Expense failed: amount out of range (1–2000) or category not approved.`
6.  Save.

---

#### Step 6: Build CF_LogAuditEntry

1.  Inside the solution: New instant flow, name `CF_LogAuditEntry`.
2.  Add inputs: `StageName` (Text), `Status` (Text), `Notes` (Text), `FlowRunID` (Text).
3.  Add **SharePoint – Create item** → `SystemAuditLog`:
    *   **Title**: Dynamic content → `StageName`.
    *   **FlowRunID**: Dynamic content → `FlowRunID`.
    *   **Status Value**: Dynamic content → `Status`.
    *   **Notes**: Dynamic content → `Notes`.
    *   **Timestamp**: Expression → `utcNow()`.
4.  Add **Respond to a Power App or flow** (no outputs — fire-and-forget pattern).
5.  Save.

---

#### Step 7: Build CF_SendExpenseNotification

1.  Inside the solution: New instant flow, name `CF_SendExpenseNotification`.
2.  Add inputs: `RecipientEmail` (Text), `Subject` (Text), `Body` (Text).
3.  Add **Send an email (V2)**:
    *   **To**: Dynamic content → `RecipientEmail`.
    *   **Subject**: Dynamic content → `Subject`.
    *   **Body**: Dynamic content → `Body`.
4.  Add **Respond to a Power App or flow**:
    *   Text output: `NotificationStatus` = `Sent`.
5.  Save.

---

### 5. Phase 3 — Build CAP_ExpenseOrchestrator

#### Step 8: Create the Main Flow
1.  Inside the solution: **New → Cloud flow → Automated**. Name: `CAP_ExpenseOrchestrator`.
2.  Trigger: **SharePoint – When a file is created (properties only)**.
    *   **Site Address**: Your developer SharePoint site.
    *   **Library Name**: `ExpenseReceipts`.
3.  Rename trigger to `New Expense Receipt Uploaded`.

---

#### Step 9: Get File and Extract with AI Builder
1.  **+ New step** → **SharePoint – Get file content**. Configure with `Identifier` from trigger. Rename: `Get Receipt File`.
2.  **+ New step** → **AI Builder – Extract information from documents**:
    *   **AI model**: `Receipt Processing`
    *   **Form type**: `JPEG` (or `PDF Document` based on file type)
    *   **Form**: Dynamic content → `File Content`.
3.  Rename: `AI Extract Receipt Data`.
4.  **+ New step** → **Run a Child Flow** → `CF_LogAuditEntry`:
    *   `StageName`: `AI Extraction`
    *   `Status`: `OK`
    *   `Notes`: Expression → `concat('Confidence: ', string(outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/confidence']))`
    *   `FlowRunID`: Expression → `workflow()?['run']?['id']`
5.  Rename: `Log: AI Extraction`.

---

#### Step 10: Confidence Gate
1.  **+ New step** → **Condition**:
    *   Left: Expression → `outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/confidence']`
    *   Operator: `is greater than or equal to`
    *   Right: `0.8`
2.  Rename: `Check AI Confidence`.

**If No branch** (low confidence):
1.  Add **Run a Child Flow** → `CF_LogAuditEntry`: `StageName=AI Confidence Gate`, `Status=FAIL`, `Notes=Confidence below threshold`.
2.  Add **SharePoint – Create item** → `ErrorQueue`: `Title = file name`, `FailureStage = AI Extraction`, `ErrorMessage = Low confidence`, `RetryStatus = Pending`, `QueuedTime = utcNow()`.
3.  All subsequent steps go in the **If Yes** branch.

---

#### Step 11: Validate Expense (Child Flow)
Inside the **If Yes** branch of `Check AI Confidence`:

1.  **Add an action** → **Run a Child Flow** → `CF_ValidateExpense`:
    *   `Total`: Expression → `float(outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/fields/Total/value'])`
    *   `Category`: Expression → `outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/fields/Category/valueString']`
2.  Rename: `Validate Expense`.
3.  Add **Run a Child Flow** → `CF_LogAuditEntry`: `StageName=Validation`, `Status=OK`, `Notes=` Dynamic content `IsValid` from `Validate Expense`.
4.  Rename: `Log: Validation`.
5.  Add **Condition**:
    *   Left: Dynamic content → `IsValid` (from `Validate Expense`).
    *   Operator: `is equal to`, Right: `true`.
6.  Rename: `Check Validation Result`.

**If No branch** (validation failed):
1.  Add `CF_LogAuditEntry`: `StageName=Validation Gate`, `Status=FAIL`.
2.  Add `ErrorQueue` item.
3.  Add `CF_SendExpenseNotification` with rejection message.

---

#### Step 12: Budget API Check
Inside **If Yes** of `Check Validation Result`:

1.  Add **HTTP** action:
    *   **Method**: `GET`
    *   **URI**: Expression → `parameters('BudgetAPIEndpoint')`
2.  Rename: `Check Department Budget`.
3.  Add `CF_LogAuditEntry`: `StageName=Budget Check`, `Status=OK`.
4.  Rename: `Log: Budget Check`.

---

#### Step 13: Send Acknowledgement Notification
1.  Add **Run a Child Flow** → `CF_SendExpenseNotification`:
    *   `RecipientEmail`: Expression → `parameters('ManagerEmailAddress')` (simulating submission notification to manager).
    *   `Subject`: Expression → `concat('Expense Receipt Received: ', triggerOutputs()?['body/Name'])`
    *   `Body`: `Your expense receipt has been received and validated. Processing is underway.`
2.  Rename: `Send Acknowledgement`.
3.  Add `CF_LogAuditEntry`: `StageName=Acknowledgement Sent`, `Status=OK`.

---

#### Step 14: Approval Routing
1.  Add **Condition**:
    *   Left: Expression → `float(outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/fields/Total/value'])`
    *   Operator: `is greater than`
    *   Right: Expression → `parameters('ExpenseApprovalThreshold')`
2.  Rename: `Check Approval Required`.

**If Yes** (high-value — manager approval needed):
1.  Add **Approvals – Start and wait for an approval**:
    *   **Title**: Expression → `concat('Expense Approval: ', triggerOutputs()?['body/Name'])`
    *   **Assigned to**: Expression → `parameters('ManagerEmailAddress')`
    *   **Details**: Include merchant name, total, and category from AI output.
2.  Rename: `Manager Expense Approval`.
3.  Add **Condition** on `Outcome` equals `Approve`. Rename: `Check Approval Outcome`.
    *   **If No**: Add rejection log, ErrorQueue item, and rejection notification child flow.

The posting steps (Steps 15–17) run in both the **auto-approve path (If No of `Check Approval Required`)** and the **approved path (If Yes of `Check Approval Outcome`)**.

---

#### Step 15: Post to SharePoint Online
1.  Add **SharePoint Online – Insert row (V2)**:
    *   **Table name**: `[dbo].[Expenses]`
    *   **ReceiptFileName**: Dynamic content → `Name` (trigger).
    *   **MerchantName**: Expression → `outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/fields/MerchantName/valueString']`
    *   **TransactionDate**: Expression → `outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/fields/TransactionDate/valueDate']`
    *   **Total**: Expression → `float(outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/fields/Total/value'])`
    *   **Category**: Expression → `outputs('AI_Extract_Receipt_Data')?['body/responsev2/predictionOutput/receipts/0/fields/Category/valueString']`
    *   **ApprovedBy**: `Power Automate` (or manager email if approval path).
2.  Rename: `Insert to SharePoint Expenses`.
3.  Add `CF_LogAuditEntry`: `StageName=SharePoint Insert`, `Status=OK`.

---

#### Step 16: Post to Dataverse
1.  Add **Microsoft Dataverse – Add a new row**:
    *   **Table name**: `pa_ExpenseRecords`
    *   Map all fields from AI Builder output (same as SharePoint mappings).
2.  Rename: `Sync to Dataverse`.
3.  Add `CF_LogAuditEntry`: `StageName=Dataverse Sync`, `Status=OK`.

---

#### Step 17: Post to ExpenseRegister and Update Dashboard
1.  Add **SharePoint – Create item** → `ExpenseRegister` with all expense fields + `Status = Approved`.
2.  Rename: `Register Expense`.
3.  Add **Run a Child Flow** → `CF_SendExpenseNotification`: Final approval notification to manager.
4.  Rename: `Send Approval Notification`.
5.  Add **SharePoint – Update item** → `OperationsDashboard`:
    *   First: **SharePoint – Get items** → `OperationsDashboard` → Filter: `Title eq '` + today's date + `'`. Rename: `Get Dashboard Record`.
    *   Then: **SharePoint – Update item** with `ID` from `Get Dashboard Record`:
        *   `TotalRuns`: Expression → `add(body('Get_Dashboard_Record')?['value']?[0]?['TotalRuns'], 1)`
        *   `Successful`: Expression → `add(body('Get_Dashboard_Record')?['value']?[0]?['Successful'], 1)`
        *   `LastUpdated`: Expression → `utcNow()`
6.  Rename: `Update Operations Dashboard`.
7.  Add `CF_LogAuditEntry`: `StageName=Pipeline Complete`, `Status=OK`.
8.  Click **Save**.

---

### 6. Phase 4 — Build CAP_ErrorRecoveryHandler

#### Step 18: Create the Recovery Flow
1.  Inside the solution: New scheduled flow. Name: `CAP_ErrorRecoveryHandler`. Repeat: 1 Hour. Click **Create**.
2.  **+ New step** → **SharePoint – Get items** → `ErrorQueue`:
    *   **Filter Query**: `RetryStatus eq 'Pending' and RetryCount lt 3`
3.  Rename: `Get Pending Error Items`.
4.  **Apply to each** → select `value` from `Get Pending Error Items`. Rename: `Retry Each Error`.
5.  Inside loop: Add **Run a Child Flow** → `CF_SendExpenseNotification` (retry the notification with failure message).
6.  Add **SharePoint – Update item** → `ErrorQueue`:
    *   **ID**: Dynamic content → `ID` (current error item).
    *   **RetryCount**: Expression → `add(item()?['RetryCount'], 1)`
    *   **RetryStatus Value**: `Retried`
7.  After the loop, add a **Condition**: Check if any item has `RetryCount ≥ 3` → update `RetryStatus = Abandoned` and send alert email.
8.  Click **Save**.

---

### 7. Phase 5 — Build CAP_DailySummaryReport

#### Step 19: Create the Report Flow
1.  Inside the solution: New scheduled flow. Name: `CAP_DailySummaryReport`. Repeat: 1 Day. At hours: 9. Click **Create**.
2.  **+ New step** → **SharePoint – Get items** → `SystemAuditLog`:
    *   **Filter Query**: Expression → `concat('Timestamp ge ''', addDays(utcNow(), -1), '''')`
3.  Rename: `Get Yesterday Audit Entries`.
4.  Add **Compose**:
    *   Expression → `concat('Expense Processing Daily Report - ', formatDateTime(utcNow(), 'yyyy-MM-dd'), decodeUriComponent('%0A'), 'Total Audit Entries: ', string(length(body('Get_Yesterday_Audit_Entries')?['value'])), decodeUriComponent('%0A'), 'Failures: ', string(length(filter(body('Get_Yesterday_Audit_Entries')?['value'], item => equals(item?['Status']?['Value'], 'FAIL')))))`
5.  Rename: `Compose Daily Report`.
6.  Add **Run a Child Flow** → `CF_SendExpenseNotification`:
    *   `RecipientEmail`: Expression → `parameters('ManagerEmailAddress')`
    *   `Subject`: Expression → `concat('Daily Expense Processing Report - ', formatDateTime(utcNow(), 'yyyy-MM-dd'))`
    *   `Body`: Dynamic content → `Outputs` from `Compose Daily Report`.
7.  Click **Save**.

---

### 8. Phase 6 — Security Review

#### Step 20: Verify Environment Variable Usage
1.  Open `CAP_ExpenseOrchestrator` in the designer.
2.  Inspect every action field referencing configurable values:
    *   HTTP URI field: must show `parameters('BudgetAPIEndpoint')` — NOT a hardcoded URL.
    *   Approval threshold condition: must show `parameters('ExpenseApprovalThreshold')` — NOT `500`.
    *   Notification email: must show `parameters('ManagerEmailAddress')` — NOT a literal email.
3.  If any field contains a hardcoded value, replace it with the corresponding Environment Variable expression.

#### Step 21: Verify Configure Run-After on Integration Points
For each of: `Check Department Budget` (HTTP), `Insert to SharePoint Expenses`, `Sync to Dataverse`, confirm:
1.  Click `...` → **Configure run-after**.
2.  Verify `has failed` and `has timed out` are checked on the **next** action (the error path action).
3.  Each failure path must write to `ErrorQueue` and call `CF_LogAuditEntry` with `Status=FAIL`.

---

### 9. Phase 7 — Solution Export and Deployment

#### Step 22: Export the Managed Solution
1.  Open Power Automate → **Solutions**.
2.  Click on `ExpenseAutomationSolution`.
3.  Click **Export** in the top bar.
4.  Select **As managed**. Set version to `1.0.0.0`.
5.  Click **Export** and download the `.zip` file.

#### Step 23: Import to Production-Simulated Environment
1.  In Power Automate, switch to your second (production-simulated) environment using the environment selector in the top right.
2.  Go to **Solutions → Import**.
3.  Upload the `.zip` file downloaded in Step 22.
4.  During import, when prompted for environment variable values:
    *   Set `ManagerEmailAddress` to the production manager email.
    *   Set `ExpenseApprovalThreshold` to the production threshold value.
    *   Set `BudgetAPIEndpoint` to the production API endpoint.
5.  Configure connections for: SharePoint, SharePoint Online, Dataverse, AI Builder, Approvals, and Outlook — using the service account credentials.
6.  Complete the import. All six flows appear in the solution as **read-only** (managed).

#### Step 24: Production Smoke Test
1.  Upload a sample receipt to `ExpenseReceipts` in the production environment's SharePoint site.
2.  Monitor the run in Power Automate run history.
3.  Verify: `SystemAuditLog` entries present, `OperationsDashboard` updated, `ExpenseRegister` item created.
4.  Confirm no flow edits were needed during deployment — all configuration came from environment variables.

---

### 10. Complete Solution Architecture

```
ExpenseAutomationSolution (Managed Solution — v1.0.0.0)
├── Environment Variables
│   ├── ExpenseApprovalThreshold (Decimal)
│   ├── ManagerEmailAddress (Text)
│   └── BudgetAPIEndpoint (Text)
│
├── CF_ValidateExpense         (Child Flow — Validation)
├── CF_LogAuditEntry           (Child Flow — Centralized Logging)
├── CF_SendExpenseNotification (Child Flow — Notifications)
│
├── CAP_ExpenseOrchestrator    (Main Pipeline — SharePoint Triggered)
│   ├── AI Builder → Confidence Gate → CF_ValidateExpense → Budget API
│   ├── Approval Routing → SharePoint Insert → Dataverse Sync → Registry
│   ├── CF_LogAuditEntry at every stage
│   ├── OperationsDashboard update
│   └── ErrorQueue on all failure paths
│
├── CAP_ErrorRecoveryHandler   (Scheduled — Hourly)
│   └── ErrorQueue retry loop → update RetryCount → alert if abandoned
│
└── CAP_DailySummaryReport     (Scheduled — Daily 09:00 UTC)
    └── SystemAuditLog query → Compose summary → CF_SendExpenseNotification
```

---

### 11. References
*   [AI Builder – Receipt Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-receipt-processing)
*   [Environment Variables in Power Platform](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Power Platform ALM – Managed Solutions](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm)
*   [DLP Policies in Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention)
*   [Run a Child Flow](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [Power Automate Approvals](https://learn.microsoft.com/en-us/power-automate/modern-approvals)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [SharePoint Online – Insert row (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#insert-row-(v2))
