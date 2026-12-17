# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 26: Trigger Conditions (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **Trigger Conditions** in Power Automate. You will build a hands-on project to practice:
1. Setting up automated triggers to monitor OneDrive.
2. Formulating pre-filtering WDL expressions.
3. Adding trigger conditions inside settings to intercept runs before they launch.

---

### Step 1: Pre-Create the Directories in OneDrive

Create folders representing your monitored source and output destinations.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `TriggerSandbox`.
4. Open `TriggerSandbox` and create two subfolders:
   * `TriggerIncoming` (monitored incoming folder)
   * `TriggerLogs` (destination log folder)
5. Verify folder structures exist.

---

### Step 2: Initialize the Trigger Sandbox Flow

Create a new automated flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Automated**.
4. Configure parameters:
   * **Flow name:** `Trigger_Conditions_Sandbox`
   * **Trigger:** Search and select **When a file is created - OneDrive for Business**.
   * Click **Create**.
5. **Configure Trigger Path:**
   * **Folder:** Select `/PowerAutomateWork/TriggerSandbox/TriggerIncoming` using the picker.

---

### Step 3: Configure the Trigger Condition

Write the WDL expression to limit triggers to CSV files only.

1. Click the three dots (`...`) in the top-right corner of the trigger card -> select **Settings**.
2. Scroll to the bottom of the Settings panel to locate **Trigger Conditions**.
3. Click **+ Add**.
4. In the text field, copy and paste this expression exactly:
   `@endsWith(triggerOutputs()?['body/Name'], '.csv')`
   *(This tells the gateway engine to evaluate the body Name parameter, allowing the flow to run only if it ends with .csv).*
5. Click **Done**.
6. Save the flow.

---

### Step 4: Add Log Output Action

Configure the flow to write a log file when it triggers.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/TriggerSandbox/TriggerLogs`.
   * **File Name:** Click the field -> select **Expression (fx)** tab -> enter the expression:
     `concat('triggered_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Type: `Trigger Condition Passed. File created: [Select Name token from trigger dynamic content].`
3. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 5: Test and Verify Trigger Pre-filtering

Test the trigger filters by uploading non-CSV and CSV files.

1. **Test Case 1: Bypass Path (Invalid file type - XLSX)**
   * Go to OneDrive folder `/PowerAutomateWork/TriggerSandbox/TriggerIncoming/`.
   * Upload or create a blank spreadsheet file named `report.xlsx`.
   * Wait 2-3 minutes.
   * Return to the Power Automate portal and open the details page of `Trigger_Conditions_Sandbox`.
   * **Verify:** The **Run history** list displays **0 runs**. The flow did not trigger. No files were written to `/TriggerLogs/`.
   * *This confirms the trigger condition interceptor successfully ignored the event at the gateway level.*

2. **Test Case 2: Trigger Path (Valid file type - CSV)**
   * Go to OneDrive folder `/PowerAutomateWork/TriggerSandbox/TriggerIncoming/`.
   * Upload or create a comma-separated text file named `invoices.csv`.
   * Return to the portal details page.
   * **Verify:** Within 30 seconds, a new run appears in the list with a status of **Succeeded**.
   * Go to OneDrive folder `/PowerAutomateWork/TriggerSandbox/TriggerLogs/`. Confirm that a new `triggered_<timestamp>.txt` log file exists.
   * *This confirms the WDL expression triggered execution only when the criteria matched.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Trigger Condition settings fails to save** | Missing leading @ character. | Trigger conditions in Settings must start with @ (e.g. @endsWith(...)). |
