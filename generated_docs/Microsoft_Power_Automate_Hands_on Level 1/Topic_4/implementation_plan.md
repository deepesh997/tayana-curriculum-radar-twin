# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 4: Dynamic Content (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Dynamic Content** in Power Automate. You will build a workflow to extract file properties and practice mapping values using:
1. The **Dynamic Content Panel** (Visual tokens).
2. **Explicit Expressions** to reference nested JSON outputs directly when visual tokens are not available.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Establish the directories required to process file triggers.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `DynamicIncoming`.
4. Verify the folder path is `/PowerAutomateWork/DynamicIncoming`.

---

### Step 2: Initialize the Dynamic Content Sandbox Flow

Create a new automated flow inside your solution.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Automated**.
4. Configure parameters:
   * **Flow name:** `Dynamic_Content_Explorer`
   * **Trigger:** Select **When a file is created (properties only) - OneDrive for Business**.
   * Click **Create**.
5. Configure the trigger parameters:
   * **Folder:** Select `/PowerAutomateWork/DynamicIncoming`.

---

### Step 3: Add Get File Metadata Action

Add an action to fetch deep metadata properties of the file.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Get file metadata - OneDrive for Business** (make sure you pick the properties action, represented by a blue folder icon with a tag).
   * **File:** Select the **Unique Identifier** token from the trigger dynamic content.

---

### Step 4: Map Visual Tokens and Manual Outputs References

We will map file details to a Compose card. We will use the visual panel for the Name, and write an explicit expression for the File Size to learn how to reference properties manually.

1. Click **Add an action** below the *Get file metadata* card.
2. Search and select: **Compose - Data Operations** (built-in action). Rename this card to `CompileMetadata`.
3. Click inside the **Inputs** field.
4. **Map the File Name (Visual Panel):**
   * In the dynamic helper panel, search for `Name` under the **Get file metadata** header.
   * Click **Name** to insert the token.
5. **Map the File Size (Explicit Expression Reference):**
   * Sometimes, the dynamic panel hides properties (like file size in bytes) to keep the list short. We will reference it manually.
   * Type a label in the Compose box: `Size in Bytes: `
   * Click on the **Expression (fx)** tab in the helper menu.
   * Enter the reference to extract the `Size` property directly from the outputs of the Get File Metadata action:
     `outputs('Get_file_metadata')?['body/Size']`
     *Note:* If your action name contains spaces (e.g. `Get file metadata`), the expression engine requires you to replace the spaces with underscores (`Get_file_metadata`).
   * Click **OK** / **Add**.
6. **Map the Path (Visual Panel):**
   * Type in the Compose box: `Path: `
   * In the dynamic helper panel, search and select **Path** from the *Get file metadata* action.
7. Verify your Compose inputs read:
   ```text
   File Name: [Name Token]
   Size in Bytes: [outputs('Get_file_metadata')?['body/Size'] Expression Token]
   Path: [Path Token]
   ```

---

### Step 5: Add Outlook Email Notification

Send a notification containing the compiled metadata details.

1. Click **Add an action** below the `CompileMetadata` card.
2. Search and select: **Send an email (V2) - Office 365 Outlook** (or **Outlook.com**).
   * **To:** Enter your own email address.
   * **Subject:** `New Upload Ingested - Dynamic Content Alert`
   * **Body:** Click inside the editor. In the helper menu, select the **Outputs** token under the **CompileMetadata** header.
3. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Dynamic Content Parsing

Run a manual test to check the dynamic parameter mappings.

1. **Upload Test File:**
   * Go to OneDrive. Navigate to `/PowerAutomateWork/DynamicIncoming/`.
   * Upload any text file (e.g. `sample_report.txt`). Write some text in it (e.g. `Data payload`).
2. **Review Run Trace:**
   * Open the run history for `Dynamic_Content_Explorer`.
   * Wait for it to execute successfully and click on the run.
   * Expand the **Get file metadata** card. Under **Outputs**, click **Show raw outputs**.
   * Locate the JSON properties: `"Name"`, `"Size"`, and `"Path"`. Note the size value in bytes (e.g. `12`).
   * Expand the **CompileMetadata** card.
   * Confirm the inputs and outputs successfully show:
     ```text
     File Name: sample_report.txt
     Size in Bytes: 12
     Path: /PowerAutomateWork/DynamicIncoming/sample_report.txt
     ```
   * *This confirms your explicit expression successfully retrieved the nested size parameter.*
3. **Verify Email Delivery:**
   * Go to your Outlook inbox.
   * Confirm you received the "New Upload Ingested" alert containing the mapped file details.

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Expression Syntax Error on size reference** | Spaces in action name omitted. | Ensure you write underscores in place of spaces inside the formula. The expression must be: outputs('Get_file_metadata')?['body/Size']. |
| **Dynamic token missing from panel** | Property hidden by default. | Use the explicit WDL expression @outputs('Action_Name')?['body/Property'] to reference parameters manually. |
