# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 17: Retry Policies (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **Retry Policies** in Power Automate. You will practice configuring and auditing fault-tolerant request cards:
1. Setting up an HTTP API request in a Developer Sandbox.
2. Configuring settings to implement custom **Exponential Interval** retries.
3. Auditing the run logs to trace retry attempts.

---

### Step 1: Access the Developer Sandbox Environment

The **HTTP** connector is a premium action. To follow this lab for free:
1. Go to the Power Automate Portal: `https://make.powerautomate.com/`.
2. In the top-right corner, click the **Environment** dropdown and verify you are inside your **Developer Environment** (e.g. `Trainee's Environment (Developer)`). Developer environments allow you to run and test premium connector cards for free.

---

### Step 2: Initialize the Retry Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal inside your Developer Environment.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Retry_Policies_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Add HTTP Action and Configure Exponential Retry Settings

Configure the card to perform a GET request and define retry intervals.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **HTTP - HTTP** (represented by a green globe icon, Premium).
3. Rename this card to: `FetchEndpointData`.
4. Configure parameters:
   * **Method:** Select `GET`.
   * **URI:** Type: `https://jsonplaceholder.typicode.com/posts/2`
5. **Configure the Exponential Retry Policy:**
   1. Click the three dots (`...`) on the `FetchEndpointData` card -> select **Settings**.
   2. Scroll down to locate the **Retry Policy** configuration.
   3. In the dropdown, select **Exponential Interval**.
   4. Configure parameters:
      * **Count:** Type `3` *(Max number of retry attempts)*.
      * **Minimum Interval:** Type `PT10S` *(Minimum wait of 10 seconds)*.
      * **Maximum Interval:** Type `PT1M` *(Maximum wait of 1 minute)*.
   5. Click **Done**.
6. Save the flow.

---

### Step 4: Add Logging Steps

Write a receipt file in OneDrive once the API request completes.

1. Click **Add an action** below the `FetchEndpointData` card.
2. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork` (or create a new folder named `RetryLogs`).
   * **File Name:** `retry_audit.txt` (overwrite is enabled).
   * **File Content:** Type:
     ```text
     API Request completed.
     Response Code: [Select Expression fx -> outputs('FetchEndpointData')?['statusCode']]
     Post Body Content: [Select Expression fx -> body('FetchEndpointData')?['body']]
     ```

---

### Step 5: Test and Verify Retry Behaviors

Perform runs to test the configuration.

1. **Verify Successful Run (Standard Path):**
   * Run the flow manually.
   * Open the run history trace.
   * Confirm `FetchEndpointData` succeeded immediately (green checkmark). Expand the card and verify outputs displays status `200` (OK).
   * Verify OneDrive contains the `retry_audit.txt` file.

2. **Auditing Retry Policies (Mock Verification):**
   * *How to view retry traces:* If the target API server was offline or returned a transient error code (like `429` or `503`), the `FetchEndpointData` card would show a clock/retry status in the trace.
   * If you expand a running/retrying card, you will see a list of individual attempts:
     * **Attempt 1:** Failed (returned status 429). Waiting 10 seconds.
     * **Attempt 2:** Failed. Waiting 30 seconds (exponential increase).
     * **Attempt 3:** Succeeded (returned status 200).
   * The action compiles all attempts, and if any attempt succeeds, the overall card displays a green checkmark.
   * *This confirms your retry settings are active and protect your workflow from transient dropouts.*
 Richmond, USA

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Actions fail immediately on transient error** | Retry Policy set to none. | Open card Settings and set Retry Policy to Fixed Interval or Exponential Backoff. |
