# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 5: Expressions & Functions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 5 - Expressions & Functions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/ExpressionsIncoming/` is created.
* **Workflows Status:** The flow `Expression_Pipeline_Sandbox` is turned **On**.
* **OAuth Connections:** OneDrive connections are verified.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Safety & Null Guards Verification
* **Description:** Verify that the `empty()`, `length()`, and `coalesce()` actions execute correctly on standard payloads and handle nulls gracefully.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/ExpressionsIncoming/`.
  2. Upload an empty text file named `test_sheet.txt`. Do not write any characters inside.
  3. Wait 60 seconds for the flow to trigger.
  4. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open the latest run for `Expression_Pipeline_Sandbox`.
  5. Expand the **SafetyCheck** card in the execution trace.
* **Expected Result:** The `SafetyCheck` card output displays:
  `File Empty: true`
  `Character Count: 0`
  `File Author: Anonymous` *(coalesce successfully defaulted null to Anonymous)*

---

#### Test Case 2: String Formatting Validation (replace, split, join, concat)
* **Description:** Verify that csv rows are parsed, separated, and re-delimited correctly using string expressions.
* **Test Steps:**
  1. Upload a text file named `sales_report.txt` to `/PowerAutomateWork/ExpressionsIncoming/`.
  2. Inside the file, write: `invoice;200;approved;USA`.
  3. Wait 60 seconds. Open the run history and expand the **StringFormatting** card.
* **Expected Result:** The outputs display:
  `Sanitized Log: sales_report.txt` and verify the content output is `invoice - 200 - approved - USA`. This validates that semicolons were replaced, split into an array, and joined back with dashes.

---

#### Test Case 3: Date Arithmetic SLA Verification (formatDateTime, addDays)
* **Description:** Verify that the current date is reformatted and the SLA due date adds exactly 3 days.
* **Test Steps:**
  1. Inspect the same execution trace from Test Case 2.
  2. Expand the **DateCalculations** card.
  3. Check the calculated dates.
* **Expected Result:** The outputs display:
  * Current Date: Today's date formatted as `YYYY-MM-DD`.
  * SLA Deadline: A date exactly 3 calendar days in the future, formatted as `YYYY-MM-DD`.

---

#### Test Case 4: Complex Multi-Condition Priority Evaluation
* **Description:** Verify that the logical nested gates (`if`, `and`, `or`, `contains`, `equals`) correctly classify incoming files.
* **Test Steps:**
  1. **Upload Compliant File (Priority):** Upload a file named `urgent_requisition.txt` containing a text string exceeding 100 characters. Verify run trace shows **Priority**.
  2. **Upload Non-Compliant File Name (Standard):** Upload a file named `regular_requisition.txt` containing a text string exceeding 100 characters. Verify run trace shows **Standard** (does not contain `urgent` in filename).
  3. **Upload Non-Compliant File Length (Standard):** Upload a file named `urgent_short.txt` containing only 10 characters. Verify run trace shows **Standard** (contains `urgent`, but size is < 100 and author is not `Manager`).
* **Expected Result:** The outputs match the conditional classifications, confirming the logical operators evaluate accurately.
