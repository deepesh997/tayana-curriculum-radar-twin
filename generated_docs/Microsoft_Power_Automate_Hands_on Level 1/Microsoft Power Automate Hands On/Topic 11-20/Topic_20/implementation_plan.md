# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 20: Scopes (Step-by-Step Guide)

This step-by-step guide walks you through building an organized workflow utilizing **Scopes** in Power Automate. You will build a hands-on project to practice:
1. Designing a flow structured entirely inside Scope containers.
2. Nesting variables, data calculations, and file integrations inside named blocks.
3. Troubleshooting sub-step failures using parent status indicators.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for scope logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `ScopesLogs`.
4. Verify the folder exists.

---

### Step 2: Initialize the Scopes Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Scopes_Organization_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Implement Scope_Initialize Block

Add the first Scope block to group setup variables.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Scope - Control** (built-in action). Rename this card to: `Scope_Initialize`.
3. **Add setup actions inside Scope_Initialize:**
   * Click **Add an action** inside the `Scope_Initialize` container box.
   * Search and select: **Initialize variable - Variables**. Set parameters:
     * **Name:** `AdminEmail`
     * **Type:** `String`
     * **Value:** Type your own email address.
   * Click **Add an action** inside the scope container below the variable card.
   * Search and select: **Initialize variable - Variables**. Set parameters:
     * **Name:** `SLA_Threshold`
     * **Type:** `Integer`
     * **Value:** `500`

---

### Step 4: Implement Scope_Process Block

Add the second Scope block to group data calculations.

1. Click **Add an action** below `Scope_Initialize` (outside the container, in the main flow body).
2. Search and select: **Scope - Control**. Rename this card to: `Scope_Process`.
3. **Add processing actions inside Scope_Process:**
   * Click **Add an action** inside the `Scope_Process` container box.
   * Search and select: **Compose - Data Operations**.
     * **Inputs:** Type: `Processing transaction payload parameters...`
   * Click **Add an action** inside the scope container below the Compose card.
   * Search and select: **Compose - Data Operations**.
     * **Inputs:** Click -> select **Expression (fx)** tab -> enter the expression:
       `concat('Threshold alert logic: SLA Limit is set to ', variables('SLA_Threshold'))`
       Click **Add**.

---

### Step 5: Implement Scope_Archive Block

Add the third Scope block to group output and storage integrations.

1. Click **Add an action** below `Scope_Process` (outside the container).
2. Search and select: **Scope - Control**. Rename this card to: `Scope_Archive`.
3. **Add output actions inside Scope_Archive:**
   * Click **Add an action** inside the `Scope_Archive` container box.
   * Search and select: **Create file - OneDrive for Business**. Set parameters:
     * **Folder Path:** Select `/PowerAutomateWork/ScopesLogs`.
     * **File Name:** `receipt.txt` (overwrite is enabled).
     * **File Content:** Type: `Audit processed successfully under Admin: [Select AdminEmail token]. Threshold check passed.`
   * Click **Add an action** inside the scope container below the Create file card.
   * Search and select: **Send an email (V2) - Office 365 Outlook** (or **Outlook.com**). Set parameters:
     * **To:** Select the `AdminEmail` variable token.
     * **Subject:** `Scopes Pipeline Complete`
     * **Body:** Type: `The structured multi-scope sandbox completed execution.`
4. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Structured Workflow Execution

Perform runs to check scope statuses.

1. **Trigger the Run:**
   * Open `Scopes_Organization_Sandbox` -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
2. **Audit Execution Trace & Statuses:**
   * Open the successful run trace.
   * Verify the visual interface displays only three top-level Scope blocks:
     * `Scope_Initialize` (green checkmark)
     * `Scope_Process` (green checkmark)
     * `Scope_Archive` (green checkmark)
   * *Because the scopes are collapsed by default in the run logs, the execution trace looks incredibly clean and readable.*
   * Click on any Scope header card to expand it and audit the sub-step execution timings and dynamic input/output JSON payloads.
3. **Verify File Outputs:**
   * Go to OneDrive and confirm `/PowerAutomateWork/ScopesLogs/receipt.txt` was written successfully.
   * Check your email inbox to confirm the execution report arrived.
 Richmond, USA

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Visual layout is messy and disorganized** | Cards added outside containers. | Drag and drop the related trigger logic blocks into the Scope containers on the canvas. |
