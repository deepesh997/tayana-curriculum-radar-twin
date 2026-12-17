# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 30: Best Practices & Design Patterns (Step-by-Step Guide)

This step-by-step guide walks you through refining a workflow to meet enterprise **Best Practices & Design Patterns** in Power Automate. You will build a hands-on project to practice:
1. Renaming actions using clear verb-noun structures.
2. Documenting cards using Note comments.
3. Building a Scope-based Try-Catch structure.
4. Using the Flow Checker tool to diagnose errors and warnings.

---

### Step 1: Initialize the Production Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `EnterpriseInvoiceSolution`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Production_Best_Practices_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 2: Implement Try-Catch Scope Structure

Create your logical boundary zones using named Scopes.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Scope - Control**. Rename this card to: `Try_Business_Logic`.
3. Click **Add an action** below the Try scope container (in the main body).
4. Search and select: **Scope - Control**. Rename this card to: `Catch_Error_Handler`.
5. **Configure Run After for Catch:**
   * Click the three dots (`...`) on `Catch_Error_Handler` -> select **Configure Run After**.
   * Uncheck **is successful**. Check **has failed** and **has timed out**. Click **Done**.

---

### Step 3: Add and Rename Actions Inside Try Scope

Add core actions and rename them to use clean verb-noun patterns.

1. Click **Add an action** inside `Try_Business_Logic`.
2. Search and select: **Compose - Data Operations**.
3. **Rename the Compose Card:**
   * Click the three dots (`...`) on the Compose card header -> select **Rename**.
   * Type: `CalculateTransactionSLA`.
   * *Note: The name changes from "Compose" to "CalculateTransactionSLA" (Verb-Noun structure).*
   * **Inputs:** Type `500`.
4. Click **Add an action** inside `Try_Business_Logic` below the first card.
5. Search and select: **Create file - OneDrive for Business**.
6. **Rename the Create File Card:**
   * Click the three dots (`...`) on the card header -> select **Rename**.
   * Type: `SaveInvoiceAuditLog`.
   * Set parameters:
     * **Folder Path:** Select the `tr_TargetFolder` Environment Variable token.
     * **File Name:** `production_receipt.txt` (overwrite is enabled).
     * **File Content:** Type: `Audit success. SLA: [Select output token from CalculateTransactionSLA].`

---

### Step 4: Add Annotations (Note Comments)

Document your cards directly in the designer.

1. Click the three dots (`...`) on the trigger card **Manually trigger a flow** -> select **Add a note**.
   * Type: `Trigger manually by release operators to test audit receipts.`
2. Click the three dots (`...`) on the `CalculateTransactionSLA` card -> select **Add a note**.
   * Type: `Calculates the threshold limit in seconds for SLA targets.`
3. Click the three dots (`...`) on the `SaveInvoiceAuditLog` card -> select **Add a note**.
   * Type: `Saves the compiled audit details to OneDrive folder mapped in Environment Variables.`
4. Click **Save** in the top-right toolbar.

---

### Step 5: Run Flow Checker and Diagnose Warnings

Verify that your flow passes all compiler checks.

1. In the top-right toolbar of the designer, locate the stethoscope icon labeled **Flow Checker**.
2. Click the icon to open the diagnostic panel.
3. Review the results:
   * **Errors:** Displays `0` (indicating no missing inputs or invalid expressions).
   * **Warnings:** Displays `0` (indicating no loop throttling risks or missing timeout settings).
4. *Test Flow Checker Warnings:*
   * To see a warning: Click the three dots on `SaveInvoiceAuditLog` -> settings -> turn **Secure Inputs** to ON but leave **Secure Outputs** OFF in preceding steps. Open Flow Checker. The tool will flag a warning recommending you secure matching output streams to prevent leaks.
   * Restore settings and save.
5. Click **Test** -> trigger manually -> click **Run flow** -> **Done**.
6. Confirm the flow executed successfully. Go to OneDrive `/PowerAutomateWork/EnvSandbox/Dev/` (or Prod) and verify `production_receipt.txt` exists.
   *This confirms your flow complies with all enterprise naming, documentation, error-handling, and validation standards.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Downstream tokens return syntax error** | Cards renamed after referencing. | Always rename action cards before mapping their output tokens to downstream variables. |
