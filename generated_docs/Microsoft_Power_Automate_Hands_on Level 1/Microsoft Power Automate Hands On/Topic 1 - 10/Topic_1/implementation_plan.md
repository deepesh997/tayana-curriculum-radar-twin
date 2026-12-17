# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 1: Flow Fundamentals (Step-by-Step Guide)

This step-by-step guide walks you through building your first **Solution-Aware Document Intake Sandbox** in Power Automate. You will learn the core foundations of cloud workflows by creating a Power Platform **Solution** container and implementing three distinct flow types within it:
1. **Automated Cloud Flow:** Event-driven workflow triggered when a file is uploaded to OneDrive.
2. **Instant Cloud Flow (Button):** Manually triggered workflow that requests user text parameters to create mock test files.
3. **Scheduled Cloud Flow:** Time-driven workflow that runs once a day to scan and count logged records and send a summary email.

---

### Step 1: Pre-Create the Folder Path in OneDrive for Business

Before configuring the workflows, establish your file intake and logging directory structure in OneDrive.

1. Open your browser and navigate to the Microsoft 365 Portal: `https://portal.office.com/` and sign in.
2. Click the **App Launcher** (9-dots waffle icon in the top-left corner) and select **OneDrive**.
3. In the left sidebar, click **My files**.
4. Click **+ Add new** -> **Folder**. Name it exactly `PowerAutomateWork` and click **Create**.
5. Open the `PowerAutomateWork` folder.
6. Inside it, create two subfolders:
   * `Incoming` (directory to monitor for new incoming files)
   * `Logs` (directory to store process audits)
7. Confirm your folders show in your OneDrive path as: `My files > PowerAutomateWork > Incoming` and `My files > PowerAutomateWork > Logs`.

---

### Step 2: Initialize the Sandbox Solution (Solution-Aware Architecture)

To ensure your workflows are **Solution-aware** (standard for enterprise deployment, portability, and lifecycle management), you must build them within a Solution container.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. In the left navigation menu, click **Solutions**.
   * *Note:* If "Solutions" is not visible, click **... More** in the sidebar to locate it.
3. Click the **+ New solution** button in the top toolbar.
4. In the configuration panel that opens on the right side, enter:
   * **Display name:** `FlowFundamentalsSandbox`
   * **Name:** This field auto-populates as `FlowFundamentalsSandbox`.
   * **Publisher:** Select **CDS Default Publisher** (or create a default one).
   * **Version:** Leave as `1.0.0.0`.
5. Click the **Create** button.
6. The screen will refresh. Click on your newly created solution **FlowFundamentalsSandbox** in the list to open its empty workspace.

---

### Step 3: Create the Automated Cloud Flow

This flow triggers automatically whenever a new file is uploaded to the `/Incoming` folder, reads its content, logs a receipt audit file to `/Logs`, and deletes the original file.

1. From inside the `FlowFundamentalsSandbox` solution workspace, click **+ New** -> **Automation** -> **Cloud flow** -> **Automated**.
2. A setup dialog box will appear. Configure the flow details:
   * **Flow name:** `Automated_File_Logger`
   * **Choose your flow's trigger:** Search for `When a file is created` and select: **When a file is created (properties only) - OneDrive for Business** (or **OneDrive** for personal free accounts).
   * Click **Create**.
3. Inside the flow designer, click the trigger card and set the parameters:
   * **Folder:** Select the folder icon -> navigate to `/PowerAutomateWork/Incoming`.
4. Click the **+** (plus icon) under the trigger card -> **Add an action**.
5. Search for `Get file content` and select: **Get file content - OneDrive for Business**.
   * **File Identifier:** Click the parameter box -> select the **Unique Identifier** token from the dynamic content list (retrieved from the trigger step).
6. Click **Add an action** below the *Get file content* card.
7. Search for `Create file` and select: **Create file - OneDrive for Business**. Set the parameters:
   * **Folder Path:** Select the folder picker and choose `/PowerAutomateWork/Logs`.
   * **File Name:** Click the field, then select the **Expression (fx)** tab in the dynamic helper menu. Enter the following expression exactly to generate a unique filename:
     `concat('log_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **OK** / **Add**.
   * **File Content:** Click the field, and paste this text block. Replace brackets with dynamic content tokens:
     ```text
     Logged Item Source Name: [Select "File name" token from trigger properties]
     Ingestion Date: [Select "Last modified" token from trigger properties]
     
     Content Extracted:
     [Select "File content" token from the Get File Content step]
     ```
8. Click **Add an action** below the *Create file* card.
9. Search for `Delete file` and select: **Delete file - OneDrive for Business**.
   * **File:** Select the **Unique Identifier** token from the trigger step. (This cleans up the `/Incoming` folder after processing).
10. Click **Save** in the top-right toolbar. Click the left arrow (`<-`) next to the flow name to return to the solution explorer.

---

### Step 4: Create the Instant Cloud Flow (Manual Button)

This flow is triggered manually. It prompts the user for a filename and custom text, then creates a dummy file in the `/Incoming` folder to test the automated pipeline.

1. In the solution workspace, click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
2. Configure the setup details:
   * **Flow name:** `Manual_Test_Generator`
   * **Choose how to trigger this flow:** Select **Manually trigger a flow** (represented by a finger-click icon).
   * Click **Create**.
3. Click the trigger card **Manually trigger a flow**. Click **+ Add an input**.
   * Select **Text**. Change the input label from `Input` to `MockFileName`.
   * Click **+ Add an input** -> select **Text**. Name this label `MockFileBody`.
4. Click **Add an action** below the trigger.
5. Search for `Create file` and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Incoming`.
   * **File Name:** Click the field, click the **Expression (fx)** tab, and write:
     `concat(triggerBody()?['text'], '.txt')`
     *(This reads the value entered in the `MockFileName` prompt and appends `.txt`)*. Click **Add**.
   * **File Content:** Click the field, and select the **MockFileBody** token from the dynamic content panel.
6. Click **Save** in the top-right toolbar, then click the left arrow (`<-`) to return to the solution explorer.

---

### Step 5: Create the Scheduled Cloud Flow

This flow runs automatically once per day to count the logs generated in the `/Logs` folder and emails a daily volume report to the administrator.

1. In the solution workspace, click **+ New** -> **Automation** -> **Cloud flow** -> **Scheduled**.
2. Configure the recurrence schedule:
   * **Flow name:** `Daily_Volume_Reporter`
   * **Starting:** Choose tomorrow's date at `06:00` AM.
   * **Repeat every:** `1` **Day**.
   * Click **Create**.
3. The Recurrence card will load as the trigger. Click **Add an action** below it.
4. Search for `List files in folder` and select: **List files in folder - OneDrive for Business**.
   * **Folder:** Select `/PowerAutomateWork/Logs`.
5. Click **Add an action** below the *List files* card.
6. Search for `Send an email` and select: **Send an email (V2) - Office 365 Outlook** (or **Outlook.com** for free consumer accounts). Set the parameters:
   * **To:** Enter your own email address.
   * **Subject:** `Daily Audit Volume Report - Logs`
   * **Body:** Click the field. To dynamically calculate the number of files logged in the folder:
     1. Click the **Expression (fx)** tab in the helper menu.
     2. Write the following expression exactly:
        `length(outputs('List_files_in_folder')?['body/value'])`
        *(The `length()` function counts the items returned in the list)*. Click **Add**.
     3. Complete your email body text:
        ```text
        Hello,
        
        This is your daily scheduled automation report.
        
        Total log files processed in the OneDrive logs directory in the last 24 hours: [Your length() expression token]
        
        Thank you,
        Flow Sandbox System
        ```
7. Click **Save** in the top-right toolbar. Click the left arrow (`<-`) to return to the solution explorer.

---

### Step 6: Test and Verify the Integration Pipeline

Verify that the workflows interact together successfully in your sandbox solution.

1. **Verify Solution Awareness:**
   * Look at your `FlowFundamentalsSandbox` solution. Ensure all three flows display in the components list along with their **Connection References** and **Status** set to **On**.
2. **Execute Manual Test Generator:**
   * Open the flow details for `Manual_Test_Generator` and click **Run** (or open the designer and click **Test** -> **Manually** -> **Run flow**).
   * The panel will prompt you for inputs. Enter:
     * **MockFileName:** `testing_fundamentals`
     * **MockFileBody:** `This is a test validation of Topic 1 cloud flow architecture.`
   * Click **Run flow**, then click **Done**.
3. **Verify Automated File Logger Trigger:**
   * Go back to your OneDrive and open folder `/PowerAutomateWork/Incoming/`.
   * You will see `testing_fundamentals.txt` created briefly. 
   * Within 30-60 seconds, refresh the folder. The file will disappear (deleted by the automated flow after processing).
   * Navigate to `/PowerAutomateWork/Logs/`. Confirm a new file is created, e.g., `log_20260821-120000.txt`. Open it and verify the contents map the original text successfully.
4. **Trigger Scheduled Daily Reporter:**
   * To test the Scheduled flow immediately without waiting until 6:00 AM, open `Daily_Volume_Reporter` and click **Run** (or Test -> Manually -> Run flow).
   * Go to your Outlook inbox. Confirm you received the "Daily Audit Volume Report - Logs" showing the count of files in the folder (e.g. `1`).

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Instant Flow fails to write file** | Input spaces or special characters. | OneDrive file naming parameters cannot contain special characters (like `/`, `\`, `:`, or `*`). Ensure the text you input for `MockFileName` is alphanumeric without punctuation. |
| **Automated Flow fails: File Locked** | Delete Action concurrency issue. | If the `Delete file` action runs while OneDrive is still indexing or holding the file, it will throw a `Locked` or `404 Not Found` error. Increase reliability by adding a **Delay** action (set to 5 seconds) inside the flow immediately before the `Delete file` card. |
| **Scheduled Flow emails a count of 0** | Expression reference key error. | If the email body displays `0` despite files existing in OneDrive, check the `length()` expression. Ensure it refers to the correct output name of your list card. The formula must be: `length(outputs('List_files_in_folder')?['body/value'])` (using underscores in place of spaces for the action name). |
| **Flow is not Solution-Aware** | Created outside solution. | If a flow is created from the main "My flows" tab, it will not be in the solution context. You must import it into your solution by clicking **Add existing** -> **Automation** -> **Cloud flow** -> selecting it from the list. |
