# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 18: Timeouts (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **Timeouts** in Power Automate. You will build a hands-on project to practice:
1. Setting custom timeouts using ISO 8601 duration syntax.
2. Simulating a hanging card using the `Delay` action.
3. Implementing a fallback alert branch triggered only by timeout events.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for timeout logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `Timeouts`.
4. Open `Timeouts` and create a subfolder named `TimeoutLogs`.
5. Verify the path is `/PowerAutomateWork/Timeouts/TimeoutLogs`.

---

### Step 2: Initialize the Timeout Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Timeout_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Add Delay Action and Configure a Short Timeout

Add a Delay card to simulate a slow transaction and configure it to time out quickly.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Delay - Schedule** (built-in action). Rename this card to: `SimulateSlowCall`.
3. Configure parameters:
   * **Count:** `30`
   * **Unit:** `Second` *(This configures the card to wait/sleep for 30 seconds)*.
4. **Configure the Action Timeout Limit:**
   1. Click the three dots (`...`) on the `SimulateSlowCall` card -> select **Settings**.
   2. Locate the **Timeout** text box at the bottom.
   3. Type: `PT10S` *(This limits the maximum action run duration to 10 seconds)*.
   4. Click **Done**.
   * *Note: Since the delay is set to 30 seconds but the timeout limits it to 10 seconds, this action is guaranteed to crash due to a timeout exception at the 10-second mark.*

---

### Step 4: Add Timeout Fallback Alert Action

Add a logging card configured to run only if the delay step times out.

1. Click **Add an action** below the `SimulateSlowCall` card.
2. Search and select: **Create file - OneDrive for Business**. Rename this card to: `LogTimeoutAlert`. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Timeouts/TimeoutLogs`.
   * **File Name:** Click the field -> select **Expression (fx)** tab -> enter the expression:
     `concat('timeout_alert_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Type: `SLA Alert: The SimulateSlowCall action exceeded its 10-second threshold and timed out. Fallback log executed.`
3. **Configure Run After for the Alert Card:**
   1. Click the three dots (`...`) on `LogTimeoutAlert` -> select **Configure Run After**.
   2. Uncheck **is successful** (the default).
   3. Check **has timed out**.
   4. Click **Done**.
   * *Note: A red dotted arrow will connect the Delay card to the alert card, verifying the timeout routing is active.*
4. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 5: Test and Verify Timeout Exceptions

Perform runs to test execution limits and routing pathways.

1. **Trigger the Run:**
   * Open `Timeout_Sandbox` -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
2. **Audit Execution Timings:**
   * Open the run history trace. The flow will process for exactly 10 seconds.
   * Expand the trace.
   * Confirm `SimulateSlowCall` displays a red cross icon. Expand the card and check the error message: `The action timed out.`
   * Confirm the execution duration of the delay card is exactly `10 seconds` (not 30 seconds).
   * Confirm `LogTimeoutAlert` displays a green checkmark, indicating it executed successfully.
3. **Verify File Receipt in OneDrive:**
   * Go to OneDrive `/PowerAutomateWork/Timeouts/TimeoutLogs/`.
   * Confirm a new `timeout_alert_<timestamp>.txt` file exists. Open it and verify the text.
   * *This confirms the timeout limits compile successfully and divert execution down the correct SLA fallback paths.*
 Richmond, USA

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Timeout configuration fails to save** | Incorrect ISO 8601 formatting. | Specify values using standard duration formatting (e.g. PT10S for 10 seconds, PT1M for 1 minute). |
