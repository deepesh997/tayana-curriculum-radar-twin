# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 24: Security (Step-by-Step Guide)

This step-by-step guide walks you through securing transaction data using the **Secure Inputs** and **Secure Outputs** settings in Power Automate. You will build a hands-on project to practice:
1. Triggering a flow with a mock password parameter.
2. Toggling input/output security switches on action cards.
3. Auditing the run logs to verify data redaction.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `SecurityLogs`.
4. Verify folder path exists.

---

### Step 2: Initialize the Security Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `EnterpriseInvoiceSolution`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Data_Security_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. **Configure Trigger Inputs:**
   * Click the trigger card **Manually trigger a flow**.
   * Click **+ Add an input** -> select **Text**. Label: `Username`
   * Click **+ Add an input** -> select **Text**. Label: `PasswordSecret`
6. Save the flow.

---

### Step 3: Implement Compose Card and Enable Secure Inputs/Outputs

Add a Compose card to process the secret password and toggle security settings.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Compose - Data Operations**. Rename this card to `ProcessSecret`.
   * **Inputs:** Select the **PasswordSecret** token from the trigger dynamic content.
3. **Toggle Secure Inputs & Secure Outputs:**
   1. Click the three dots (`...`) in the top-right corner of the `ProcessSecret` card -> select **Settings**.
   2. Locate the **Secure Inputs** option. Toggle the switch to **On**.
   3. Locate the **Secure Outputs** option. Toggle the switch to **On**.
   4. Click **Done**.
   * *Note: A lock icon will appear on the card header, indicating the security settings are active.*

---

### Step 4: Add OneDrive Action with Secure Settings

Create the file in OneDrive while maintaining secure inputs to mask data transfers.

1. Click **Add an action** below the `ProcessSecret` card.
2. Search and select: **Create file - OneDrive for Business**. Rename this card to `WriteSecureFile`. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/SecurityLogs`.
   * **File Name:** `secret_receipt.txt` (overwrite is enabled).
   * **File Content:** Type: `Secure transaction logged for User: [Select Username trigger token]. Encrypted content processed.`
3. **Toggle Secure Inputs for the File Card:**
   1. Click the three dots (`...`) on `WriteSecureFile` -> select **Settings**.
   2. Toggle **Secure Inputs** to **On**.
   3. Click **Done**.
   * *Note: A lock icon will appear on the file creation card.*
4. Click **Save** in the top-right toolbar. Return to the solution page.

---

### Step 5: Test and Verify Data Redaction in Run Logs

Perform a run to check the security configuration.

1. **Trigger the Run:**
   * Open `Data_Security_Sandbox` details page -> click **Run** (or Test -> Manually).
   * The inputs panel will prompt you. Enter:
     * **Username:** `Trainee_User`
     * **PasswordSecret:** `SuperSecretPIN99`
   * Click **Run flow** -> **Done**.
2. **Audit Execution Trace & Redacted Logs:**
   * Open the successful run trace.
   * Expand the trigger card. Confirm you can see `Username` (`Trainee_User`) and `PasswordSecret` (`SuperSecretPIN99`) in plaintext. *(Note: Triggers do not support Secure Inputs; secrets must be secured at the action level).*
   * Expand the **ProcessSecret** card.
   * **Verify Redaction:**
     * Look at the Inputs and Outputs sections.
     * The plaintext value `SuperSecretPIN99` is hidden.
     * Instead, both sections display the security warning block:
       `Content not shown due to security configuration.`
   * Expand the **WriteSecureFile** card. Verify that the Inputs section is redacted, displaying the security warning.
3. **Verify File on Disk:**
   * Go to OneDrive `/PowerAutomateWork/SecurityLogs/` and open `secret_receipt.txt`.
   * Confirm the file contains: `Secure transaction logged for User: Trainee_User. Encrypted content processed.`
   * *This confirms that the workflow calculated and wrote the parameters successfully behind the scenes, but completely redacted them from the visual run logs.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Masked content not showing in test logs** | Expected behavior of secure inputs. | Secure inputs/outputs redact data in run logs. Check the destination OneDrive file to confirm value calculations are correct. |
