# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 22: Environment Variables (Step-by-Step Guide)

This step-by-step guide walks you through building parameterized workflows utilizing **Environment Variables** inside solutions. You will build a hands-on project to practice:
1. Creating environment variable schemas inside a solution.
2. Referencing environment variables dynamically inside cloud flows.
3. Overriding variable values (Default vs Current values) to alter flow targets.

---

### Step 1: Pre-Create the Directories in OneDrive

Create folders representing your Dev and Prod destinations.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `EnvSandbox`.
4. Open `EnvSandbox` and create two subfolders:
   * `Dev` (Development target folder)
   * `Prod` (Production target folder)
5. Verify folder structures exist.

---

### Step 2: Create Environment Variable in the Solution

Declare the config variable inside your Solution.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `EnterpriseInvoiceSolution`.
3. Click **+ New** -> **More** -> **Environment variable**.
4. In the side panel, configure parameters:
   * **Display name:** `tr_TargetFolder`
   * **Name:** `tr_TargetFolder` (generates automatically)
   * **Description:** Folder destination path config.
   * **Data Type:** Select **Text**.
   * **Default Value:** Type: `/PowerAutomateWork/EnvSandbox/Dev`
   * **Current Value:** Click **+ New value** -> Type: `/PowerAutomateWork/EnvSandbox/Prod`
5. Click **Save**.
6. Verify `tr_TargetFolder` appears in the solution components list.

---

### Step 3: Reference Environment Variable inside the Flow

Modify your flow to consume the environment variable token.

1. Inside `EnterpriseInvoiceSolution`, click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
2. Configure parameters:
   * **Flow name:** `Parameterized_Deployment_Flow`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
3. **Add Action with Variable Token:**
   * Click **+** -> **Add an action** below the trigger.
   * Search and select: **Create file - OneDrive for Business**. Rename this card to `WriteParameterizedFile`. Set parameters:
     * **Folder Path:** Click the box -> look at the **Dynamic Content** panel. Scroll down and locate the **Environment Variables** header. Select **tr_TargetFolder**.
       *(The editor resolves this token dynamically at runtime)*.
     * **File Name:** `receipt.txt` (overwrite is enabled).
     * **File Content:** Type: `Parameterized Deployment Success. Resolved folder path source: [Select tr_TargetFolder variable token].`
4. Click **Save** in the top-right toolbar. Return to the solution page.

---

### Step 4: Test Case 1 - Override Path Execution (Current Value)

Verify that the workflow evaluates the `Current Value` override first.

1. Open `Parameterized_Deployment_Flow` details -> click **Run** (or Test -> Manually).
2. Click **Run flow** -> **Done**.
3. Open the run history trace.
4. Click on `WriteParameterizedFile` card. Inspect inputs.
5. Confirm the Folder Path evaluates to: `/PowerAutomateWork/EnvSandbox/Prod` (matching the current value parameter).
6. Go to OneDrive `/PowerAutomateWork/EnvSandbox/Prod/` and verify `receipt.txt` was written.

---

### Step 5: Test Case 2 - Fallback Path Execution (Default Value)

Verify that deleting the Current Value forces the workflow to fallback to the `Default Value`.

1. Go back to the solution component list.
2. Select the `tr_TargetFolder` Environment Variable card -> click **Edit**.
3. In the editing panel, click the three dots (`...`) next to the **Current Value** text field -> select **Remove from this environment**.
4. Click **Save**. *(Now, the variable has only the Default Value set to /Dev/)*.
5. Return to solutions -> open and run `Parameterized_Deployment_Flow` again.
6. Open the run history trace.
7. Click `WriteParameterizedFile` card. Inspect inputs.
8. Confirm the Folder Path now evaluates to: `/PowerAutomateWork/EnvSandbox/Dev`.
9. Go to OneDrive `/PowerAutomateWork/EnvSandbox/Dev/` and verify `receipt.txt` was written.
   *This confirms that your flows adjust their configurations dynamically based on solution variables without changing any code.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Fallback value path fails to run** | Current Value override active. | Ensure you click 'Remove from this environment' under the Current Value settings of the environment variable. |
