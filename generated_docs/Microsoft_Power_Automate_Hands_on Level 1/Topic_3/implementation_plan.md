# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 3: Actions (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Actions** in Power Automate. You will build a hands-on project to practice:
1. Mapping dynamic input/output payloads.
2. Configuring **Static Results** to mock API outputs.
3. Setting up **Configure Run After** for failsafe error handling.
4. Implementing **Secure Inputs/Outputs** to protect logs.

---

### Step 1: Pre-Create the Directories in OneDrive

Establish the directories required to process file triggers and actions.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Inside `PowerAutomateWork`, create three subfolders:
   * `ActionsIncoming`
   * `ActionsProcessed`
   * `ActionsErrors`
4. Verify folder paths exist.

---

### Step 2: Initialize the Action Sandbox Flow

Create a new flow inside your solution sandbox to test the action settings.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Automated**.
4. Configure parameters:
   * **Flow name:** `Action_Configuration_Sandbox`
   * **Trigger:** Select **When a file is created (properties only) - OneDrive for Business**.
   * Click **Create**.
5. Configure the trigger parameters on the panel:
   * **Folder:** Select `/PowerAutomateWork/ActionsIncoming`.

---

### Step 3: Add Get File Content and Configure Static Results (Mocking)

Configure a card to bypass live directory checks and return a mock file payload.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Get file content - OneDrive for Business**.
   * **File Identifier:** Select the **Unique Identifier** token from the trigger properties.
3. **Configure Static Results (Mocking):**
   * In the top-right corner of the *Get file content* card, click the three dots (`...`) -> select **Static Result**.
   * Toggle the switch to **Enable Static Result**.
   * Under the **Status** option, select `Succeeded`.
   * Under **Outputs**, locate the **Body** text box and enter:
     `Mocked Data: This is a static test file payload returned by the Power Automate sandbox engine.`
   * Click **Done** at the bottom of the panel. 
   * *Note:* You will see a small beaker icon on the card, indicating it will execute in mock test mode.

---

### Step 4: Add File Copy Action and Secure Logging

Create a file inside the processed directory and secure the logs.

1. Click **Add an action** below the *Get file content* card.
2. Search and select: **Create file - OneDrive for Business**. Rename this action to: `CopyFileToProcessed`.
   * **Folder Path:** Select `/PowerAutomateWork/ActionsProcessed`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter:
     `concat('copy_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Click the field -> select the **File content** token from the *Get file content* card in the dynamic content menu.
3. Add a **Compose** action below the *CopyFileToProcessed* card. Rename it to `SecureSecretKey`.
   * **Inputs:** Type `AdminPassword123!` (we will protect this string from showing in run histories).
4. **Configure Secure Inputs & Outputs:**
   * Click the three dots (`...`) on `SecureSecretKey` -> select **Settings**.
   * Toggle the **Secure Inputs** switch to **On**.
   * Toggle the **Secure Outputs** switch to **On**.
   * Click **Done**. (You will see a lock icon appear on the card).

---

### Step 5: Add Error Handling Action (Run After)

Configure a card to run only if the copy action fails.

1. Click **Add an action** below the `SecureSecretKey` card.
2. Search and select: **Create file - OneDrive for Business**. Rename this action to: `LogErrorFile`. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/ActionsErrors`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter:
     `concat('error_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Type: `Critical Error: The file copy pipeline failed to execute successfully.`
3. **Configure Run After:**
   * Click the three dots (`...`) on `LogErrorFile` -> select **Configure Run After**.
   * Uncheck **is successful**.
   * Check **has failed**, **is skipped**, and **has timed out**.
   * Click **Done**.
   * *Note:* You will see a red dotted arrow pointing from `SecureSecretKey` to `LogErrorFile`, indicating it only runs on failure.
4. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Action Configurations

Perform runs to check static outputs, run after conditions, and secure logs.

1. **Test Static Mock Result:**
   * Go to OneDrive and upload any text file to `/PowerAutomateWork/ActionsIncoming/` (e.g. `test.txt`).
   * Wait 60 seconds. Open the run history for `Action_Configuration_Sandbox`.
   * Verify the run succeeded.
   * Click on the **Get file content** card in the execution trace.
   * Confirm the Outputs body shows the mock text:
     `Mocked Data: This is a static test file payload returned by the Power Automate sandbox engine.`
     *(This confirms static results successfully bypassed actual file contents).*

2. **Verify Secure Logging:**
   * In the run trace, click on the **SecureSecretKey** card.
   * Check the inputs and outputs blocks.
   * Confirm you see a lock icon and the message: `Content not shown due to security policies`.

3. **Verify Run After Behavior (Mocking Success):**
   * Inspect the execution trace.
   * Since the copy action succeeded, `SecureSecretKey` executed, and the `LogErrorFile` action is grayed out with a status of **Skipped** (signified by a gray arrow). This is the expected successful path.

4. **Verify Run After Behavior (Simulating Failure):**
   * Edit the flow. Click on `CopyFileToProcessed`. Change the folder path to an invalid directory (e.g., type `/InvalidFolder/` manually).
   * Click **Save** and test the flow again.
   * Open the run trace. The `CopyFileToProcessed` action will fail.
   * Check the `LogErrorFile` action. It will display a green checkmark indicating it successfully executed because the prior copy action failed.
   * Verify the file `/PowerAutomateWork/ActionsErrors/` is created containing the error details.
   * *Remember to change the path back to `/PowerAutomateWork/ActionsProcessed` and save.*

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **LogErrorFile action does not execute** | Run After configuration mismatch. | Ensure the LogErrorFile action's **Configure Run After** settings have has failed, is skipped, and has timed out checked, and is successful unchecked. |
| **Static Result returns mock data in production** | Static Result left active. | Toggle **Enable Static Result** to **Off** in the settings of the Get file content card before exporting the solution. |
| **Secret key visible in run history logs** | Secure settings not enabled. | Verify that both **Secure Inputs** and **Secure Outputs** are toggled **On** under the SecureSecretKey settings panel. |
