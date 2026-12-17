# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 20: Scopes

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 20 - Scopes |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/ScopesLogs/` is created and empty.
* **Workflows Status:** The flow `Scopes_Organization_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Flow Organization and Scope Nesting
* **Description:** Verify that all flow actions reside inside the defined Scopes, and confirm there are no un-scoped top-level operations.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `Scopes_Organization_Sandbox` in edit mode.
  2. Inspect the designer tree.
* **Expected Result:** The flow layout displays three top-level Scope blocks: `Scope_Initialize`, `Scope_Process`, and `Scope_Archive`. No variables or compose cards reside outside these three blocks.

---

#### Test Case 2: Execution Status Propagation (Success Path)
* **Description:** Verify that when all actions inside a scope succeed, the parent scope displays a green checkmark.
* **Test Steps:**
  1. Trigger a manual run of `Scopes_Organization_Sandbox`.
  2. Wait for completion and open the execution trace.
* **Expected Result:**
  * All three scopes (`Scope_Initialize`, `Scope_Process`, and `Scope_Archive`) display a green checkmark.
  * Expanding the cards reveals that every nested action has a green checkmark.

---

#### Test Case 3: Output File and Email Delivery Validation
* **Description:** Verify that the file writes successfully and email notification dispatches inside the Archive scope.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/ScopesLogs/`.
  2. Locate and open the file `receipt.txt`.
  3. Go to your Outlook inbox and locate the "Scopes Pipeline Complete" email.
* **Expected Result:**
  * The text file contains the correct text line: `Audit processed successfully under Admin: <your email>. Threshold check passed.`
  * The email is received.

---

#### Test Case 4: Failure Status Propagation (Failure Path)
* **Description:** Verify that if an action inside a scope fails, the parent scope propagates the failure (displays a red cross).
* **Test Steps:**
  1. Open the flow in edit mode.
  2. Inside `Scope_Process`, open the second Compose card (Threshold check logic).
  3. Change the expression to reference a non-existent variable: `variables('Invalid_Var')` *(Note: this expression will trigger a compiler/runtime failure)*.
  4. Save the flow and run it.
  5. Open the run trace.
* **Expected Result:** The parent `Scope_Process` container is highlighted in red with a failed status, confirming that child errors propagate to parent scopes.
  *Remember to restore the value back to variables('SLA_Threshold') and save.*
 Richmond, USA
