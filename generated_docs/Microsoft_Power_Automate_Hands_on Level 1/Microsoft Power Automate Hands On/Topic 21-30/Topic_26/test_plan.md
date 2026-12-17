# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 26: Trigger Conditions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 26 - Trigger Conditions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/TriggerSandbox/TriggerIncoming/` and `/TriggerLogs/` are created.
* **Workflows Status:** The flow `Trigger_Conditions_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Settings Compilation
* **Description:** Verify that the trigger contains the endsWith WDL filter expression inside settings.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `Trigger_Conditions_Sandbox` in edit mode.
  2. Click the three dots (`...`) on the OneDrive trigger card -> **Settings**.
  3. Verify the **Trigger Conditions** parameters.
* **Expected Result:** The list contains: `@endsWith(triggerOutputs()?['body/Name'], '.csv')`.

---

#### Test Case 2: Trigger Bypass (Invalid Event Filter)
* **Description:** Verify that uploading a non-CSV document does not trigger a flow run.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/TriggerSandbox/TriggerIncoming/`.
  2. Upload a spreadsheet file named `sales.xlsx` *(Note: does not match .csv)*.
  3. Wait 2-3 minutes.
  4. Return to the portal details page. Inspect the **Run history** table.
* **Expected Result:** No runs are logged. The history remains empty, and no files exist in `/TriggerLogs/`.

---

#### Test Case 3: Trigger Execution (Valid Event Filter)
* **Description:** Verify that uploading a CSV document triggers a flow run.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/TriggerSandbox/TriggerIncoming/`.
  2. Upload a text file named `contacts.csv` *(Note: matches .csv extension)*.
  3. Return to the portal details page.
  4. Wait for the list to update.
* **Expected Result:** A new run appears in the list with a status of **Succeeded**.

---

#### Test Case 4: Output Log Generation
* **Description:** Verify that the copy output file writes correctly when the filter condition matches.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/TriggerSandbox/TriggerLogs/`.
  2. Open the newly created log receipt file.
  3. Verify the text contents.
* **Expected Result:** The file contains the text line: `Trigger Condition Passed. File created: contacts.csv.`
 Richmond, USA
