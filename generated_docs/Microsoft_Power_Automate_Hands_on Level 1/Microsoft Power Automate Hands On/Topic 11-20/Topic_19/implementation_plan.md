# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 19: Child Flows (Step-by-Step Guide)

This step-by-step guide walks you through building modular parent/child workflows inside a Solution container. You will build a hands-on project to practice:
1. Creating a reusable **Child Flow** that accepts parameters and returns status values.
2. Configuring security run-only permissions (mandatory for Child Flows).
3. Building a **Parent Flow** that triggers the sub-run and evaluates response payloads.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `ChildLogs`.
4. Verify folder path exists.

---

### Step 2: Build the Child Flow (Sub-workflow Utility)

Always create the Child Flow first to expose its interface parameters.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox` (both flows must reside in the same solution).
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Sub_Utility_Logger`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. Click the trigger card **Manually trigger a flow** on the canvas. Configure inputs:
   * Click **+ Add an input** -> select **Text**. Label: `Subj`
   * Click **+ Add an input** -> select **Text**. Label: `Msg`
6. Click **Add an action** below the trigger.
7. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/ChildLogs`.
   * **File Name:** `receipt.txt` (overwrite is enabled).
   * **File Content:** Type: `Child log entry. Subject: [Subj Token], Message: [Msg Token]`.
8. Click **Add an action** below the Create file card.
9. Search and select: **Respond to a PowerApp or flow - PowerApps** (built-in action).
   * Click **+ Add an output** -> select **Text**.
     * Label (Left): `ResultStatus`
     * Value (Right): Type `Success`
10. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 3: Configure Child Flow Run-Only User Settings

**CRITICAL STEP:** Child flows inside solutions will crash unless you override default credential sharing settings.

1. In the solution explorer, click on the **Sub_Utility_Logger** details page.
2. Look at the right sidebar. Locate the **Run-only users** section. Click **Edit**.
3. A popup will load. Look at the bottom under **Connections Used**.
4. You will see the connection listed (e.g. `OneDrive for Business`).
5. Change the dropdown from **Provided by run-only user** (the default) to **Use this connection (<your account name>)**.
   * *This ensures that when a parent flow triggers the child, the child uses this fixed system credential instead of waiting for the parent's user token.*
6. Click **Save** at the bottom. Return to the solution explorer.

---

### Step 4: Build the Parent Flow

Create a workflow to trigger and call the sub-workflow.

1. In the solution explorer, click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
2. Configure parameters:
   * **Flow name:** `Master_Parent_Pipeline`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
3. Click **Add an action** below the trigger.
4. Search and select: **Run a Child Flow - Flow** (built-in action).
   * **Child Flow:** Select **Sub_Utility_Logger** from the dropdown list.
   * **Subj:** Type: `Audit call from Master Parent`
   * **Msg:** Type: `Dynamic payload string passed at runtime.`
5. Click **Add an action** below the run child card.
6. Search and select: **Condition - Control**.
   * **Choose a value (Left):** Select the **ResultStatus** token (returned by the child flow).
   * **Operator:** Select **is equal to**.
   * **Choose a value (Right):** Type `Success`.
7. **Configure the True Branch (Yes):**
   * Inside **If yes**, add any simple action, e.g. a Compose card containing the text: `Child flow completed with success status receipt.`
8. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 5: Test and Verify Modular Workflows

Perform runs to check connection handshakes.

1. **Trigger the Run:**
   * Open `Master_Parent_Pipeline` details page -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
2. **Audit Parent Execution Trace:**
   * Open the run history trace of the **Master_Parent_Pipeline**.
   * Expand the **Run a Child Flow** card. Verify it displays a green checkmark.
   * Inspect the outputs: verify it returned a response payload containing `"ResultStatus": "Success"`.
   * Expand the **Condition** card. Confirm it evaluated to `True` (Yes).
3. **Audit Child Execution Trace:**
   * Return to solutions and open the **Sub_Utility_Logger** run history.
   * Verify that a run was triggered at the exact same minute as the master parent flow.
   * Open the child run trace and verify that inputs `Subj` and `Msg` successfully matched the parameters passed by the parent.
4. **Verify File Receipt in OneDrive:**
   * Go to OneDrive folder `/PowerAutomateWork/ChildLogs/` and open `receipt.txt`.
   * Confirm the text displays the logged parameters.
 Richmond, USA

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Child flow execution prompts credentials** | Run-only user defaults active. | Open the Child Flow details page, edit Run-only permissions, and change OneDrive/Outlook connections to 'Use this connection'. |
