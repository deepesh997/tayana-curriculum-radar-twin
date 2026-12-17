# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 3: Actions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 3 - Actions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/ActionsIncoming/`, `/PowerAutomateWork/ActionsProcessed/`, and `/PowerAutomateWork/ActionsErrors/` are created.
* **Workflows Status:** The flow `Action_Configuration_Sandbox` is turned **On**.
* **Mock State:** **Static Result** is enabled on the `Get file content` card.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Static Mock Output Verification
* **Description:** Verify that the `Get file content` card returns the mock text payload instead of the actual file data.
* **Test Steps:**
  1. Go to OneDrive and upload a text file named `real_sales.txt` to `/PowerAutomateWork/ActionsIncoming/`.
  2. Inside `real_sales.txt`, write: `Real Invoices: $15,000`.
  3. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open the run history for `Action_Configuration_Sandbox`.
  4. Wait for the flow to execute successfully. Click the latest run.
  5. Expand the **Get file content** card.
* **Expected Result:** The Outputs body displays the mock text:
  `Mocked Data: This is a static test file payload returned by the Power Automate sandbox engine.`
  The actual file content (`Real Invoices: $15,000`) is bypassed.

---

#### Test Case 2: Secure Inputs/Outputs Audit
* **Description:** Verify that sensitive parameters are scrambled in run history logs.
* **Test Steps:**
  1. In the execution trace of the successful run, scroll down to the **SecureSecretKey** card.
  2. Click on the card to expand it.
  3. Inspect the inputs and outputs text areas.
* **Expected Result:** The parameters are replaced by a padlock symbol and the message:
  `Content not shown due to security policies.`
  No clear-text password `AdminPassword123!` is visible.

---

#### Test Case 3: Success Routing Verification (Run After Success)
* **Description:** Verify that when file creations succeed, the error log card is skipped.
* **Test Steps:**
  1. Inspect the successful execution trace from Test Case 1.
  2. Scroll down to the `LogErrorFile` card.
  3. Verify the status of the card.
* **Expected Result:** The status of `LogErrorFile` shows **Skipped** (gray arrow icon). The folder `/PowerAutomateWork/ActionsErrors/` contains no files.

---

#### Test Case 4: Failure Routing Verification (Run After Failure)
* **Description:** Verify that when file copy fails, the error handler branch runs successfully.
* **Test Steps:**
  1. Open `Action_Configuration_Sandbox` in edit mode.
  2. Click the `CopyFileToProcessed` card.
  3. Change the folder path parameter to a non-existent location (e.g. `/NonExistentPath/`).
  4. Save the flow and click **Test** -> select **Automatically** -> **With a recently used trigger** -> click **Test**.
  5. Wait for the execution to finish. Open the run trace.
* **Expected Result:** The `CopyFileToProcessed` card shows a red cross icon (**Failed**). The flow execution continues. The `LogErrorFile` card shows a green checkmark (**Succeeded**). Verify OneDrive `/PowerAutomateWork/ActionsErrors/` contains a new error file.
