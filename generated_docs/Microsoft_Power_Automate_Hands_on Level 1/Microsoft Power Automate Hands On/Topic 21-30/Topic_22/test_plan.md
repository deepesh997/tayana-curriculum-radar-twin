# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 22: Environment Variables

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 22 - Environment Variables |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/EnvSandbox/Dev/` and `/EnvSandbox/Prod/` are created and empty.
* **Workflows Status:** The flow `Parameterized_Deployment_Flow` is turned **On** in your solution dashboard.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Variable Value Overrides Verification (Current Value Path)
* **Description:** Verify that the workflow writes file outputs to the `/Prod/` folder when a Current Value override is active.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `EnterpriseInvoiceSolution`.
  2. Locate `tr_TargetFolder` and edit it. Verify Current Value is set to `/PowerAutomateWork/EnvSandbox/Prod`.
  3. Open `Parameterized_Deployment_Flow` and trigger a manual test run.
  4. Expand the run trace. Click on the `WriteParameterizedFile` card.
* **Expected Result:** The Inputs folder path evaluates dynamically to `/PowerAutomateWork/EnvSandbox/Prod`. Open OneDrive `/EnvSandbox/Prod/` and verify `receipt.txt` is written.

---

#### Test Case 2: Variable Value Fallback Verification (Default Value Path)
* **Description:** Verify that removing the Current Value override successfully redirects the flow to use the Default Value path (`/Dev/`).
* **Test Steps:**
  1. Go back to the solution component list. Edit `tr_TargetFolder`.
  2. Click **Remove from this environment** next to Current Value. Save the variable.
  3. Rerun `Parameterized_Deployment_Flow` manually.
  4. Open the run trace and inspect the inputs of the file creation card.
* **Expected Result:** The Inputs folder path evaluates dynamically to `/PowerAutomateWork/EnvSandbox/Dev`. Open OneDrive `/EnvSandbox/Dev/` and verify `receipt.txt` is written.

---

#### Test Case 3: Flow Parameter Token reference Check
* **Description:** Verify that the flow contains a token reference to the solution variable instead of hardcoded text.
* **Test Steps:**
  1. Open `Parameterized_Deployment_Flow` in edit mode.
  2. Hover over the **Folder Path** parameter box inside `WriteParameterizedFile` action.
* **Expected Result:** The parameter field displays the custom green variable tag: `tr_TargetFolder`.

---

#### Test Case 4: Data Validation checks
* **Description:** Verify that the platform rejects saving values that violate schema configurations.
* **Test Steps:**
  1. Edit `tr_TargetFolder` in the solution manager.
  2. Attempt to input raw JSON objects inside the text box value fields.
  3. Save the variable.
* **Expected Result:** The validator compiles and saves the value as standard text strings, validating that the type remains string.
 Richmond, USA
