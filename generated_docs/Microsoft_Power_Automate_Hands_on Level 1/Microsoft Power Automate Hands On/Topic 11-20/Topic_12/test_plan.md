# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 12: Debugging & Monitoring

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 12 - Debugging & Monitoring |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/Monitoring/MonitorIncoming/` and `/MonitorOut/` are created.
* **Workflows Status:** The flow `Debugging_Monitoring_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Inducing and Locating Action Failures
* **Description:** Verify that entering invalid file characters triggers an action failure, and confirm that the failed card is highlighted in the execution trace.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `Debugging_Monitoring_Sandbox`.
  2. Click **Run** (or Test -> Manually).
  3. Input parameter:
     * `SourceFileName`: `error:doc*` *(Note: colons and stars are invalid folder filename characters in OneDrive)*
  4. Click **Run flow** -> **Done**.
  5. Go to the flow details page. Open the latest run log.
* **Expected Result:** The run trace displays a status of **Failed**. The card `WriteBackupFile` displays a red cross icon. Expanding the card reveals the error message: `The argument is invalid.`

---

#### Test Case 2: JSON Payload Inspection (Show Raw Inputs/Outputs)
* **Description:** Verify that the raw JSON query properties (Inputs and Outputs) are accessible for auditing.
* **Test Steps:**
  1. Open the failed run trace from Test Case 1.
  2. Click the `WriteBackupFile` card.
  3. Click **Show raw inputs** and inspect the query JSON block.
  4. Click **Show raw outputs** and inspect the HTTP status code.
* **Expected Result:**
  * Inputs: Displays the target folder path and name `"error:doc*.txt"`.
  * Outputs: Displays the HTTP status code `400` (Bad Request).

---

#### Test Case 3: Trigger Resubmission Verification
* **Description:** Verify that resubmitting a failed run successfully re-executes the flow using the original input values.
* **Test Steps:**
  1. In the failed execution trace window, click the **Resubmit** button in the top toolbar.
  2. Click **OK** in the confirmation dialog.
  3. Return to the flow details dashboard and wait for the rerun to complete.
  4. Open the new run log.
* **Expected Result:** A new run is executed. Expand the trigger card. Verify the input parameter is identical to the original run (`error:doc*`). The action `WriteBackupFile` fails again, confirming the payload matches the original.

---

#### Test Case 4: Corrected Input Execution Verification
* **Description:** Verify that running the flow with valid parameters succeeds and writes the file.
* **Test Steps:**
  1. Trigger the flow manually.
  2. Input parameter:
     * `SourceFileName`: `valid_file_name`
  3. Click **Run flow** -> **Done**.
  4. Inspect the run history.
* **Expected Result:** The execution status reports **Succeeded**. Go to OneDrive `/PowerAutomateWork/Monitoring/MonitorOut/` and confirm that `valid_file_name.txt` has been created.
