# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 23: Connection References (Step-by-Step Guide)

This step-by-step guide walks you through building modular integrations using **Connection References** inside solutions. You will build a hands-on project to practice:
1. Creating a custom Connection Reference inside a solution.
2. Linking flow trigger and action cards to the connection reference.
3. Modifying connection reference bindings to update credentials globally.

---

### Step 1: Initialize the Solution and Create Connection Reference

Define the connection abstraction component inside your solution container.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `EnterpriseInvoiceSolution`.
3. Click **+ New** -> **More** -> **Connection reference**.
4. In the side panel, configure parameters:
   * **Display name:** `tr_OneDriveConnectionReference`
   * **Name:** `tr_OneDriveConnectionReference` (generates automatically)
   * **Connector:** Select **OneDrive for Business** (or OneDrive).
   * **Connection:** Select your active email connection from the dropdown list.
5. Click **Save**.
6. Verify the reference is created in the solution components list.

---

### Step 2: Build Flow Consuming the Connection Reference

Create a cloud flow that links to the connection reference wrapper.

1. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
2. Configure parameters:
   * **Flow name:** `Connection_Reference_Flow`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
3. **Add OneDrive Action:**
   * Click **+** -> **Add an action** below the trigger.
   * Search and select: **Create file - OneDrive for Business**.
   * *Note: When you add a card inside a Solution context, Power Automate automatically binds the card's connection to the existing Connection Reference component (`tr_OneDriveConnectionReference`) rather than linking it to your direct personal connection profile.*
4. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork`.
   * **File Name:** `reference_log.txt` (overwrite is enabled).
   * **File Content:** Type: `Connection Reference Pipeline verified.`
5. Click **Save** in the top-right toolbar. Return to the solution page.

---

### Step 3: Audit Flow Connection References Binds

Verify that the flow configuration points to the reference wrapper rather than direct credential IDs.

1. Inside `EnterpriseInvoiceSolution` component list, locate **Connection_Reference_Flow** -> click the three dots (`...`) -> **Advanced** -> **Show dependencies**.
2. Confirm the dependency map displays a link between `Connection_Reference_Flow` and the connection reference `tr_OneDriveConnectionReference`.
3. *Alternative Code Audit:* If you export the solution and unzip the package, opening the `customizations.xml` file will show the flow binds references using the schema key:
   `"connectionReferenceSignatures": [ { "tr_OneDriveConnectionReference": ... } ]`
   Confirm the flow JSON does not contain your personal email address or connection ID strings.

---

### Step 4: Globally Switch Connections

Verify that changing credentials at the reference level updates the flow dynamically without card editing.

1. Open your solution page and locate the **tr_OneDriveConnectionReference** card. Click **Edit**.
2. In the dropdown menu labeled **Connection**, switch to a different connection profile (e.g. if you have a secondary sandbox account, select it).
3. Click **Save**.
4. Return to solutions -> open and run `Connection_Reference_Flow`.
5. Open the run history trace.
6. Expand the **Create file** card. Confirm it executed successfully using the newly mapped connection profile.
   *This confirms that connection credentials can be managed and updated globally from a single reference component without touching the flow design canvas.*
 Richmond, USA

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Credential mapping crashes on import** | Missing Connection Reference bindings. | Re-associate the connection reference to an authenticated credential during import wizard prompt. |
