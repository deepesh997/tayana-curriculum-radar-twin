# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 16: Concurrency Control

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 16 - Concurrency Control |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/Concurrency/ParallelLogs/` is created and empty.
* **Workflows Status:** The flow `Concurrency_Control_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Concurrency Settings Compilation
* **Description:** Verify that Concurrency Control is turned On with a degree of parallelism set to 10 in settings.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox`.
  2. Open the flow `Concurrency_Control_Sandbox` in edit mode.
  3. Click the three dots (`...`) on the `Apply to each` loop card -> **Settings**.
  4. Verify the toggle state and slider position.
* **Expected Result:** Concurrency Control toggle is **On** and Degree of Parallelism displays **10**.

---

#### Test Case 2: Parallel execution Verification
* **Description:** Verify that all 10 files are generated in parallel without sequential delays.
* **Test Steps:**
  1. Trigger `Concurrency_Control_Sandbox` manually.
  2. Wait for execution to finish. Open the run trace.
  3. Expand the `Apply to each` container. Inspect the execution durations of individual actions.
* **Expected Result:** The overall duration of the Apply to each action is under 2-3 seconds, which is the time of a single iteration. This confirms parallel execution.

---

#### Test Case 3: Unique Logging Outputs (Guid Check)
* **Description:** Verify that 10 unique files are written and that no file names conflict.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/Concurrency/ParallelLogs/`.
  2. Inspect the contents and count of files.
* **Expected Result:** There are exactly 10 text files. Each filename starts with `log_`, followed by the product ID (e.g. 101 to 110), and terminates with a random UUID string (e.g. `log_101_8acbb78...txt`).

---

#### Test Case 4: Thread Safety Verification (No variable writes)
* **Description:** Verify that the loop logic is thread-safe and does not modify global variable states.
* **Test Steps:**
  1. Open `Concurrency_Control_Sandbox` in edit mode.
  2. Review all action cards nested inside the `Apply to each` loop container.
* **Expected Result:** No `Set variable`, `Increment variable`, or `Append to variable` actions reside inside the parallel loop. This confirms compliance with thread-safety requirements.
 Richmond, USA
