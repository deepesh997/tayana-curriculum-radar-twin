# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 10: Connectors (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Connectors** in Power Automate. You will build a multi-system pipeline using standard M365 connectors (Forms, Excel Online, OneDrive, Outlook). You will learn how connections are authenticated, how to use **Connection References** inside solutions, and how to verify DLP compliance.

---

### Step 1: Pre-Create the Folder Path and Excel File in OneDrive

Set up the required excel tracker and logging directories.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `ConnectorsLogs`.
4. Open the `PowerAutomateWork` folder. Create a new **Excel Workbook**:
   * Inside the workbook, create a table with columns: `TaskName`, `Owner`, and `Status`.
   * Add one mock row:
     * `TaskName`: `Topic 10 Lab`
     * `Owner`: `Trainee`
     * `Status`: `Active`
   * Select the table range (cells A1 to C2) -> click **Format as Table** in the Excel toolbar. Select any style, and check "My table has headers". Confirm the table name in the Table Design tab is `Table1`.
   * Rename the spreadsheet file to `ConnectorTracker.xlsx`. Close Excel.
5. Verify folder `ConnectorsLogs` and file `ConnectorTracker.xlsx` exist.

---

### Step 2: Create a Mock Form Trigger (Instant Flow with Inputs)

For testing simplicity without creating dynamic forms, we will build an Instant Flow that simulates a form submission by prompting you to enter `TaskName`.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Multi_Connector_Pipeline`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. Click the trigger card **Manually trigger a flow** on the canvas.
6. Click **+ Add an input** -> select **Text**.
   * Label: `TargetTaskName` (e.g. Type `Topic 10 Lab`)

---

### Step 3: Add Excel Connector Action (Get Row)

Add Excel Online connector to query your spreadsheet.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Get a row - Excel Online (Business)** (or **Excel Online (OneDrive)** for free accounts).
   * **Location:** Select `OneDrive for Business` (or `OneDrive`).
   * **Document Library:** Select `OneDrive`.
   * **File:** Select `/PowerAutomateWork/ConnectorTracker.xlsx` using the file picker.
   * **Table:** Select `Table1` from the dropdown.
   * **Key Column:** Select `TaskName`.
   * **Key Value:** Select the **TargetTaskName** token from the trigger dynamic content.
   * *Note:* This action queries the Excel connector API to find the row matching the key value.

---

### Step 4: Add OneDrive Connector Action (Create File)

Write the spreadsheet output data to OneDrive.

1. Click **Add an action** below the Excel card.
2. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/ConnectorsLogs`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the expression:
     `concat('receipt_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Type the text block. Replace brackets with dynamic tokens from the Excel card:
     ```text
     Connector Audit Output:
     Task Name: [Select "TaskName" token from Excel]
     Owner Account: [Select "Owner" token from Excel]
     Status Flag: [Select "Status" token from Excel]
     ```

---

### Step 5: Add Outlook Connector Action (Send Email)

Send a processed receipt email to your inbox.

1. Click **Add an action** below the OneDrive card.
2. Search and select: **Send an email (V2) - Office 365 Outlook** (or **Outlook.com**). Set parameters:
   * **To:** Enter your own email address.
   * **Subject:** `Connector Pipeline Sync Success`
   * **Body:** Type: `Audit processed. File generated in OneDrive. Task Owner: [Select "Owner" token from Excel].`
3. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Verify Connection References & DLP Compliance

Verify that the flow uses Solution Connection References and complies with DLP.

1. Open your `FlowFundamentalsSandbox` solution.
2. Click on **Connection references** in the left sidebar.
3. Verify that the solution has automatically created connection references for:
   * Excel Online
   * OneDrive for Business
   * Office 365 Outlook
4. Open the flow `Multi_Connector_Pipeline`.
5. Click **Run** (or Test -> Manually).
   * Input: `Topic 10 Lab` (matching the row in your spreadsheet exactly).
   * Click **Run flow** -> **Done**.
6. **Verify Run Trace Success:**
   * Review the execution trace. Confirm all steps (Trigger, Excel Get row, OneDrive Create file, Outlook Send email) display a green checkmark.
   * Check OneDrive `/PowerAutomateWork/ConnectorsLogs/` to confirm the receipt text file was written.
   * Check your Outlook inbox to confirm the email was delivered.
   * *This confirms your flow executed successfully across 4 distinct connectors using Connection References and complied with all platform security policies.*

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Excel Get Row fails to locate task** | Table structure missing. | Confirm that your Excel sheet contains formatted headers and is converted into a table named Table1. |
| **Forms trigger credentials prompt** | Account token disconnected. | Re-authenticate connection credentials on the Forms connector card. |
