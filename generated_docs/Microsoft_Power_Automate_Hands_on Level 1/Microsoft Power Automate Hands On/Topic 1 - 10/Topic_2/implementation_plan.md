# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 2: Triggers (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Triggers** in Power Automate. You will build a hands-on project featuring automated file triggers with custom **Trigger Conditions** (filtering rules) and manual flows with structured **Trigger Inputs**.

---

### Step 1: Pre-Create the Directories in OneDrive

Establish the directories required to process file triggers.

1. Open your web browser and navigate to the Microsoft 365 Portal: `https://portal.office.com/` and sign in.
2. Open **OneDrive** from the App Launcher.
3. Navigate to: `My files > PowerAutomateWork`.
4. Inside `PowerAutomateWork`, create two subfolders:
   * `TriggerIncoming` (folder where incoming data files will be loaded)
   * `TriggerAlerts` (folder where confirmation alerts will be logged)
5. Verify the folder structure displays as: `/PowerAutomateWork/TriggerIncoming` and `/PowerAutomateWork/TriggerAlerts`.

---

### Step 2: Create the Automated Flow with Custom Trigger Conditions

Create an automated flow that monitors the directory for uploads, but implement **Trigger Conditions** so that it ONLY fires if the file starts with `data_` AND has the `.csv` extension.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox` (or create it if it does not exist).
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Automated**.
4. Configure the parameters:
5. **Flow name:** `Conditional_Data_Processor`
6. **Choose your flow's trigger:** Search and select **When a file is created (properties only) - OneDrive for Business**.
7. Click **Create**.
8. Configure the trigger parameters on the panel:
   * **Folder:** Select the folder picker and choose `/PowerAutomateWork/TriggerIncoming`.
9. **Configure the Trigger Conditions:**
   * In the top-right corner of the trigger card, click the three dots icon (`...`) -> select **Settings**.
   * Scroll down to the bottom of the settings panel to the **Trigger Conditions** section.
   * Click **+ Add**.
   * In the text box, enter the first condition to check if the file starts with `data_`:
     `@startsWith(triggerOutputs()?['body/Name'], 'data_')`
   * Click **+ Add** to enter a second condition checking if the extension is `.csv`:
     `@endsWith(triggerOutputs()?['body/Name'], '.csv')`
   * *Note:* By entering multiple trigger condition lines, Power Automate evaluates them as a logical **AND**. The flow will only run if both rules are satisfied.
   * Click **Done** at the bottom of the settings panel.
10. **Add Actions to the Flow:**
    * Click the plus icon below the trigger -> select **Add an action**.
    * Search for `Create file` and select: **Create file - OneDrive for Business**.
    * **Folder Path:** Select `/PowerAutomateWork/TriggerAlerts`.
    * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the expression:
      `concat('alert_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
      Click **Add**.
    * **File Content:** Click the field, then select the **File name** token from the trigger dynamic content. Add some text:
      `Audit Alert: A valid data file named "[File name]" was successfully processed by the trigger conditions.`
11. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 3: Create the Manual Flow with Custom Trigger Inputs

Create a manually triggered button flow that prompts the operator to input parameters, then writes a text file to trigger the first flow.

1. In the solution workspace, click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
2. Configure parameters:
   * **Flow name:** `Manual_CSV_Creator`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
3. Click the trigger card **Manually trigger a flow** on the canvas.
4. Click **+ Add an input** -> select **Text**.
   * Label: `DataFileName`
5. Click **+ Add an input** -> select **Text**.
   * Label: `CustomerName`
6. Click **+ Add an input** -> select **Text**.
   * Label: `UrgencyLevel`
7. Click **Add an action** below the trigger.
8. Search for `Create file` and select **Create file - OneDrive for Business**. Set the parameters:
   * **Folder Path:** Select `/PowerAutomateWork/TriggerIncoming`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the formula:
     `concat(triggerBody()?['text'], '.csv')`
     *(This reads the `DataFileName` input and appends the `.csv` extension)*. Click **Add**.
   * **File Content:** Click the field, then enter:
     `Customer,Urgency`
     `[CustomerName],[UrgencyLevel]`
     *(Replace brackets with their respective trigger inputs from the dynamic content helper menu).*
9. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 4: Test and Verify the Trigger Behaviors

Verify that the trigger conditions evaluate file properties correctly and that manual inputs are passed successfully.

1. **Test Case 1: Valid Manual CSV Creation (Triggers the Flow)**
   * Open `Manual_CSV_Creator` -> click **Run** (or Test -> Manually).
   * Fill out the inputs panel:
     * **DataFileName:** `data_sales`
     * **CustomerName:** `Acme Corp`
     * **UrgencyLevel:** `High`
   * Click **Run flow** -> click **Done**.
   * Go to your OneDrive folder `/PowerAutomateWork/TriggerIncoming/`. You will see `data_sales.csv` created.
   * Check the run history of `Conditional_Data_Processor`. Within 60 seconds, you should see a successful run.
   * Go to `/PowerAutomateWork/TriggerAlerts/` and confirm a new alert text file is written.

2. **Test Case 2: Invalid Manual CSV Creation (Does NOT Trigger the Flow)**
   * Run `Manual_CSV_Creator` again.
   * Fill out the inputs panel:
     * **DataFileName:** `monthly_reports` *(Note: this does NOT start with "data_")*
     * **CustomerName:** `Globex Group`
     * **UrgencyLevel:** `Low`
   * Click **Run flow** -> click **Done**.
   * Go to OneDrive folder `/PowerAutomateWork/TriggerIncoming/`. You will see `monthly_reports.csv` created.
   * Open `Conditional_Data_Processor` run history. Confirm that **no execution is registered**. The flow successfully filtered out the run because the filename did not match trigger condition rules. (This confirms you did not consume any run quotas!).

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Expression Syntax Error in Settings** | Missing `@` or syntax typo. | Inside Trigger Condition Settings, the expression must start with a `@` symbol (e.g., `@startsWith(...)`). If you write the expression in the standard logic canvas box, you omit the `@`, but in settings, the `@` is required. |
| **Flow triggers but fails immediately** | Connection permissions. | In Power Automate left menu, go to **Connections**. Verify that the connection status for OneDrive for Business shows `Connected`. Click **Fix connection** if it shows an error. |
| **File uploaded manually is ignored** | Polling latency. | OneDrive trigger is a **polling trigger** which checks for updates periodically (e.g. every 60 seconds). Wait up to 1-2 minutes for the flow to detect your new file. |
| **Trigger outputs show null** | Incorrect token mapping. | In your action cards, check that you mapped tokens from the trigger card and not from an unrelated step. If a token returns blank, inspect the trigger's output JSON in the run history to see if the property name exists. |
