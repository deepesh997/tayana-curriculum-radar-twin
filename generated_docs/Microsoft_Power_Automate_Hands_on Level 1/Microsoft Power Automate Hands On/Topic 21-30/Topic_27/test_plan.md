# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 27: Static Results

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 27 - Static Results |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/StaticLogs/` is created.
* **Workflows Status:** The flow `Static_Results_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Static Result Settings Compilation
* **Description:** Verify that the `MockFileMetadata` card compiles with Static Results enabled (On) and mock parameters are declared.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `Static_Results_Sandbox` in edit mode.
  2. Click the three dots (`...`) on `MockFileMetadata` -> **Static Result**.
  3. Verify the mock parameter values.
* **Expected Result:**
  * Toggle is **On**.
  * Status is **Succeeded**.
  * Name is `mock_invoice.pdf` and Size is `500000`.

---

#### Test Case 2: Outbound Bypass Verification (Bypassing OneDrive)
* **Description:** Verify that the action does not query OneDrive (does not fail even though the file `dummy_file_id` is missing).
* **Test Steps:**
  1. Trigger `Static_Results_Sandbox` manually.
  2. Wait for completion. Open the execution trace.
  3. Check the status of `MockFileMetadata`.
* **Expected Result:** The card completes successfully with a green checkmark and a **beaker icon**. The lack of a real file named `dummy_file_id` did not trigger a crash.

---

#### Test Case 3: Downstream Logic evaluation
* **Description:** Verify that the mocked Size output is successfully processed by the downstream condition card.
* **Test Steps:**
  1. Inspect the same run trace from Test Case 2.
  2. Expand the **Condition** card.
* **Expected Result:** The condition evaluates to `True` (Yes). The `Create file` action inside the Yes container has a green checkmark.

---

#### Test Case 4: Output File Validation in OneDrive
* **Description:** Verify the parsed mock properties write correctly to the final log file.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/StaticLogs/`.
  2. Open the file `mock_receipt.txt`.
  3. Verify the values.
* **Expected Result:** The file contains the correct text line:
  `Mock Execution Succeeded. File evaluated: mock_invoice.pdf. Size: 500000 bytes.`
 Richmond, USA
