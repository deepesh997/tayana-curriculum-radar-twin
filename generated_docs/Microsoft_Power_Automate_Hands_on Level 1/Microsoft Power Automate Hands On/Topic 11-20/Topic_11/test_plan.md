# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 11: Error Handling

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 11 - Error Handling |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/ErrorHandling/ErrorIncoming/` and `/ErrorLogs/` are created.
* **Workflows Status:** The flow `Error_Handling_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Exception Caught Path (Try Fails -> Catch Runs -> Finally Runs)
* **Description:** Verify that when actions inside `Try_Scope` fail, execution is diverted to `Catch_Scope` and completes the `Finally_Scope` cleanup.
* **Test Steps:**
  1. Open OneDrive and verify `/PowerAutomateWork/ErrorHandling/ErrorIncoming/` is empty (no `target_data.txt` file exists).
  2. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open and trigger a manual run of `Error_Handling_Sandbox`.
  3. Wait for execution to finish. Open the run trace.
* **Expected Result:**
  * `Try_Scope` status shows **Failed**.
  * `Catch_Scope` status shows **Succeeded**. Verify OneDrive `/PowerAutomateWork/ErrorHandling/ErrorLogs/` contains a new error file.
  * `Finally_Scope` status shows **Succeeded**.
  * The overall flow execution status is marked **Succeeded** (green checkmark).

---

#### Test Case 2: Success Routing Verification (Try Succeeds -> Catch Skipped -> Finally Runs)
* **Description:** Verify that when `Try_Scope` succeeds, `Catch_Scope` is skipped and `Finally_Scope` runs.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/ErrorHandling/ErrorIncoming/`.
  2. Create a new text file named `target_data.txt`. Write: `Test standard execution.`
  3. Trigger the flow manually.
  4. Wait for execution to finish. Open the run trace.
* **Expected Result:**
  * `Try_Scope` status shows **Succeeded**.
  * `Catch_Scope` status shows **Skipped** (gray arrow).
  * `Finally_Scope` status shows **Succeeded**.
  * Go to OneDrive `/PowerAutomateWork/ErrorHandling/ErrorIncoming/` and confirm that the file `target_data.txt` has been deleted (cleaned up).

---

#### Test Case 3: Action Timeout Limit Enforcement
* **Description:** Verify that the timeout property is compiled with `PT2M` inside the flow configuration.
* **Test Steps:**
  1. Open `Error_Handling_Sandbox` in edit mode.
  2. Click the three dots (`...`) on `ReadTargetFile` -> **Settings**.
  3. Verify the **Timeout** parameter value.
* **Expected Result:** The Timeout field contains the value `PT2M`.

---

#### Test Case 4: Exponential Retry Policy Configuration
* **Description:** Verify that the retry settings are active on the connector card.
* **Test Steps:**
  1. Open the settings panel of the `ReadTargetFile` card.
  2. Verify the **Retry Policy** configuration.
* **Expected Result:** The Retry Policy dropdown displays **Exponential Interval** with a count of `3`.
