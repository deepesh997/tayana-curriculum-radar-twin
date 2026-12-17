# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 2: Triggers

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 2 - Triggers |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Before executing test cases, ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/TriggerIncoming/` and `/PowerAutomateWork/TriggerAlerts/` are created and currently empty.
* **Workflows Status:** Both `Manual_CSV_Creator` and `Conditional_Data_Processor` are turned **On** in your solution sandbox.
* **OAuth Connections:** The connections for **OneDrive for Business** are fully verified and authenticated.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Manual CSV Creator Trigger Input Verification
* **Description:** Verify the manual trigger interface prompts, accepts, and processes custom user inputs correctly.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `Manual_CSV_Creator`.
  2. Click **Run**.
  3. Verify the inputs panel prompts for three fields: `DataFileName`, `CustomerName`, and `UrgencyLevel`.
  4. Enter the values:
     * `DataFileName`: `data_invoices`
     * `CustomerName`: `Apex Holdings`
     * `UrgencyLevel`: `Critical`
  5. Click **Run flow**, then click **Done**.
  6. Go to OneDrive directory `/PowerAutomateWork/TriggerIncoming/`.
* **Expected Result:** A file named `data_invoices.csv` is created. Inside the file, verify the text matches:
  ```text
  Customer,Urgency
  Apex Holdings,Critical
  ```

---

#### Test Case 2: Automated Trigger Condition Compliance (Fires Flow)
* **Description:** Verify that a file satisfying the trigger conditions successfully runs the automated flow.
* **Test Steps:**
  1. Ensure Test Case 1 succeeded, generating `data_invoices.csv` in the `/TriggerIncoming/` directory.
  2. Wait 60 seconds (polling interval).
  3. Navigate to `Conditional_Data_Processor` and open the **Run History** dashboard.
  4. Locate the latest run. Check that the status shows **Succeeded**.
  5. Navigate to OneDrive directory `/PowerAutomateWork/TriggerIncoming/` and confirm the file `data_invoices.csv` has been deleted (cleaned up).
  6. Go to `/PowerAutomateWork/TriggerAlerts/` and open the newly created alert log.
* **Expected Result:** The run history trace displays a green checkmark. The OneDrive `/TriggerAlerts/` folder contains a new text file reporting:
  `Audit Alert: A valid data file named "data_invoices.csv" was successfully processed by the trigger conditions.`

---

#### Test Case 3: Automated Trigger Condition Exclusion (Skips Flow)
* **Description:** Verify that files failing to meet the trigger condition filters are excluded, resulting in 0 flow executions.
* **Test Steps:**
  1. Run `Manual_CSV_Creator` again.
  2. Fill out inputs as:
     * `DataFileName`: `annual_financials` *(Non-compliant: does not start with "data_")*
     * `CustomerName`: `Apex Holdings`
     * `UrgencyLevel`: `Medium`
  3. Click **Run flow** -> **Done**.
  4. Go to OneDrive `/PowerAutomateWork/TriggerIncoming/` and confirm `annual_financials.csv` is written.
  5. Wait 90 seconds.
  6. Check the run history dashboard of `Conditional_Data_Processor`.
* **Expected Result:** The run history remains unchanged. No new run is recorded. The file `annual_financials.csv` remains in the `/TriggerIncoming/` folder (not processed or deleted). This proves the trigger conditions correctly filtered out the run at the platform level.

---

#### Test Case 4: Trigger History Diagnostics Verification
* **Description:** Audit the polling trigger logs to trace polling intervals and skipped runs.
* **Test Steps:**
  1. Open the details page for `Conditional_Data_Processor`.
  2. In the top-right menu bar, click **Triggers** -> **Trigger History**.
  3. Inspect the history list. You will see columns for:
     * **Timestamp:** The time Power Automate checked OneDrive.
     * **Status:** Shows `Succeeded` (when a file matched), `Skipped` (when no file existed or files did not match conditions), or `Failed`.
  4. Click on the skipped log timestamp matching your Test Case 3 upload.
  5. Inspect the output JSON body.
* **Expected Result:** The trigger outputs display the file metadata (e.g. `Name: annual_financials.csv`), and verify the condition logs show the filter evaluation resulted in `false`.
