# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 21: Solutions (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Solutions** and Application Lifecycle Management (ALM) in Power Automate. You will build a hands-on project to practice:
1. Creating a Solution container and customizing the Publisher.
2. Grouping assets (flows, configurations) inside the solution.
3. Exporting the solution as Managed and Unmanaged packages.
4. Tracing deployment dependencies.

---

### Step 1: Create a Custom Publisher

Before creating a Solution, define a Publisher to prevent naming collisions.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** in the left navigation sidebar.
3. Click the **Publishers** tab in the top navigation menu -> click **+ New publisher**.
4. Configure parameters:
   * **Display name:** `Trainee Publisher`
   * **Name:** `trainee_publisher`
   * **Prefix:** `tr` *(This prefix will prepend all custom schema assets, e.g. tr_envvar)*.
   * **Choice value prefix:** `10000`
5. Click **Save**.

---

### Step 2: Create a New Solution

Create a new container to bundle your assets.

1. Navigate to the **Solutions** list -> click **+ New solution**.
2. Configure parameters:
   * **Display name:** `EnterpriseInvoiceSolution`
   * **Name:** `EnterpriseInvoiceSolution` (generates automatically)
   * **Publisher:** Select **Trainee Publisher** from the dropdown.
   * **Version:** `1.0.0.0`
3. Click **Create**.
4. Confirm the solution appears in the list. Click to open it.

---

### Step 3: Add Assets to the Solution

Create a cloud flow and variables inside your solution container.

1. Inside `EnterpriseInvoiceSolution`, click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
2. Configure parameters:
   * **Flow name:** `Solution_Audit_Flow`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
3. **Add simple actions:**
   * Click **+** -> **Add an action** below the trigger.
   * Search and select: **Compose - Data Operations**.
     * **Inputs:** Type: `ALM solution test.`
4. Click **Save** in the top-right toolbar. Return to the solution page using the back arrow.
5. In the left panel of the solution page, click **All**.
6. Verify that your solution now bundles:
   * **Cloud flow:** `Solution_Audit_Flow`
   * **Connection References:** (If you added external connector cards, their connection references would display here).

---

### Step 4: Export as an Unmanaged Solution

Export the solution for backup and continued development.

1. Open your `EnterpriseInvoiceSolution` page.
2. Click the **Export solution** button in the top toolbar.
3. In the sidebar panel that loads:
   * **Version:** Verify it reads `1.0.0.0` (or increments automatically to `1.0.0.1`).
   * Click **Next**.
4. **Select Export Option:**
   * Select **Unmanaged** *(This allows developers in the target environment to edit the assets)*.
   * Click **Export**.
5. The system will compile the solution in the background. Once completed, click the **Download** button to save the zip file (e.g. `EnterpriseInvoiceSolution_1_0_0_0_Unmanaged.zip`) to your local machine.

---

### Step 5: Export as a Managed Solution

Export the solution for deployment to production.

1. Click **Export solution** again in the top toolbar.
2. In the sidebar panel:
   * Click **Next**.
3. **Select Export Option:**
   * Select **Managed** *(This locks all assets in the target environment, preventing edits)*.
   * Click **Export**.
4. Once compiling completes, click **Download** to save the managed zip file: `EnterpriseInvoiceSolution_1_0_0_0_Managed.zip`.

---

### Step 6: Verify Deployment and managed Locks

To verify managed security locks:
1. *Note: Under normal circumstances, you would import this zip file into a separate Testing or Production environment. For this lab, we can simulate import within the developer environment.*
2. Navigate to the **Solutions** list -> click **Import solution**.
3. Click **Browse** and select `EnterpriseInvoiceSolution_1_0_0_0_Managed.zip`.
4. Click **Next** -> click **Import**.
5. Once imported, open the imported managed solution.
6. Open `Solution_Audit_Flow` inside the managed solution.
7. Confirm that the **Edit** button is disabled, and the designer displays a warning banner: *"This flow is part of a managed solution and cannot be edited directly."*
   *This confirms your release packages transport and secure your workflow logic successfully.*
 Richmond, USA

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Export fails with missing dependencies** | Custom assets missing from solution. | Select solutions, click Add existing -> Environment variables/Connection references to bundle them. |
