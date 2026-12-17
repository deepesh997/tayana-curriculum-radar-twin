# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 7: Loops & Iteration (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **Loops & Iteration** in Power Automate. You will build a hands-on project to practice:
1. Processing arrays concurrently inside an **Apply to each** loop.
2. Building an asynchronous status checking loop using a **Do Until** card.
3. Defining strict limits (iterations and timeouts) to avoid infinite loops.

---

### Step 1: Pre-Create the Directories in OneDrive

Create folders for loop processing and status tracking.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `Loops`.
4. Open `Loops` and create two subfolders:
   * `LoopsIncoming` (monitored directory containing batch files)
   * `LoopsLogs` (destination folder for processed file logs)
5. Go back to the root `Loops` folder. Create a new blank text file named `LoopsStatus.txt`.
   * Open the file and write: `Pending`
   * Save the file.
6. Verify folder structures and status file are created.

---

### Step 2: Initialize the Loop Sandbox Flow

Create a new scheduled flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Loop_Iteration_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Add Variables and File Listing Action

Initialize variables and list the files in OneDrive to generate a processing array.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Initialize variable - Variables** (built-in action). Set the parameters:
   * **Name:** `StatusCheck`
   * **Type:** `String`
   * **Value:** Type `Pending`
3. Click **Add an action** below the variable card.
4. Search and select: **List files in folder - OneDrive for Business**.
   * **Folder:** Select `/PowerAutomateWork/Loops/LoopsIncoming`.

---

### Step 4: Implement Apply to each with Concurrency Control

Loop through the files concurrently.

1. Click **Add an action** below the *List files* card.
2. Search and select: **Apply to each - Control** (built-in action).
3. **Select an output from previous steps:** Click the box -> select the **value** array token from the *List files in folder* outputs.
4. **Enable Concurrency Control:**
   * Click the three dots (`...`) in the top-right corner of the **Apply to each** card -> select **Settings**.
   * Toggle **Concurrency Control** to **On**.
   * Drag the slider to set the **Degree of Parallelism** to `10`.
   * Click **Done**.
5. **Add Actions Inside the Loop:**
   * Click **Add an action** inside the Apply to each container.
   * Search and select: **Create file - OneDrive for Business**. Set parameters:
     * **Folder Path:** Select `/PowerAutomateWork/Loops/LoopsLogs`.
     * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the expression:
       `concat('processed_', utcNow('yyyyMMdd-HHmmss'), '_', guid(), '.txt')`
       *(Adding guid() ensures parallel files do not conflict or overwrite)*. Click **Add**.
     * **File Content:** Select the **Name** token from the Apply to each dynamic content.

---

### Step 5: Implement Do Until with Strict Limits

Add a Do Until loop that repeatedly reads the status file until it is set to "Completed".

1. Click **Add an action** below the Apply to each loop (outside the loop container).
2. Search and select: **Do until - Control** (built-in action).
3. **Configure the Loop Limits:**
   * In the top-right corner of the **Do until** card, click **Change limits**. Set parameters:
     * **Count (Max Iterations):** Type `5`.
     * **Timeout:** Type `PT5M` (5 minutes).
4. **Configure the Loop Exit Condition:**
   * **Choose a value (Left):** Select the `StatusCheck` variable token from the dynamic content panel.
   * **Operator (Center):** Select **is equal to**.
   * **Choose a value (Right):** Type `Completed`.
5. **Add Actions Inside the Do Until Loop:**
   * Click **Add an action** inside the Do Until container.
   * Search and select: **Get file content - OneDrive for Business**. Rename this action to `ReadStatusFile`. Set parameters:
     * **File:** Select `/PowerAutomateWork/Loops/LoopsStatus.txt` using the picker.
   * Click **Add an action** inside the Do Until loop below the read step.
   * Search and select: **Set variable - Variables**. Set parameters:
     * **Name:** Select `StatusCheck`.
     * **Value:** Select the **File content** token from `ReadStatusFile`.
   * Click **Add an action** below the set variable card inside the loop.
   * Search and select: **Delay - Schedule** (built-in action).
     * **Count:** `10`
     * **Unit:** `Second` *(This pauses the loop for 10 seconds between checks)*.
6. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Loop Operations

Perform runs to verify loop concurrency and bounded loop exits.

1. **Verify Concurrency Processing:**
   * Upload 5 dummy text files into `/PowerAutomateWork/Loops/LoopsIncoming/` (e.g. `doc1.txt`, `doc2.txt`, etc.).
   * Open `Loop_Iteration_Sandbox` and click **Run** (or Test -> Manually).
   * Confirm the flow runs successfully.
   * Open the run trace. Expand the **Apply to each** card.
   * Confirm that all 5 files were processed concurrently. Check `/PowerAutomateWork/Loops/LoopsLogs/` to see that 5 logs were generated.

2. **Verify Do Until Timeout Limit (Exiting after 5 loops):**
   * Ensure `/PowerAutomateWork/Loops/LoopsStatus.txt` contains `Pending`.
   * Run the flow again.
   * Open the run history. The flow will run in-progress for about 50 seconds (looping 5 times, waiting 10 seconds each time).
   * Check the trace. The **Do until** loop will complete successfully.
   * Expand the Do until card. Confirm the header reads: `5 iterations executed`.
   * *This confirms the loop successfully exited because it reached its maximum iteration limit of 5, preventing it from looping forever.*

3. **Verify Do Until Success Exit (Exiting on Condition):**
   * Run the flow again.
   * While the flow is running in-progress, go to OneDrive. Open `/PowerAutomateWork/Loops/LoopsStatus.txt` and change the text from `Pending` to `Completed`. Save the file.
   * Return to the run trace. The flow will exit immediately on the next check.
   * Expand the Do until card. Confirm the execution stopped after fewer than 5 iterations.
   * *This confirms your condition evaluations work correctly.*

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Do Until loop spins forever** | Exit condition variable never changes. | Verify that the variable checked in loop criteria is updated inside the loop body (e.g., re-reading file status). |
| **Apply to each concurrency errors** | Race conditions modifying variables. | Disable concurrency or use in-memory Compose operations instead of modifying variable instances concurrently. |
