# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 1: Enterprise IT Service Management (ITSM) Copilot (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying an **Enterprise IT Service Management (ITSM) Copilot** in **Microsoft Copilot Studio**. 

Learners will build an intelligent, resilient service desk agent capable of dynamic request intake via **Interactive Adaptive Cards (v1.5)**, relational record logging in **Microsoft Dataverse**, enterprise resilience via **Power Automate Scope Try/Catch blocks**, dynamic SLA deadline calculation using the **Workflow Definition Language (WDL)**, and real-time IT Operations alerting in **Microsoft Teams**.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Corporate User
    participant Copilot as Copilot Studio (ITSM Agent)
    participant Card as Adaptive Card (v1.5 Intake)
    participant Flow as Power Automate (ITSM_Orchestrator_Flow)
    participant Dataverse as Microsoft Dataverse (IT_Service_Tickets)
    participant Teams as Microsoft Teams (#it-ops-alerts)

    Employee->>Copilot: "I need IT assistance with my workstation"
    Copilot->>Employee: "Welcome to Contoso IT Services. Would you like to submit a new request or check existing status?"
    Employee->>Copilot: Selects "Submit New Request"
    Copilot->>Employee: Renders Interactive Adaptive Card
    Employee->>Card: Fills form (Hardware, Laptop Screen Flickering, Critical, Details) & clicks Submit
    Card->>Copilot: Returns { serviceType, summary, urgencyLevel, details }
    Copilot->>Flow: Call ITSM_Orchestrator_Flow(Category, Summary, Urgency, Details, RequesterEmail)
    
    rect rgb(240, 248, 255)
        Note over Flow: Scope_Try Execution
        Flow->>Flow: Generate TicketID ("INC-20260904-102530")
        Flow->>Flow: Calculate SLA Target (addHours based on Urgency)
        Flow->>Dataverse: Add a new row (contoso_itserviceticket)
    end

    alt Dataverse Insertion Fails
        rect rgb(255, 235, 235)
            Note over Flow: Scope_Catch Execution (RunAfter: Failed / TimedOut)
            Flow->>Teams: Post High-Priority Failure Alert to #it-ops-alerts
        end
    end

    Flow-->>Copilot: Return { TicketID, SLATarget, Status: "Successfully Logged" }
    Copilot->>Employee: "Your IT request has been dispatched! Ticket ID: INC-..., SLA Deadline: ..."
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)) with authoring privileges.
* Access to **Power Apps / Power Automate** ([https://make.powerapps.com/](https://make.powerapps.com/)).
* The solution `Copilot_Studio_HandsOn_L2` created in your assigned training environment.
* A Microsoft Teams channel named `#it-ops-alerts` or a test team where you have permissions to post messages as a Flow bot.
* Access to `sample_data/it_service_request_card.json` in your repository.

---

### Phase 1: Dataverse ITSM Relational Schema Setup

To ensure enterprise-grade auditing and reporting, we will store incident tickets inside a relational Microsoft Dataverse table.

#### 1.1 Create the IT Service Tickets Table in Dataverse

1. Sign in to the Power Apps maker portal: [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. In the top-right environment picker, confirm your course sandbox is selected.
3. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L2`.
4. Click **+ New** -> **Table** -> **Table**.
5. In the **New table** properties pane on the right:
   * **Display name:** `IT Service Ticket`
   * **Plural display name:** `IT Service Tickets`
   * **Schema name:** `contoso_itserviceticket`
   * **Primary Column:**
     * **Display name:** `Ticket ID`
     * **Schema name:** `contoso_ticketid`
     * **Data type:** Single line of text (Max length: 100)
     * **Required:** Business required
6. Click **Save**.

#### 1.2 Add Relational Columns to the Table

Inside the `IT Service Ticket` table, click **+ New** -> **Column** for each of the following fields:

| Display Name | Schema Name | Data Type | Requirement / Configuration |
| :--- | :--- | :--- | :--- |
| **Service Category** | `contoso_servicecategory` | **Choice** | Create new Choice `contoso_itservicecategory_choice`: `Incident`, `Hardware`, `Software`, `Access` |
| **Urgency** | `contoso_urgency` | **Choice** | Create new Choice `contoso_iturgency_choice`: `Low`, `Medium`, `High`, `Critical` |
| **Status** | `contoso_ticketstatus` | **Choice** | Create new Choice `contoso_itticketstatus_choice`: `New`, `In Progress`, `Pending Approval`, `Resolved` |
| **Summary** | `contoso_summary` | **Text** | Single line of text (Max length: 250), Required |
| **Details** | `contoso_details` | **Text Area** | Multiple lines of text (Plain text, Max length: 4000) |
| **Requester Email** | `contoso_requesteremail` | **Text** | Single line of text (Email format, Max length: 150), Required |
| **SLA Target** | `contoso_slatarget` | **Date and Time** | Date and time (User local timezone) |
| **Resolution Notes**| `contoso_resolutionnotes` | **Text Area** | Multiple lines of text (Plain text, Max length: 4000) |

7. Click **Save Table** in the bottom-right corner to persist the schema changes.

---

### Phase 2: Build the Power Automate ITSM Orchestration Flow

In this phase, you will build a resilient Instant Cloud Flow with `Scope_Try` and `Scope_Catch` pattern to guarantee that any database outage or network glitch notifies the IT Operations escalation channel without stranding the user.

#### 2.1 Create the Instant Flow

1. In [`https://make.powerapps.com/`](https://make.powerapps.com/), inside solution `Copilot_Studio_HandsOn_L2`:
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. In the creation dialog:
   * **Flow name:** `ITSM_Orchestrator_Flow`
   * Under **Choose how to trigger this flow**, search for `Copilot Studio`.
   * Select **When Copilot Studio calls a flow** (or *When Power Virtual Agents calls a flow*).
   * Click **Create**.

#### 2.2 Configure Trigger Inputs

Click on the trigger card **When Copilot Studio calls a flow**, and add 5 input parameters:

| Type | Input Name | Description / Helper Text |
| :---: | :--- | :--- |
| **Text** | `Category` | Service request category (Hardware, Software, Incident, Access) |
| **Text** | `Summary` | Brief title of the issue or equipment requested |
| **Text** | `Urgency` | Urgency tier: Low, Medium, High, Critical |
| **Text** | `Details` | Full description of symptoms or provisioning requirements |
| **Text** | `RequesterEmail` | Corporate email address of the employee submitting the ticket |

#### 2.3 Configure `Scope_Try` Block

1. Click **+** (Insert action) below the trigger -> search for **Scope** (Control).
2. Rename this action to: `Scope_Try`.
3. Inside `Scope_Try`, click **Add an action**:
   * Search for **Compose** (Data Operation).
   * Rename to `Compose_TicketID`.
   * In **Inputs**, switch to the **Expression (fx)** tab and enter:
     ```text
     concat('INC-', utcNow('yyyyMMdd-HHmmss'))
     ```
   * Click **Add**.

4. Inside `Scope_Try`, click **Add an action**:
   * Search for **Compose** (Data Operation).
   * Rename to `Compose_SLATarget`.
   * In **Inputs**, switch to the **Expression (fx)** tab and paste the following nested SLA calculation formula:
     ```text
     if(equals(triggerBody()?['Urgency'], 'Critical'), addHours(utcNow(), 1), if(equals(triggerBody()?['Urgency'], 'High'), addHours(utcNow(), 4), if(equals(triggerBody()?['Urgency'], 'Medium'), addHours(utcNow(), 24), addHours(utcNow(), 48))))
     ```
   * Click **Add**.
   * *(Note: This calculates a 1-hour SLA for Critical, 4 hours for High, 24 hours for Medium, and 48 hours for Low).*

5. Inside `Scope_Try`, click **Add an action**:
   * Search for **Microsoft Dataverse** -> select **Add a new row**.
   * **Table name:** Select `IT Service Tickets` (`contoso_itservicetickets`).
   * Map the table columns:
     * **Ticket ID (`contoso_ticketid`):** Select Dynamic Content -> `outputs('Compose_TicketID')`.
     * **Summary (`contoso_summary`):** Dynamic Content -> `triggerBody()?['Summary']`.
     * **Details (`contoso_details`):** Dynamic Content -> `triggerBody()?['Details']`.
     * **Requester Email (`contoso_requesteremail`):** Dynamic Content -> `triggerBody()?['RequesterEmail']`.
     * **SLA Target (`contoso_slatarget`):** Dynamic Content -> `outputs('Compose_SLATarget')`.
     * **Status (`contoso_ticketstatus`):** Select `New` (or value code `100000000`).

#### 2.4 Configure `Scope_Catch` Block (Error Handling)

1. Directly below `Scope_Try` (outside of it), click **+** -> search for **Scope** (Control).
2. Rename this action to: `Scope_Catch`.
3. Click the three dots (`...`) on the `Scope_Catch` card header -> select **Configure run after**.
4. Configure Run After rules:
   * ❌ Uncheck **is successful**
   * ✅ Check **has failed**
   * ✅ Check **is skipped**
   * ✅ Check **has timed out**
   * Click **Done**.

5. Inside `Scope_Catch`, click **Add an action**:
   * Search for **Microsoft Teams** -> select **Post message in a chat or channel**.
   * **Post as:** `Flow bot`
   * **Post in:** `Channel`
   * **Team:** Select your IT Operations / Support Team.
   * **Channel:** Select `#it-ops-alerts` (or general test channel).
   * **Message:**
     ```html
     <h3 style="color:red;">🚨 ITSM Automation Failure Alert</h3>
     <p>An error occurred while inserting a support ticket into Dataverse.</p>
     <ul>
       <li><strong>Requester:</strong> @{triggerBody()?['RequesterEmail']}</li>
       <li><strong>Summary:</strong> @{triggerBody()?['Summary']}</li>
       <li><strong>Urgency:</strong> @{triggerBody()?['Urgency']}</li>
       <li><strong>Timestamp:</strong> @{utcNow()}</li>
     </ul>
     <p>Please review flow run history immediately.</p>
     ```

#### 2.5 Configure the Return Action

1. Outside of both scopes, click **+** at the very bottom -> search for **Copilot Studio** (or *Power Virtual Agents*).
2. Select **Return value(s) to Copilot Studio** (or *Respond to Power Virtual Agents*).
3. Click **+ Add an output** to add 3 return parameters:

| Output Type | Parameter Name | Dynamic Content / Expression Value |
| :--- | :--- | :--- |
| **Text** | `TicketID` | `outputs('Compose_TicketID')` |
| **Text** | `SLATarget` | `string(outputs('Compose_SLATarget'))` |
| **Text** | `Status` | `'Successfully Logged'` |

4. Click **Save** in the top-right corner.
5. Ensure the flow status is set to **On**.

---

### Phase 3: Configure Copilot Studio Agent & Adaptive Card Intake

In this phase, you will create the conversational topic and embed an interactive Adaptive Card to gather structured incident details from users.

#### 3.1 Create the Topic: IT Service & Incident Portal

1. Open the Copilot Studio maker portal: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Select your Level 2 course agent (`Contoso Enterprise Operations Agent`).
3. In the left navigation, click **Topics** -> click **+ Add a topic** -> select **From blank**.
4. In the topic header, rename the topic from *Untitled* to: `IT Service & Incident Portal`.
5. Under **Trigger phrases**, enter the following 6 phrases:
   * `I need IT assistance`
   * `Report a computer incident`
   * `Request new hardware`
   * `Submit IT ticket`
   * `Computer broken`
   * `Check ticket status`

#### 3.2 Author Triage Question & Branching

1. Below the Trigger node, click **+** -> select **Ask a question**.
2. **Question Text:**
   ```text
   Welcome to the Contoso IT Service Portal! How can I assist you today?
   ```
3. **Identify:** Select **Multiple choice options**.
4. Add options:
   * Option 1: `Submit New Request`
   * Option 2: `Check Ticket Status`
5. **Save user response as:** Rename the variable to `Topic.UserIntentChoice`.

#### 3.3 Embed Adaptive Card in the "Submit New Request" Branch

1. Beneath the `Submit New Request` condition branch, click **+** -> select **Ask with Adaptive Card**.
2. In the properties pane on the right, click **Edit JSON**.
3. Open `sample_data/it_service_request_card.json` from your workspace (or paste the JSON below):

```json
{
  "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
  "type": "AdaptiveCard",
  "version": "1.5",
  "body": [
    {
      "type": "TextBlock",
      "text": "Submit IT Service Request",
      "weight": "Bolder",
      "size": "Medium"
    },
    {
      "type": "TextBlock",
      "text": "Please provide the details of your technical issue or equipment need.",
      "isSubtle": true,
      "wrap": true
    },
    {
      "type": "Input.ChoiceSet",
      "id": "serviceType",
      "label": "Service Category",
      "isRequired": true,
      "errorMessage": "Please select a category",
      "choices": [
        { "title": "Hardware Issue / Equipment Request", "value": "Hardware" },
        { "title": "Software Bug / Application Install", "value": "Software" },
        { "title": "Access & Permissions / Password", "value": "Access" },
        { "title": "General IT Incident", "value": "Incident" }
      ]
    },
    {
      "type": "Input.Text",
      "id": "summary",
      "label": "Brief Summary",
      "placeholder": "e.g., Laptop display is flickering",
      "isRequired": true,
      "errorMessage": "Summary is required"
    },
    {
      "type": "Input.ChoiceSet",
      "id": "urgencyLevel",
      "label": "Urgency Tier",
      "isRequired": true,
      "choices": [
        { "title": "Low - Minor inconvenience", "value": "Low" },
        { "title": "Medium - Work hindered but workaround exists", "value": "Medium" },
        { "title": "High - Unable to perform critical work", "value": "High" },
        { "title": "Critical - Entire department or customer affected", "value": "Critical" }
      ]
    },
    {
      "type": "Input.Text",
      "id": "details",
      "label": "Detailed Symptoms / Steps to Reproduce",
      "isMultiline": true,
      "placeholder": "Describe what happens, error codes, and steps taken..."
    }
  ],
  "actions": [
    {
      "type": "Action.Submit",
      "title": "Dispatch Ticket"
    }
  ]
}
```

4. Click **Save** in the Adaptive Card editor.
5. In the card variable output pane, map the output properties to topic variables:
   * `serviceType` -> `Topic.ServiceType` (String)
   * `summary` -> `Topic.Summary` (String)
   * `urgencyLevel` -> `Topic.UrgencyLevel` (String)
   * `details` -> `Topic.Details` (String)

#### 3.4 Call Power Automate Action & Present Confirmation

1. Below the Adaptive Card node, click **+** -> select **Call an action**.
2. Select `ITSM_Orchestrator_Flow`.
3. Map the flow inputs:
   * `Category` <- `Topic.ServiceType`
   * `Summary` <- `Topic.Summary`
   * `Urgency` <- `Topic.UrgencyLevel`
   * `Details` <- `Topic.Details`
   * `RequesterEmail` <- `System.User.Email` *(or `sjenkins@contoso.com` if testing unauthenticated)*
4. Below the action node, click **+** -> select **Send a message**.
5. Enter the following formatted confirmation:

```text
✅ **Your IT Ticket Has Been Dispatched!**

* **Ticket ID:** {Topic.TicketID}
* **Category:** {Topic.ServiceType}
* **Urgency:** {Topic.UrgencyLevel}
* **Target SLA Deadline:** {Topic.SLATarget}
* **Status:** {Topic.Status}

An IT support technician has been assigned. You will receive email notifications as updates occur.
```

6. In the top-right corner, click **Save**.

---

### Phase 4: Hands-On Verification & End-to-End Testing

#### 4.1 Test Case 1: Standard Hardware Incident Intake
1. In Copilot Studio, open the **Test your agent** canvas.
2. Enter: `I need IT assistance`
3. Verify the agent displays the triage choices: `Submit New Request` and `Check Ticket Status`.
4. Click **Submit New Request**.
5. Verify the Adaptive Card renders with category, summary, urgency, and details.
6. Fill out the card:
   * **Service Category:** `Hardware`
   * **Summary:** `Second monitor flickers black periodically`
   * **Urgency Tier:** `Medium`
   * **Details:** `Dell 27-inch 4K monitor connected via USB-C flickers every 10 minutes.`
   * Click **Dispatch Ticket**.
7. **Expected Result:**
   * Agent returns confirmation message displaying generated ticket ID (e.g., `INC-20260904-...`) and SLA target approximately 24 hours in the future.
   * Open Power Apps -> `IT Service Tickets` table -> click **Data** -> verify the new row exists with all columns populated.

#### 4.2 Test Case 2: Critical Urgency SLA Verification
1. Reset the test canvas.
2. Submit a request with Urgency set to `Critical`.
3. **Expected Result:**
   * Verify the returned `SLATarget` timestamp is exactly 1 hour from current UTC time.

---

### Phase 5: Troubleshooting Reference

| Symptom / Error | Root Cause | Exact Resolution |
| :--- | :--- | :--- |
| **Adaptive Card fails to render in chat** | Syntax error in card JSON or unsupported schema version. | Ensure card schema is set to `"version": "1.5"`. Verify all choice sets have non-empty `id` fields. |
| **Flow fails with "ActionFailed" in Add a new row** | Missing required column or Choice value mismatch. | In Dataverse table, check if any column is set to Business Required without receiving an input from the flow. For Choice columns, verify that string values match choice options. |
| **WDL expression error in Compose_SLATarget** | Unbalanced parentheses in nested `if()` expression. | Re-paste the exact expression from Step 2.3. Ensure all 4 `if` closures are closed at the end: `... 48))))`. |
| **Scope_Catch does not execute when error occurs** | Run-after configuration is still set to "is successful". | Open Scope_Catch settings -> Configure run after -> uncheck "is successful" and check "has failed", "is skipped", and "has timed out". |
