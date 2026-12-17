# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 19: Child Flows

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 19 - Child Flows |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Solution Bundle:** Both `Master_Parent_Pipeline` and `Sub_Utility_Logger` exist in solution `FlowFundamentalsSandbox`.
* **Run-Only Users:** Settings for `Sub_Utility_Logger` are edited to "Use this connection" for OneDrive.
* **Target Directories:** OneDrive folder `/PowerAutomateWork/ChildLogs/` is created.
* **Workflows Status:** Both flows are turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Child Flow Input Parameters Verification
* **Description:** Verify that the child flow successfully receives inputs passed from the parent and writes them.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox`.
  2. Open and trigger a manual test run of `Master_Parent_Pipeline`.
  3. Wait for execution to finish. Open the parent run history trace.
  4. Go to OneDrive and locate the file `/PowerAutomateWork/ChildLogs/receipt.txt`.
* **Expected Result:** The file contains the correct text line:
  `Child log entry. Subject: Audit call from Master Parent, Message: Dynamic payload string passed at runtime.`

---

#### Test Case 2: Parent-Child Sync Handshake (Return Payload)
* **Description:** Verify that the child returns `"ResultStatus": "Success"` and the parent condition evaluates it correctly.
* **Test Steps:**
  1. Open the parent execution trace from Test Case 1.
  2. Expand the **Run a Child Flow** card. Inspect the output response.
  3. Expand the **Condition** card.
* **Expected Result:**
  * Output: Displays response body containing `ResultStatus: Success`.
  * Condition: Highlights the **Yes** container as active.

---

#### Test Case 3: Run-Only User Configuration Audit
* **Description:** Verify that the child flow run-only settings are modified to prevent delegation crashes.
* **Test Steps:**
  1. Open the `Sub_Utility_Logger` details page in solutions.
  2. Inspect the **Run-only users** section.
* **Expected Result:** The Connection state indicates **Use this connection (<user email>)** for OneDrive, rather than "Provided by run-only user".

---

#### Test Case 4: Synchronous Wait Verification
* **Description:** Verify that the parent flow pauses while the child is executing, resuming only after receiving the response.
* **Test Steps:**
  1. Open the parent run history trace.
  2. Review the execution times of the trigger, Run Child card, and Condition card.
* **Expected Result:** The duration of the Run Child card represents the total execution time of the child flow. Downstream parent actions have start timestamps that occur strictly after the child flow completes.
 Richmond, USA
