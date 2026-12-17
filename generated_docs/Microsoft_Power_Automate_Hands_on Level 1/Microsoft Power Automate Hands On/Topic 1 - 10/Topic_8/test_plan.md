# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 8: Variables & Data Handling

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 8 - Variables & Data Handling |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/Variables/VariablesIncoming/` is created, and `/VariablesLogs/` is empty.
* **Workflows Status:** The flow `Variable_Calculation_Sandbox` is turned **On**.
* **OAuth Connections:** OneDrive connections are verified.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Numeric Counter Increment Verification
* **Description:** Verify that the integer variable `ProcessedCount` increments by exactly 1 for each file in the folder.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/Variables/VariablesIncoming/`.
  2. Upload 3 text files named `docA.txt`, `docB.txt`, and `docC.txt`.
  3. Go to Solutions -> `FlowFundamentalsSandbox` -> open and trigger a manual test run of `Variable_Calculation_Sandbox`.
  4. Wait for execution to finish. Open the run history trace.
  5. Expand the **Apply to each** container and review the increment variable step.
* **Expected Result:** The `ProcessedCount` variable has a final output of `3`.

---

#### Test Case 2: Array Accumulation Verification (Append to Array)
* **Description:** Verify that the `FileListArray` correctly appends and compiles the filenames.
* **Test Steps:**
  1. Inspect the same execution trace from Test Case 1.
  2. Open the **Create file** card at the bottom of the trace.
  3. Locate the `List of Files:` section inside the **File Content** inputs box.
* **Expected Result:** The array displays 3 elements containing the exact filenames:
  ```json
  [
    "docA.txt",
    "docB.txt",
    "docC.txt"
  ]
  ```

---

#### Test Case 3: String Log Concatenation Verification (Append to String)
* **Description:** Verify that the `SummaryLogString` successfully appends text lines with dynamic index numbers.
* **Test Steps:**
  1. Inspect the same execution trace from Test Case 1.
  2. Open the **Create file** card in the trace.
  3. Locate the `Audit Run Log:` section inside the **File Content** inputs box.
* **Expected Result:** The string displays a formatted log block matching:
  ```text
  Processing Summary Log: 
  Processed File: docA.txt (Index: 1) 
  Processed File: docB.txt (Index: 2) 
  Processed File: docC.txt (Index: 3) 
  ```

---

#### Test Case 4: Root Scope Initialization Enforcement (Flow Checker Validation)
* **Description:** Verify that the platform blocks attempt to initialize variables inside loop scopes.
* **Test Steps:**
  1. Open `Variable_Calculation_Sandbox` in edit mode.
  2. Attempt to drag the `Initialize variable: ProcessedCount` action card inside the `Apply to each` container box.
  3. If visual dragging is blocked, add a new **Initialize variable** card inside the loop.
  4. Look at the flow checker alert at the top toolbar (represented by a stethoscope icon).
* **Expected Result:** The flow checker registers a critical validation error: `Variables can only be initialized at the root level.` The flow designer prevents saving until the card is moved back to the root level.
