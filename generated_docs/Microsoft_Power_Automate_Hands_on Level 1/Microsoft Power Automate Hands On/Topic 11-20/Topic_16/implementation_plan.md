# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 16: Concurrency Control (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **Concurrency Control** in Power Automate. You will build a hands-on project to practice:
1. Setting up parallel loop execution settings.
2. Creating unique log file paths using GUID expressions.
3. Troubleshooting and avoiding race conditions on variables.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for parallel run logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `Concurrency`.
4. Open `Concurrency` and create a subfolder named `ParallelLogs`.
5. Verify the path is `/PowerAutomateWork/Concurrency/ParallelLogs`.

---

### Step 2: Initialize the Concurrency Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Concurrency_Control_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Define a Static JSON Array

Initialize an array containing multiple records to simulate a batch dataset.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Compose - Data Operations**. Rename this card to `BatchItemsData`.
3. Click the Inputs box and paste this JSON array representing 10 products:
   ```json
   [
     { "ID": 101, "Product": "Laptop" },
     { "ID": 102, "Product": "Monitor" },
     { "ID": 103, "Product": "Keyboard" },
     { "ID": 104, "Product": "Mouse" },
     { "ID": 105, "Product": "Headset" },
     { "ID": 106, "Product": "Docking Station" },
     { "ID": 107, "Product": "Webcam" },
     { "ID": 108, "Product": "USB Drive" },
     { "ID": 109, "Product": "HDMI Cable" },
     { "ID": 110, "Product": "Desk Pad" }
   ]
   ```

---

### Step 4: Add Apply to each Loop and Enable Concurrency

Configure the loop settings to run all iterations in parallel.

1. Click **Add an action** below the Compose card.
2. Search and select: **Apply to each - Control**.
   * **Select an output from previous steps:** Click the field -> select the **Outputs** token from `BatchItemsData`.
3. **Toggle Concurrency settings:**
   1. Click the three dots (`...`) in the top-right corner of the **Apply to each** card -> select **Settings**.
   2. Locate **Concurrency Control**. Toggle the switch to **On**.
   3. Drag the slider to set the **Degree of Parallelism** to `10`.
   4. Click **Done**.
   * *Note: The loop is now configured to execute all 10 item iterations simultaneously.*

---

### Step 5: Add Thread-Safe File Logging Inside the Loop

Create file receipts inside the parallel loop.

1. Click **Add an action** inside the Apply to each loop container.
2. Search and select: **Create file - OneDrive for Business**. Rename this card to `WriteParallelLog`. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Concurrency/ParallelLogs`.
   * **File Name:** Click the field -> select **Expression (fx)** tab -> enter the unique naming expression:
     `concat('log_', item()?['ID'], '_', guid(), '.txt')`
     Click **Add**.
     *(Adding guid() is a critical thread-safety step. If multiple threads run at the exact same millisecond, guid() prevents them from overwriting each other).*
   * **File Content:** Type: `Parallel Thread Output. Item: [Select Expression fx -> item()?['Product']]`.

---

### Step 6: Test and Verify Concurrency Run Profiles

Perform a manual test run and analyze duration statistics.

1. **Trigger the Run:**
   * Open `Concurrency_Control_Sandbox` -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
2. **Audit Run Trace and Durations:**
   * Open the successful run trace.
   * Expand the **Apply to each** loop card.
   * Click on the **WriteParallelLog** card. Look at the execution duration details.
   * Confirm that all 10 loop iterations completed in parallel.
   * *Because parallelism is set to 10, the loop duration will match the time taken by a single file creation call (~1-2 seconds), rather than 10 times that duration (~15 seconds).*
3. **Verify Files in OneDrive:**
   * Go to OneDrive `/PowerAutomateWork/Concurrency/ParallelLogs/`.
   * Confirm that 10 unique files exist (one for each product ID).
4. **Demonstrating Race Conditions (Optional Lesson):**
   * *Try this to see a race condition: Initialize an integer variable `Counter` at the root. Inside the parallel loop, add an "Increment variable: Counter by 1" action. Run the flow. Look at the variable outputs. The final counter value will be incorrect or corrupted because multiple parallel threads attempted to read and write to the variable memory simultaneously. This proves variables are NOT thread-safe inside concurrent loops.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Race conditions on file writing** | Concurrent threads sharing same name. | Append the dynamic file identifier or a GUID suffix to the destination file names. |
