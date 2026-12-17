# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 11: Error Handling (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **Error Handling** in Power Automate. You will implement a production-grade Try/Catch/Finally architecture using **Scope** containers and configure retry policies and timeouts on connectors.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for processing and error logging.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `ErrorHandling`.
4. Open `ErrorHandling` and create two subfolders:
   * `ErrorIncoming` (folder where we place incoming test documents)
   * `ErrorLogs` (folder where exception details are logged)
5. Verify folder structures exist.

---

### Step 2: Initialize the Error Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Error_Handling_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Implement the Try_Scope Block and Actions

Add the first scope container to isolate primary data actions.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Scope - Control** (built-in action). Rename this card to `Try_Scope`.
3. **Add Actions Inside Try_Scope:**
   * Click **Add an action** inside the `Try_Scope` container box.
   * Search and select: **Get file content - OneDrive for Business**. Rename this action to `ReadTargetFile`. Set parameters:
     * **File:** Type `/PowerAutomateWork/ErrorHandling/ErrorIncoming/target_data.txt` manually into the file path box. (This file path will be missing during Test Case 1 to trigger a failure).
   * **Configure Retry Policy and Timeout:**
     1. Click the three dots (`...`) on the `ReadTargetFile` card -> select **Settings**.
     2. Locate the **Retry Policy** option. Select **Exponential Interval** from the dropdown. Set **Count** to `3`.
     3. Locate the **Timeout** text box. Enter `PT2M` (2 minutes).
     4. Click **Done**.

---

### Step 4: Implement the Catch_Scope Block (Run After Failure)

Add a scope container to catch exceptions and log details.

1. Click **Add an action** below the `Try_Scope` card (make sure you add it outside the container, in the main flow body).
2. Search and select: **Scope - Control**. Rename this card to `Catch_Scope`.
3. **Configure Run After for Catch_Scope:**
   * Click the three dots (`...`) on `Catch_Scope` -> select **Configure Run After**.
   * Uncheck **is successful**.
   * Check **has failed** and **has timed out**.
   * Click **Done**.
   * *Note: You will see a red dotted arrow pointing from Try_Scope to Catch_Scope, indicating it only executes if actions inside Try fail.*
4. **Add Actions Inside Catch_Scope:**
   * Click **Add an action** inside `Catch_Scope`.
   * Search and select: **Create file - OneDrive for Business**. Set parameters:
     * **Folder Path:** Select `/PowerAutomateWork/ErrorHandling/ErrorLogs`.
     * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the expression:
       `concat('error_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
       Click **Add**.
     * **File Content:** Type: `Critical Error: The Try_Scope failed to execute. ReadTargetFile action triggered an exception. Pipeline execution diverted to Catch_Scope.`

---

### Step 5: Implement the Finally_Scope Block (Always Run Cleanup)

Add a final scope container to clean up the workspace, configured to run always.

1. Click **Add an action** below the `Catch_Scope` card (outside the container).
2. Search and select: **Scope - Control**. Rename this card to `Finally_Scope`.
3. **Configure Run After for Finally_Scope:**
   * Click the three dots (`...`) on `Finally_Scope` -> select **Configure Run After**.
   * Verify that **is successful** is checked.
   * Check **is skipped** as well. *(If Catch is skipped because Try succeeded, Finally must still run).*
   * Click **Done**.
   * *Note: The arrow pointing to Finally_Scope will show as a blue dotted line.*
4. **Add Actions Inside Finally_Scope:**
   * Click **Add an action** inside `Finally_Scope`.
   * Search and select: **Delete file - OneDrive for Business**. Set parameters:
     * **File:** Type `/PowerAutomateWork/ErrorHandling/ErrorIncoming/target_data.txt` manually.
     * Click the three dots (`...`) on this Delete file card -> select **Configure Run After** -> check **is successful**, **has failed**, **is skipped**, and **has timed out** -> click **Done**. *(This ensures that even if no file exists to delete, the cleanup step does not crash the Finally scope).*
5. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Exception Handling

Perform runs to check Try-Catch-Finally execution pathways.

1. **Test Case 1: Exception Caught Path (Try Fails -> Catch Runs -> Finally Runs)**
   * Ensure `/PowerAutomateWork/ErrorHandling/ErrorIncoming/` is empty (meaning `target_data.txt` does not exist).
   * Open `Error_Handling_Sandbox` and click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
   * Open the run history trace.
   * **Verify the Trace:**
     * `Try_Scope` displays a red cross icon (**Failed**).
     * `Catch_Scope` displays a green checkmark (**Succeeded**). The create log file action executed.
     * `Finally_Scope` displays a green checkmark (**Succeeded**). The cleanup action completed.
     * The overall flow run status reports **Succeeded** because the exception was successfully caught and handled!
     * Verify OneDrive `/PowerAutomateWork/ErrorHandling/ErrorLogs/` contains the error text file.

2. **Test Case 2: Success Path (Try Succeeds -> Catch Skipped -> Finally Runs)**
   * Go to OneDrive. Inside `/PowerAutomateWork/ErrorHandling/ErrorIncoming/`, create a new text file named `target_data.txt`. Write: `Core pipeline data.`
   * Run the flow again.
   * Open the run history trace.
   * **Verify the Trace:**
     * `Try_Scope` displays a green checkmark (**Succeeded**).
     * `Catch_Scope` displays a gray arrow icon (**Skipped**).
     * `Finally_Scope` displays a green checkmark (**Succeeded**).
     * Confirm OneDrive folder `/PowerAutomateWork/ErrorHandling/ErrorIncoming/` is empty (the file `target_data.txt` was successfully deleted by the Finally scope cleanup action).

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Finally Scope is skipped on Try failure** | Catch scope did not propagate run status. | Ensure Finally_Scope is configured to run after Catch_Scope is successful or skipped. |
