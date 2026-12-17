# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Build a Parent–Child Flow Architecture

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Implementation Plan: Level 2 - Topic 10 - Build a Parent–Child Flow Architecture |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Overview

This implementation plan provides step-by-step instructions for building a **Parent–Child Flow Architecture** in Microsoft Power Automate. You will create three reusable Child Flows and two Parent Flows, all inside a Power Platform Solution. The architecture models an HR automation scenario: employee onboarding and exit processes that share common notification, logging, and validation components.

**Flows to Build:**

| Flow Name | Type | Role |
| :--- | :--- | :--- |
| `CF_SendNotification` | Child Flow | Sends email; returns status |
| `CF_LogToSharePoint` | Child Flow | Logs event to SharePoint; returns item ID |
| `CF_ValidateEmployeeData` | Child Flow | Validates employee fields; returns result |
| `PF_NewEmployeeOnboarding` | Parent Flow | Orchestrates onboarding via child flows |
| `PF_EmployeeExitProcess` | Parent Flow | Orchestrates exit process via child flows |

---

### 3. Pre-Implementation Setup

#### Step 1: Create the SharePoint Online List
1.  Open [https://www.microsoft365.com](https://www.microsoft365.com) and navigate to **SharePoint**.
2.  Open your developer site collection.
3.  Click **New → List → Blank List**. Name it `WorkflowLogs`. Click **Create**.
4.  Add the following columns:

| Column Name | Column Type | Notes |
| :--- | :--- | :--- |
| `Title` | Single line of text | Default column — used for Event Title |
| `EventDetails` | Multiple lines of text | Full event description |
| `EventType` | Choice | Choices: `Onboarding`, `Exit`, `General` |
| `TriggeredBy` | Single line of text | Name of the person or process |
| `EventTime` | Date and Time | Include time |

5.  Click **Save** on each column.

#### Step 2: Create the Power Platform Solution
1.  Open Power Automate at [https://make.powerautomate.com](https://make.powerautomate.com).
2.  In the left navigation, click **Solutions**.
3.  Click **New solution** and configure:
    *   **Display Name**: `HRAutomationSolution`
    *   **Name**: `HRAutomationSolution` (auto-filled)
    *   **Publisher**: Select your developer publisher (or create one: `FirstName LastName`, prefix = your initials).
    *   **Version**: `1.0.0.0`
4.  Click **Create**.
5.  Open `HRAutomationSolution`. All flows built in this topic must be created **inside this solution**.

---

### 4. Build the Child Flows

> **Critical**: All Child Flows must be created **inside the Solution** to be discoverable by Parent Flows.

---

#### Step 3: Build CF_SendNotification (Child Flow 1)

**3a. Create the flow:**
1.  Inside `HRAutomationSolution`, click **New → Automation → Cloud flow → Instant**.
2.  Set the **Flow name** to `CF_SendNotification`.
3.  Under **Choose how to trigger this flow**, select **Manually trigger a flow**.
4.  Click **Create**.

**3b. Define input parameters:**
1.  Click on the **Manually trigger a flow** trigger card to expand it.
2.  Click **Add an input** → select **Text**.
    *   **Input name**: `RecipientEmail`
3.  Click **Add an input** → select **Text**.
    *   **Input name**: `MessageBody`

**3c. Add the email action:**
1.  Click **+ New step**.
2.  Search for **Send an email (V2)** (Office 365 Outlook) and add it.
3.  Configure:
    *   **To**: Go to **Dynamic content** → select `RecipientEmail` (from the trigger).
    *   **Subject**: `Automated Notification from HR Workflows`
    *   **Body**: Go to **Dynamic content** → select `MessageBody`.
4.  Rename the action to `Send Email Notification`.

**3d. Add the Respond action (output):**
1.  Click **+ New step**.
2.  Search for **Respond to a Power App or flow** and add it.
3.  Click **Add an output** → select **Text**.
    *   **Output name**: `NotificationStatus`
    *   **Value**: Type `Sent` directly in the value field (a literal string).
4.  Rename the action to `Return Notification Status`.
5.  Click **Save**.

---

#### Step 4: Build CF_LogToSharePoint (Child Flow 2)

**4a. Create the flow:**
1.  Inside `HRAutomationSolution`, click **New → Automation → Cloud flow → Instant**.
2.  Set the **Flow name** to `CF_LogToSharePoint`.
3.  Select **Manually trigger a flow**. Click **Create**.

**4b. Define input parameters:**
1.  Click on the trigger card. Click **Add an input** three times:
    *   **Input 1**: Text → `EventTitle`
    *   **Input 2**: Text → `EventDetails`
    *   **Input 3**: Text → `EventType`

**4c. Add the SharePoint Create item action:**
1.  Click **+ New step**.
2.  Search for **SharePoint → Create item**.
3.  Configure:
    *   **Site Address**: Select your developer SharePoint site.
    *   **List Name**: `WorkflowLogs`
    *   **Title**: Dynamic content → `EventTitle`
    *   **EventDetails**: Dynamic content → `EventDetails`
    *   **EventType Value**: Dynamic content → `EventType`
    *   **TriggeredBy**: Type `Power Automate Flow` (a literal string for training purposes).
    *   **EventTime**: Expression → `utcNow()`
4.  Rename the action to `Create Log Entry`.

**4d. Add the Respond action (output):**
1.  Click **+ New step** → **Respond to a Power App or flow**.
2.  Click **Add an output** → select **Number**.
    *   **Output name**: `LogItemID`
    *   **Value**: Dynamic content → `ID` (from the `Create Log Entry` action — the SharePoint item ID).
3.  Rename to `Return Log Item ID`.
4.  Click **Save**.

---

#### Step 5: Build CF_ValidateEmployeeData (Child Flow 3)

**5a. Create the flow:**
1.  Inside `HRAutomationSolution`, click **New → Automation → Cloud flow → Instant**.
2.  Set the **Flow name** to `CF_ValidateEmployeeData`.
3.  Select **Manually trigger a flow**. Click **Create**.

**5b. Define input parameters:**
1.  Click on the trigger card. Add two inputs:
    *   **Input 1**: Text → `EmployeeName`
    *   **Input 2**: Text → `EmployeeEmail`

**5c. Add a Compose action to evaluate validation:**
1.  Click **+ New step** → search for **Compose** (Data Operation).
2.  In the **Inputs** field, go to **Expression** and enter:
    ```
    and(not(empty(triggerBody()?['text'])), contains(triggerBody()?['text_1'], '@'), contains(triggerBody()?['text_1'], '.'))
    ```
    Click **OK**.

    > **Note**: `text` refers to `EmployeeName` (first text input) and `text_1` refers to `EmployeeEmail` (second text input) in the trigger body schema.

3.  Rename the action to `Evaluate Validation`.

**5d. Add a Condition to set the message:**
1.  Click **+ New step** → **Condition** (Control).
2.  Configure:
    *   **Left side**: Dynamic content → `Outputs` (from `Evaluate Validation`).
    *   **Operator**: `is equal to`
    *   **Right side**: Expression → `true`
3.  Rename the Condition to `Check Validation Result`.

**5e. In the "If Yes" branch:**
1.  Click **Add an action** → **Respond to a Power App or flow**.
2.  Add two outputs:
    *   **Output 1**: Yes/No → `IsValid` → Value: Expression → `true`
    *   **Output 2**: Text → `ValidationMessage` → Value: `Employee data is valid.`
3.  Rename to `Return Valid Result`.

**5f. In the "If No" branch:**
1.  Click **Add an action** → **Respond to a Power App or flow**.
2.  Add two outputs:
    *   **Output 1**: Yes/No → `IsValid` → Value: Expression → `false`
    *   **Output 2**: Text → `ValidationMessage` → Value: `Validation failed: Name is empty or Email format is invalid.`
3.  Rename to `Return Invalid Result`.
4.  Click **Save**.

---

### 5. Build the Parent Flows

---

#### Step 6: Build PF_NewEmployeeOnboarding (Parent Flow 1)

**6a. Create the flow:**
1.  Inside `HRAutomationSolution`, click **New → Automation → Cloud flow → Instant**.
2.  Set **Flow name** to `PF_NewEmployeeOnboarding`.
3.  Select **Manually trigger a flow**. Add three inputs:
    *   Text → `EmployeeName`
    *   Text → `EmployeeEmail`
    *   Text → `ManagerEmail`
4.  Click **Create**.

**6b. Invoke CF_ValidateEmployeeData:**
1.  Click **+ New step**.
2.  Search for **Run a Child Flow** (Flow connector — Premium).
3.  In the **Flow** dropdown, select `CF_ValidateEmployeeData`.
4.  Map inputs:
    *   **EmployeeName**: Dynamic content → `EmployeeName` (from trigger).
    *   **EmployeeEmail**: Dynamic content → `EmployeeEmail` (from trigger).
5.  Rename to `Validate Employee Data`.

**6c. Add a Condition on validation result:**
1.  Click **+ New step** → **Condition**.
2.  Configure:
    *   **Left side**: Dynamic content → `IsValid` (from `Validate Employee Data`).
    *   **Operator**: `is equal to`
    *   **Right side**: Expression → `true`
3.  Rename to `Check If Data Is Valid`.

**6d. In the "If Yes" branch — invoke CF_LogToSharePoint:**
1.  Click **Add an action** → **Run a Child Flow** → select `CF_LogToSharePoint`.
2.  Map inputs:
    *   **EventTitle**: Expression → `concat('Onboarding: ', triggerBody()?['text'])`
    *   **EventDetails**: Expression → `concat('New employee onboarded. Email: ', triggerBody()?['text_1'])`
    *   **EventType**: `Onboarding`
3.  Rename to `Log Onboarding Event`.

**6e. In the "If Yes" branch — invoke CF_SendNotification:**
1.  Click **Add an action** → **Run a Child Flow** → select `CF_SendNotification`.
2.  Map inputs:
    *   **RecipientEmail**: Dynamic content → `ManagerEmail` (from trigger).
    *   **MessageBody**: Expression → `concat('New employee ', triggerBody()?['text'], ' has been onboarded successfully. Log ID: ', string(body('Log_Onboarding_Event')?['LogItemID']))`
3.  Rename to `Notify Manager`.

**6f. In the "If No" branch:**
1.  Click **Add an action** → **Respond to a Power App or flow**.
2.  Add one output:
    *   Text → `ProcessStatus` → Value: Dynamic content → `ValidationMessage` (from `Validate Employee Data`).
3.  Rename to `Return Validation Failure`.
4.  Click **Save**.

---

#### Step 7: Build PF_EmployeeExitProcess (Parent Flow 2)

**7a. Create the flow:**
1.  Inside `HRAutomationSolution`, click **New → Automation → Cloud flow → Instant**.
2.  Set **Flow name** to `PF_EmployeeExitProcess`.
3.  Select **Manually trigger a flow**. Add three inputs:
    *   Text → `EmployeeName`
    *   Text → `EmployeeEmail`
    *   Text → `HRAdminEmail`
4.  Click **Create**.

**7b. Invoke CF_LogToSharePoint:**
1.  Click **+ New step** → **Run a Child Flow** → select `CF_LogToSharePoint`.
2.  Map inputs:
    *   **EventTitle**: Expression → `concat('Exit: ', triggerBody()?['text'])`
    *   **EventDetails**: Expression → `concat('Employee exit processed. Email: ', triggerBody()?['text_1'])`
    *   **EventType**: `Exit`
3.  Rename to `Log Exit Event`.

**7c. Invoke CF_SendNotification:**
1.  Click **+ New step** → **Run a Child Flow** → select `CF_SendNotification`.
2.  Map inputs:
    *   **RecipientEmail**: Dynamic content → `HRAdminEmail` (from trigger).
    *   **MessageBody**: Expression → `concat('Employee exit process completed for ', triggerBody()?['text'], '. Log ID: ', string(body('Log_Exit_Event')?['LogItemID']))`
3.  Rename to `Notify HR Admin`.
4.  Click **Save**.

---

### 6. Test the Architecture

#### Step 8: Test Child Flows Independently
1.  Open `CF_SendNotification` in the designer.
2.  Click **Test → Manually → Run flow**.
3.  Enter test inputs: `RecipientEmail` = your M365 email, `MessageBody` = `Test notification`.
4.  Verify: Email received; run history shows `NotificationStatus = Sent`.
5.  Repeat for `CF_LogToSharePoint` and `CF_ValidateEmployeeData` with appropriate test inputs.

#### Step 9: Test PF_NewEmployeeOnboarding
1.  Open `PF_NewEmployeeOnboarding` in the designer.
2.  Click **Test → Manually → Run flow**.
3.  Enter:
    *   `EmployeeName`: `Jane Smith`
    *   `EmployeeEmail`: `jane@company.com`
    *   `ManagerEmail`: Your M365 email.
4.  Verify:
    *   All three child flow calls show as **Succeeded** in run history.
    *   `WorkflowLogs` SharePoint list contains a new Onboarding entry.
    *   Manager email notification received.

#### Step 10: Test PF_EmployeeExitProcess
1.  Open `PF_EmployeeExitProcess` and test manually.
2.  Enter employee name, email, and HR admin email.
3.  Verify: Log entry created in `WorkflowLogs`; HR admin email received.

---

### 7. Complete Architecture Diagram

```
┌─────────────── HRAutomationSolution ──────────────────────┐
│                                                            │
│  PF_NewEmployeeOnboarding          PF_EmployeeExitProcess  │
│  ─────────────────────────         ───────────────────── │
│  [Manual Trigger]                  [Manual Trigger]        │
│    ├─ Run CF_ValidateEmployeeData   ├─ Run CF_LogToSP      │
│    │   └─ Condition: IsValid?       │   └─ Returns LogID   │
│    │       If Yes:                  └─ Run CF_SendNotif    │
│    │         ├─ Run CF_LogToSP              └─ Returns Sent │
│    │         └─ Run CF_SendNotif                            │
│    │       If No:                                           │
│    │         └─ Return ValidationMessage                    │
│                                                            │
│  ────────────── Child Flows ──────────────────────────────│
│  CF_SendNotification   CF_LogToSharePoint   CF_Validate..  │
│  [Inputs: Email, Body] [Inputs: Title,Det.] [Inputs: Name,│
│  [Send email (V2)]     [SP Create item]      Email]        │
│  [Output: Status]      [Output: ItemID]     [Comp+Cond]   │
│                                             [Output:Valid] │
└────────────────────────────────────────────────────────────┘
```

---

### 8. References
*   [Run a Child Flow – Power Automate Documentation](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [Respond to a Power App or flow action](https://learn.microsoft.com/en-us/power-automate/flow-run-actions#respond-to-a-power-app-or-flow)
*   [Power Platform Solutions Overview](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm)
*   [SharePoint Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
