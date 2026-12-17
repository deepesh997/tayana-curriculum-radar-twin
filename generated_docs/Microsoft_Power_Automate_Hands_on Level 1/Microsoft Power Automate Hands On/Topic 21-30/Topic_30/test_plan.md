# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 30: Best Practices & Design Patterns

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 30 - Best Practices & Design Patterns |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/EnvSandbox/Dev/` (or Prod) is created.
* **Workflows Status:** The flow `Production_Best_Practices_Sandbox` is turned **On** in your solution.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Naming Conventions Audit
* **Description:** Verify that all actions are renamed from their default names to custom verb-noun labels.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `EnterpriseInvoiceSolution` -> open `Production_Best_Practices_Sandbox` in edit mode.
  2. Inspect the action card headers on the canvas.
* **Expected Result:**
  * No cards display default names (e.g. `Compose`, `Create file`).
  * Cards display customized labels: `CalculateTransactionSLA` and `SaveInvoiceAuditLog`.

---

#### Test Case 2: Card Annotations Audit (Note comments)
* **Description:** Verify that cards contain custom notes documenting their logic.
* **Test Steps:**
  1. Inspect the flow in edit mode.
  2. Hover over the Note icon (or expand settings/details) on the trigger, `CalculateTransactionSLA`, and `SaveInvoiceAuditLog` cards.
* **Expected Result:** Custom description notes are visible directly on the card headers (e.g., `"Calculates the threshold limit in seconds..."`).

---

#### Test Case 3: Try-Catch Scope Boundary Check
* **Description:** Verify that data actions are wrapped in Try and Catch scopes and run after rules are set.
* **Test Steps:**
  1. Inspect the flow layout.
  2. Confirm the scopes `Try_Business_Logic` and `Catch_Error_Handler` exist.
  3. Verify the run after settings on Catch.
* **Expected Result:** The Catch container is configured to execute only if Try has failed or timed out.

---

#### Test Case 4: Flow Checker Validation Scan
* **Description:** Verify that the workflow checks return zero errors and warnings.
* **Test Steps:**
  1. Click the stethoscope icon (**Flow Checker**) in the designer toolbar.
  2. Inspect the diagnostic list.
* **Expected Result:** Both errors and warnings display count `0`.
 Richmond, USA
