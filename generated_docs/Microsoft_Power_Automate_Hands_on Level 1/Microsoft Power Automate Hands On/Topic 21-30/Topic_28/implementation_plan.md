# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 28: Co-authoring & Sharing (Step-by-Step Guide)

This step-by-step guide walks you through configuring **Co-authoring & Sharing** settings. You will build a hands-on project to practice:
1. Converting a personal flow into a shared Team flow by adding co-owners.
2. Managing connection risks and credential sharing parameters.
3. Configuring **Run-only users** permissions for button-triggered flows.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `SharingLogs`.
4. Verify the folder exists.

---

### Step 2: Initialize the Shared Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Shared_Ownership_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. Click **Add an action** below the trigger.
6. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/SharingLogs`.
   * **File Name:** `share_audit.txt` (overwrite is enabled).
   * **File Content:** Type: `Shared execution trace complete.`
7. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 3: Add a Co-Owner to the Flow

Convert your personal flow into a shared Team flow.

1. Inside the solution explorer, click on **Shared_Ownership_Sandbox** to open its details page.
2. Locate the **Owners** section in the right sidebar. Click **Edit**.
3. A panel will load.
   * In the **Users and groups** search box, type the name or email address of a teammate (or another test user in your developer tenant).
   * Select the user.
4. Click **Save**.
5. **Verify:**
   * Return to the flow details page. Confirm that the flow's Type has transitioned from **Personal** to **Team Flow**.
   * Under the Owners list, verify both you and the added user are listed.
   * *Security check:* Read the warning prompt that appeared during the sharing process. It notifies you that co-owners can access the connections mapped inside this flow.

---

### Step 4: Configure Run-Only User Permissions

Specify how credentials are handled when other users trigger the flow.

1. Return to the details page of `Shared_Ownership_Sandbox`.
2. In the bottom-right corner, locate the **Run-only users** section. Click **Edit**.
3. The configuration panel will load.
   * Under **User/Group access**, search and add the email address of your test user.
4. Locate the **Connections Used** section. You will see your OneDrive connection listed.
5. **Configure OneDrive Credentials:**
   * Click the dropdown next to the OneDrive connection.
   * Select **Provided by run-only user** (the default).
   * *This means that when the other user clicks the trigger button, the file is created inside their own OneDrive folder, not yours.*
6. **Configure Outlook Credentials (Optional Lesson):**
   * *If you had an Outlook action, you could select "Use this connection (<your email>)". This would allow run-only users to send confirmation emails from your email address, acting as a shared system inbox.*
7. Click **Save** at the bottom.

---

### Step 5: Test and Verify Shared Permissions

Verify that the flow executes using the run-only user's credentials.

1. Log in to the Power Automate portal using the credentials of the user you added.
2. Navigate to **Shared with me** (or Solutions -> open the shared solution).
3. Open `Shared_Ownership_Sandbox`.
4. Click **Run** (or Test -> Manually).
   * The trigger will prompt the user to sign in and confirm their OneDrive connection.
   * Click **Run flow** -> **Done**.
5. Open the run history trace.
6. Verify that the run succeeded.
7. **Verify File Location on Disk:**
   * Log in to the *other user's* OneDrive account.
   * Navigate to `/PowerAutomateWork/SharingLogs/`.
   * Confirm `share_audit.txt` exists.
   * *This confirms that the flow executed successfully, and because of the run-only user settings, the file was created in the trigger user's OneDrive space rather than the owner's.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **File permission denied for co-owners** | Using personal credentials. | Configure connections inside shared flows using Connection References pointing to shared accounts. |
