# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 18: Timeouts

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 18 - Timeouts |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/Timeouts/TimeoutLogs/` is created and empty.
* **Workflows Status:** The flow `Timeout_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Timeout Compilation Settings Audit
* **Description:** Verify that the SimulateSlowCall action settings are compiled with a timeout limit of `PT10S`.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `Timeout_Sandbox` in edit mode.
  2. Click the three dots (`...`) on `SimulateSlowCall` -> **Settings**.
  3. Verify the **Timeout** parameter value.
* **Expected Result:** The Timeout field contains the value `PT10S`.

---

#### Test Case 2: Run Duration Limit Verification (10-Second Stop)
* **Description:** Verify that the workflow terminates the Delay action exactly at the 10-second mark, rather than waiting for 30 seconds.
* **Test Steps:**
  1. Trigger a manual run of `Timeout_Sandbox`.
  2. In the run history log, inspect the **Duration** column of the `SimulateSlowCall` step.
* **Expected Result:** The execution trace highlights `SimulateSlowCall` in red (Failed/TimedOut) with an execution duration of exactly `10 seconds`.

---

#### Test Case 3: Timeout Branch Routing (Run After execution)
* **Description:** Verify that when `SimulateSlowCall` times out, execution is diverted to the `LogTimeoutAlert` action.
* **Test Steps:**
  1. Inspect the execution run trace from Test Case 2.
  2. Locate the card `LogTimeoutAlert`.
* **Expected Result:** The card displays a green checkmark, indicating it executed successfully on the timeout exception path.

---

#### Test Case 4: Alert File Verification in OneDrive
* **Description:** Verify that the timeout log file is written with the correct alert message in OneDrive.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/Timeouts/TimeoutLogs/`.
  2. Open the newly created alert text file.
  3. Verify the content.
* **Expected Result:** The file contains the text:
  `SLA Alert: The SimulateSlowCall action exceeded its 10-second threshold and timed out. Fallback log executed.`
 Richmond, USA
