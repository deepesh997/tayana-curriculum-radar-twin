# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 8: Variables & Data Handling (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **Variables & Data Handling** in Power Automate. You will build a hands-on project to practice:
1. Initializing variables at the flow root.
2. Incrementing integer counters inside loops.
3. Appending items to string and array variables.
4. Exporting compiled variable summaries to OneDrive.

---

### Step 1: Pre-Create the Directories in OneDrive

Create folders for variables processing.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `Variables`.
4. Open `Variables` and create two subfolders:
   * `VariablesIncoming` (folder where source files are loaded)
   * `VariablesLogs` (folder where compile outputs are logged)
5. Verify folder structures exist.

---

### Step 2: Initialize Variables in a New Flow

Create a new flow inside your solution sandbox and initialize multiple variable types.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Variable_Calculation_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. **Add Variable Actions at Root Level:**
   * Click **+** -> **Add an action** below the trigger.
   * Search and select: **Initialize variable - Variables**. Set parameters:
     * **Name:** `ProcessedCount`
     * **Type:** `Integer`
     * **Value:** `0`
   * Click **Add an action** below the variable card.
   * Search and select: **Initialize variable - Variables**. Set parameters:
     * **Name:** `FileListArray`
     * **Type:** `Array`
     * **Value:** Leave blank.
   * Click **Add an action** below the array card.
   * Search and select: **Initialize variable - Variables**. Set parameters:
     * **Name:** `SummaryLogString`
     * **Type:** `String`
     * **Value:** Type: `Processing Summary Log: \n` (Press `Enter` to create a newline).
6. Save the flow.

---

### Step 3: Fetch Files and Configure the Loop

Add steps to retrieve OneDrive files and loop through them.

1. Click **Add an action** below the variables.
2. Search and select: **List files in folder - OneDrive for Business**.
   * **Folder:** Select `/PowerAutomateWork/Variables/VariablesIncoming`.
3. Click **Add an action** below the listing card.
4. Search and select: **Apply to each - Control**.
   * **Select an output from previous steps:** Select the **value** array token from the *List files in folder* outputs.

---

### Step 4: Modify Variables inside the Loop Container

Configure actions to alter your initialized variables as the loop processes.

1. **Increment the Integer Counter:**
   * Click **Add an action** inside the Apply to each loop.
   * Search and select: **Increment variable - Variables**.
     * **Name:** Select `ProcessedCount`.
     * **Value:** `1` *(Adds 1 to the counter on each loop iteration)*.
2. **Append to the Array List:**
   * Click **Add an action** inside the loop (below the increment card).
   * Search and select: **Append to array variable - Variables**.
     * **Name:** Select `FileListArray`.
     * **Value:** Select the **Name** token from the Apply to each dynamic content.
3. **Append to the Summary Log String:**
   * Click **Add an action** inside the loop (below the array card).
   * Search and select: **Append to string variable - Variables**.
     * **Name:** Select `SummaryLogString`.
     * **Value:** Type: `Processed File: [Name Token] (Index: [ProcessedCount Token]) \n`
       *(Replace brackets with their dynamic tokens, and press Enter to create a newline).*

---

### Step 5: Export Variables to OneDrive

Write the compiled variables to a text file in your logs folder.

1. Click **Add an action** below the Apply to each loop container (outside the loop).
2. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Variables/VariablesLogs`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the expression:
     `concat('audit_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Type:
     ```text
     Pipeline Total Processed Count: [Select "ProcessedCount" variable token]
     
     List of Files:
     [Select "FileListArray" variable token]
     
     Audit Run Log:
     [Select "SummaryLogString" variable token]
     ```
3. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Variable Handling

Perform runs to verify variable modification and output files.

1. **Upload Test Files:**
   * Go to OneDrive and upload 3 dummy text files to `/PowerAutomateWork/Variables/VariablesIncoming/` (e.g. `docA.txt`, `docB.txt`, `docC.txt`).
2. **Trigger the Run:**
   * Open `Variable_Calculation_Sandbox` -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
3. **Audit Execution Trace:**
   * Open the successful run trace.
   * Expand the **Apply to each** loop. Confirm the loop ran 3 times.
   * Scroll down and click the **Create file** card. Under **Inputs / File Content**, check the generated string.
4. **Verify Log File in OneDrive:**
   * Go to OneDrive folder `/PowerAutomateWork/Variables/VariablesLogs/` and open the generated audit file.
   * Confirm the content matches:
     ```text
     Pipeline Total Processed Count: 3
     
     List of Files:
     [
       "docA.txt",
       "docB.txt",
       "docC.txt"
     ]
     
     Audit Run Log:
     Processing Summary Log: 
     Processed File: docA.txt (Index: 1) 
     Processed File: docB.txt (Index: 2) 
     Processed File: docC.txt (Index: 3) 
     ```
   * *This confirms the integer incremented, the array compiled the filenames, and the string concatenated the audit lines successfully.*

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Variable declaration fails inside loop** | Variables initialized inside loops. | Move the Initialize variable card to the root level of the workflow. Variables cannot be declared inside Scopes, Loops, or Conditions. |
| **Variable type mismatch error** | Appending incorrect data types. | Confirm you are appending strings to string variables and integers to integer variables. |
