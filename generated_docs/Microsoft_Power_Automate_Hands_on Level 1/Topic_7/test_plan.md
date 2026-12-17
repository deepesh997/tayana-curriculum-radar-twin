# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 7: Loops & Iteration

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 7 - Loops & Iteration |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/Loops/LoopsIncoming/` is created, and `/LoopsLogs/` is empty.
* **Status File:** File `/PowerAutomateWork/Loops/LoopsStatus.txt` is created with the content `Pending`.
* **Workflows Status:** The flow `Loop_Iteration_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Apply to each Concurrency Verification
* **Description:** Verify that multiple incoming files are processed in parallel when Concurrency Control is enabled.
* **Test Steps:**
  1. Go to OneDrive and upload 3 text files named `doc1.txt`, `doc2.txt`, and `doc3.txt` to `/PowerAutomateWork/Loops/LoopsIncoming/`.
  2. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open and trigger a manual test run of `Loop_Iteration_Sandbox`.
  3. Wait for execution to finish. Open the run history trace.
  4. Expand the **Apply to each** container. Inspect the execution times.
* **Expected Result:** The loop processing logs show that all three files were processed during the same execution minute. Go to OneDrive `/PowerAutomateWork/Loops/LoopsLogs/` and verify three processed files are written with unique names (including GUID tokens).

---

#### Test Case 2: Do Until Iteration Limit (Timeout Exit)
* **Description:** Verify that the Do Until loop exits successfully after reaching the maximum iteration count of 5 when status remains unchanged.
* **Test Steps:**
  1. Ensure OneDrive `/PowerAutomateWork/Loops/LoopsStatus.txt` contains the word `Pending`.
  2. Trigger `Loop_Iteration_Sandbox` manually.
  3. Inspect the run history dashboard. The flow run will show in-progress.
  4. Wait approximately 50-60 seconds for the run trace to complete.
  5. Expand the **Do until** loop card in the execution trace.
* **Expected Result:** The flow execution trace completes successfully. The header of the Do until container displays: `5 iterations executed`. This proves the loop exited on the iteration limit block, preventing an infinite loop.

---

#### Test Case 3: Do Until Condition Match (Success Exit)
* **Description:** Verify that the Do Until loop exits immediately when the monitored status changes to "Completed".
* **Test Steps:**
  1. Ensure OneDrive `/PowerAutomateWork/Loops/LoopsStatus.txt` contains `Pending`.
  2. Trigger a manual run of `Loop_Iteration_Sandbox`.
  3. While the flow is running in-progress, quickly open OneDrive in a new browser tab.
  4. Edit `/PowerAutomateWork/Loops/LoopsStatus.txt`, change the text to `Completed`, and save the file.
  5. Return to the run trace. Wait for the loop execution to finish.
* **Expected Result:** The loop stops and completes before reaching 5 iterations. The execution trace shows fewer than 5 loops executed, confirming it exited on the condition match.
 Richmond, USA
