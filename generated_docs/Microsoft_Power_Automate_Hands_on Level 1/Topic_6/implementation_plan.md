# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 6: Conditions & Branching (Step-by-Step Guide)

This step-by-step guide walks you through building an automated ticket routing pipeline using **Switch** and **Condition** actions. You will implement a workflow that routes inquiries to different directories based on department categories, and nests secondary conditions to flag high-value billing entries.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create the folders that will represent your department queues.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `Routing`.
4. Open `Routing` and create four subfolders:
   * `Premium` (high-value billing invoices)
   * `Standard` (standard billing invoices)
   * `Support` (support tickets)
   * `Errors` (unclassified entries)
5. Verify the paths exist.

---

### Step 2: Create a Mock Forms Trigger (Instant Flow with Inputs)

For ease of testing without paid Form integrations, we will build an Instant Flow that prompts the user to enter parameters manually, representing a ticket submission.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Ticket_Routing_Pipeline`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. Click the trigger card **Manually trigger a flow** on the canvas.
6. Click **+ Add an input** -> select **Text**.
   * Label: `Department` (e.g. Type `Billing` or `Support` or `HR`)
7. Click **+ Add an input** -> select **Number**.
   * Label: `Amount` (e.g. Type `1200` or `350`)

---

### Step 3: Implement the Switch Action (Department Routing)

Add a Switch card to evaluate the Department parameter.

1. Click **Add an action** below the trigger.
2. Search and select: **Switch - Control** (built-in action).
3. **Configure the Switch Key:**
   * **On:** Click the box -> select the **Department** token from the trigger dynamic content.
4. **Create Case 1 (Billing):**
   * Inside the first case box (labeled **Case**), locate the **Equals** text box.
   * Type: `Billing` (ensure capital B, matching case exactly).
5. **Create Case 2 (Support):**
   * Click the **+** (plus icon) between the Case 1 box and the Default box to add a new case card.
   * Inside the second case box (labeled **Case 2**), locate the **Equals** box.
   * Type: `Support` (matching case exactly).

---

### Step 4: Implement Nested Conditions inside the Switch

Nest a Condition inside the Billing branch to check invoice amounts.

1. Locate the **Billing case card** (Case 1). Click **Add an action** inside the Billing container.
2. Search and select: **Condition - Control** (built-in action).
3. **Configure the Nested Condition:**
   * **Choose a value (Left):** Select the **Amount** token from the trigger dynamic content.
   * **Operator (Center):** Select **is greater than**.
   * **Choose a value (Right):** Type `1000`.
4. **Configure the True Branch (Yes):**
   * Click **Add an action** inside the **If yes** container.
   * Search and select: **Create file - OneDrive for Business**. Rename this action to `LogPremiumBilling`. Set parameters:
     * **Folder Path:** Select `/PowerAutomateWork/Routing/Premium`.
     * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter the expression:
       `concat('premium_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
       Click **Add**.
     * **File Content:** Type: `Premium Invoicing: An invoice for $[Amount] requires priority processing.` (Replace `[Amount]` with the trigger token).
5. **Configure the False Branch (No):**
   * Click **Add an action** inside the **If no** container.
   * Search and select: **Create file - OneDrive for Business**. Rename this action to `LogStandardBilling`. Set parameters:
     * **Folder Path:** Select `/PowerAutomateWork/Routing/Standard`.
     * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter:
       `concat('standard_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
       Click **Add**.
     * **File Content:** Type: `Standard Invoicing: Invoice amount is $[Amount].`

---

### Step 5: Implement Support and Default Fallback Actions

Add logging steps for Support tickets and unclassified departments.

1. Locate the **Support case card** (Case 2). Click **Add an action** inside the Support container.
2. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Routing/Support`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter:
     `concat('support_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Type: `Support Ticket: Customer requires help. Department logged: Support.`
3. Locate the **Default card** (far-right container inside the Switch). Click **Add an action** inside Default.
4. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Routing/Errors`.
   * **File Name:** Click the field -> select the **Expression (fx)** tab -> enter:
     `concat('error_', utcNow('yyyyMMdd-HHmmss'), '.txt')`
     Click **Add**.
   * **File Content:** Type: `Unclassified Department Alert: User entered department "[Department]" with amount $[Amount].`
5. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify the Branching Logic

Perform three test runs to verify that each branch routes correctly.

1. **Test Case 1: Premium Billing (> 1000)**
   * Open the flow details page -> click **Run** (or Test -> Manually).
   * Enter inputs:
     * **Department:** `Billing`
     * **Amount:** `1500`
   * Click **Run flow** -> **Done**.
   * Open the run trace. Confirm the `Switch` routed to the `Billing` case, the `Condition` evaluated to `True` (Yes), and `LogPremiumBilling` executed.
   * Verify OneDrive `/PowerAutomateWork/Routing/Premium/` contains the log.

2. **Test Case 2: Support Ticket Routing**
   * Run the flow again. Enter inputs:
     * **Department:** `Support`
     * **Amount:** `0`
   * Click **Run flow** -> **Done**.
   * Open the run trace. Confirm the flow routed directly to the `Support` case, and the Support log file was successfully written to `/PowerAutomateWork/Routing/Support/`.

3. **Test Case 3: Default Fallback Routing**
   * Run the flow again. Enter inputs:
     * **Department:** `HR` (or any value other than Billing or Support)
     * **Amount:** `50`
   * Click **Run flow** -> **Done**.
   * Open the run trace. Confirm the Switch bypassed Billing and Support, executing the actions inside the **Default** container.
   * Verify `/PowerAutomateWork/Routing/Errors/` contains the error file.

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Switch case fails to match values** | Case-sensitive comparison check. | Confirm that inputs matched spelling and casing exactly (e.g. 'Billing' matches Case 1, 'billing' will fall back to Default). |
| **Condition card throws null evaluation error** | Checking empty amounts. | Use the coalesce expression coalesce(triggerBody()?['Amount'], 0) to default null parameters to 0. |
