# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 12: Debugging & Monitoring (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Debugging & Monitoring** in Power Automate. You will build a hands-on project to practice:
1. Navigating execution traces and run history logs.
2. Auditing inputs/outputs JSON structures.
3. Troubleshooting runtime action exceptions.
4. Rerunning transactions using the **Resubmit** tool.

---

### Step 1: Pre-Create the Directories in OneDrive

Create folders to trigger files and trace runs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `Monitoring`.
4. Open `Monitoring` and create two subfolders:
   * `MonitorIncoming` (folder where we drop source documents)
   * `MonitorOut` (folder where we copy documents)
5. Verify folders exist.

---

### Step 2: Initialize the Monitoring Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Debugging_Monitoring_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. Click the trigger card **Manually trigger a flow**. Click **+ Add an input** -> select **Text**.
   * Label: `SourceFileName` (e.g. Type `test_document`)

---

### Step 3: Add File Copy Action

Configure a card to copy file content in OneDrive.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Create file - OneDrive for Business**. Rename this action to: `WriteBackupFile`. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Monitoring/MonitorOut`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the expression:
     `concat(triggerBody()?['text'], '.txt')`
     Click **Add**.
   * **File Content:** Type: `Audit log copy. Source filename: [Select "SourceFileName" trigger token]`.
3. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 4: Induce a Runtime Failure for Debugging

Trigger a manual run with invalid characters to force the copy action to fail.

1. Open `Debugging_Monitoring_Sandbox` and click **Run** (or Test -> Manually).
2. The inputs panel will prompt you. Enter:
   * **SourceFileName:** `invalid/file:name*`
   * *Note: OneDrive filenames cannot contain slashes, colons, or stars. This input is guaranteed to crash the copy action.*
3. Click **Run flow** -> **Done**.
4. The page will reload and show the run execution status as **Failed**.

---

### Step 5: Audit Run Trace & Inspect JSON Payloads

Examine the failed execution logs to extract error messages.

1. In the flow run history list, click on the failed run timestamp.
2. The page will render the execution trace.
   * Verify the `WriteBackupFile` card displays a red cross icon (**Failed**).
3. Click on the **WriteBackupFile** card to expand it.
4. **Inspect JSON Inputs:**
   * Locate the **Inputs** section.
   * Click **Show raw inputs** to review the JSON payload sent to OneDrive:
     ```json
     {
       "host": { ... },
       "method": "post",
       "path": "/datasets/default/files",
       "queries": {
         "folderPath": "/PowerAutomateWork/Monitoring/MonitorOut",
         "name": "invalid/file:name*.txt"
       },
       "body": "..."
     }
     ```
5. **Inspect JSON Outputs (Error Details):**
   * Scroll down to the **Outputs** section.
   * Click **Show raw outputs**.
   * Locate the error body block. Confirm you see the HTTP status code `400` (Bad Request) and the error message indicating invalid characters inside the name property.

---

### Step 6: Correct the Error and Resubmit the Flow

Rerun the failed transaction without triggering a new button launch from scratch.

1. Open the failed run trace again (or stay in the current run window).
2. In the top toolbar of the trace viewer, click the **Resubmit** button.
3. A confirmation dialog will appear: *"Resubmitting this run will rerun it with the same trigger inputs. Do you want to continue?"*
4. Click **OK**.
5. *Note: Since the input `invalid/file:name*` remains unchanged, the resubmitted flow will fail again. This verifies that resubmission successfully synchronizes the exact trigger payload.*
6. **Rerun with Corrected Input:**
   * Run the flow again manually from the portal details page.
   * Enter input: `valid_debug_doc`
   * Click **Run flow** -> **Done**.
   * Open the run history. Confirm the execution succeeded (green checkmark).
   * Go to OneDrive `/PowerAutomateWork/Monitoring/MonitorOut/` and confirm `valid_debug_doc.txt` has been written successfully.

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Resubmitting a run fails** | Source file was deleted. | Verify that the source file referenced in the trigger outputs still exists, or trigger a new manual execution. |
