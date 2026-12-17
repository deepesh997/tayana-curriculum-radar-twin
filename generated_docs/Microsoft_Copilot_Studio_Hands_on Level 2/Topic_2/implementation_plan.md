# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 2: HR Employee Lifecycle Copilot (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying an **HR Employee Lifecycle Copilot** in **Microsoft Copilot Studio**. 

Learners will build an intelligent, multi-stage enterprise human resources agent capable of:
1. Orchestrating end-to-end personnel lifecycle phases (Pre-boarding, Active Onboarding, Ongoing Employment, and Departure Offboarding).
2. Querying and updating relational employee records in **Microsoft Dataverse** using OData filters.
3. Grounding conversational answers in enterprise policy documents using **Copilot Studio Generative Answers / RAG** over SharePoint and benefits handbooks.
4. Automating asset return tasks and supervisor notifications via **Power Automate** and **Microsoft Teams**.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Corporate Employee
    participant Copilot as Copilot Studio (HR Concierge)
    participant Knowledge as Generative Answers (RAG over Benefits Handbook)
    participant Flow as Power Automate (HR_Lifecycle_Orchestrator_Flow)
    participant Dataverse as Microsoft Dataverse (Employee Lifecycle Records)
    participant Teams as Microsoft Teams / Outlook (HR & Manager Alerts)

    Employee->>Copilot: "How many vacation days do I have left?"
    Copilot->>Flow: Invoke HR_Lifecycle_Orchestrator_Flow(ActionType="QueryProfile", EmployeeEmail="sjenkins@contoso.com")
    Flow->>Dataverse: List rows (contoso_workemail eq 'sjenkins@contoso.com')
    Dataverse-->>Flow: Employee Record (Sarah Jenkins, 18 PTO days, Status: Active Onboarding)
    Flow-->>Copilot: Return { EmployeeName, JobTitle, PTOBalance: 18, LifecycleStatus: "Active Onboarding" }
    Copilot->>Employee: "Hello Sarah! You currently have 18 days of paid time off available. Also, note that your onboarding status is Active—please verify your direct deposit."

    Employee->>Copilot: "What are the rules for rolling over unused PTO into next year?"
    Note over Copilot: Query does not require database transaction.<br/>Routes to Generative Answers (RAG)
    Copilot->>Knowledge: Search Contoso_Benefits_Handbook.txt
    Knowledge-->>Copilot: Grounded excerpt: Max 5 rollover days allowed, must be used before March 31.
    Copilot->>Employee: "Under Contoso policy, a maximum of 5 unused PTO days may roll over into the new year and must be taken before March 31st."
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)).
* Access to **Power Apps / Power Automate** ([https://make.powerapps.com/](https://make.powerapps.com/)).
* The solution `Copilot_Studio_HandsOn_L2` created in your assigned training environment.
* Access to `sample_data/sample_employee_lifecycle.csv` and `sample_data/Contoso_Benefits_Handbook.txt`.
* A corporate SharePoint site or document library to host HR policy documents (or direct file upload capability in Copilot Studio).

---

### Phase 1: Dataverse Table Setup & Data Ingestion

In this phase, you will create the core personnel lifecycle table in Dataverse and seed it with test employee records.

#### 1.1 Create the Employee Lifecycle Record Table

1. Sign in to the Power Apps maker portal: [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. Confirm your sandbox environment is selected in the environment picker.
3. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L2`.
4. Click **+ New** -> **Table** -> **Table**.
5. In the **New table** properties pane on the right:
   * **Display name:** `Employee Lifecycle Record`
   * **Plural display name:** `Employee Lifecycle Records`
   * **Schema name:** `contoso_employeelifecyclerecord`
   * **Primary Column:**
     * **Display name:** `Full Name`
     * **Schema name:** `contoso_fullname`
     * **Data type:** Single line of text (Max length: 150)
     * **Required:** Business required
6. Click **Save**.

#### 1.2 Add Relational Personnel Columns

Inside the `Employee Lifecycle Record` table, click **+ New** -> **Column** to create each of the following fields:

| Display Name | Schema Name | Data Type | Requirement / Configuration |
| :--- | :--- | :--- | :--- |
| **Work Email** | `contoso_workemail` | **Text** | Single line of text (Email format, Max length: 150), Required, Searchable |
| **Department** | `contoso_department` | **Text** | Single line of text (Max length: 100) |
| **Job Title** | `contoso_jobtitle` | **Text** | Single line of text (Max length: 100) |
| **Manager Email** | `contoso_manageremail` | **Text** | Single line of text (Email format, Max length: 150) |
| **Lifecycle Status** | `contoso_lifecyclestatus` | **Choice** | New Choice `contoso_lifecyclestatus_choice`: `Pre-Boarding`, `Active Onboarding`, `Completed`, `Departure Pending` |
| **PTO Balance Days**| `contoso_ptobalancedays` | **Whole Number** | Whole Number (Min: 0, Max: 100) |
| **Assigned Assets** | `contoso_assignedassets` | **Text Area** | Multiple lines of text (Plain text, Max length: 2000) |

7. Click **Save Table** in the bottom-right corner.

#### 1.3 Import Seed Personnel Data from CSV

1. Inside your solution, open the `Employee Lifecycle Record` table view.
2. Click **Import** -> **Import data from Excel** (or **Data** -> **Get data**).
3. Select `sample_data/sample_employee_lifecycle.csv` from your local machine.
4. Map the columns:
   * `Full Name` -> `contoso_fullname`
   * `Work Email` -> `contoso_workemail`
   * `Department` -> `contoso_department`
   * `Job Title` -> `contoso_jobtitle`
   * `Manager Email` -> `contoso_manageremail`
   * `Lifecycle Status` -> `contoso_lifecyclestatus`
   * `PTO Balance Days` -> `contoso_ptobalancedays`
   * `Assigned Assets` -> `contoso_assignedassets`
5. Click **Import** and verify that 5+ employee records (including `Sarah Jenkins`, `Alex Wilber`, and `Adele Vance`) load successfully.

---

### Phase 2: Build the HR Lifecycle Orchestrator Cloud Flow

In this phase, you will build an Instant Cloud Flow in Power Automate that handles dynamic lookups, PTO balance updates, and automated offboarding notifications.

#### 2.1 Create the Instant Flow

1. In [`https://make.powerapps.com/`](https://make.powerapps.com/), inside solution `Copilot_Studio_HandsOn_L2`:
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. Name: `HR_Lifecycle_Orchestrator_Flow`.
4. Trigger: Select **When Copilot Studio calls a flow** -> click **Create**.

#### 2.2 Configure Trigger Inputs

Click the trigger card and define 4 input parameters:

| Type | Input Name | Description / Helper Text |
| :---: | :--- | :--- |
| **Text** | `ActionType` | Transaction type: `QueryProfile`, `UpdatePTO`, or `InitiateOffboarding` |
| **Text** | `EmployeeEmail` | Corporate email address of the employee |
| **Number** | `RequestedDays` | Number of PTO days requested (0 if query only) |
| **Text** | `DepartureDate` | Proposed final working day for offboarding (empty if query) |

#### 2.3 Add Dataverse Row Lookup

1. Below the trigger, click **+** -> search for **Microsoft Dataverse** -> select **List rows**.
2. Configure parameters:
   * **Table name:** Select `Employee Lifecycle Records` (`contoso_employeelifecyclerecords`).
   * **Filter rows:** Enter OData filter query:
     ```text
     contoso_workemail eq '@{triggerBody()?['EmployeeEmail']}'
     ```
   * **Row count:** `1`
3. Click **+** -> search for **Condition** (Control).
4. Condition:
   * First value: `length(body('List_rows')?['value'])`
   * Operator: **is greater than**
   * Second value: `0`
5. *(If false: Return failure status indicating employee was not found in directory).*

#### 2.4 Add Switch Control for Action Types

Inside the **If yes** branch:
1. Click **+** -> search for **Switch** (Control).
2. **On:** Dynamic Content -> `triggerBody()?['ActionType']`.

##### Branch 1: Case `QueryProfile`
* Under this branch, add a **Compose** action named `Compose_QueryResult`:
  * Inputs: Set to JSON payload:
    ```json
    {
      "FullName": "@{first(body('List_rows')?['value'])?['contoso_fullname']}",
      "JobTitle": "@{first(body('List_rows')?['value'])?['contoso_jobtitle']}",
      "PTOBalance": @{first(body('List_rows')?['value'])?['contoso_ptobalancedays']},
      "LifecycleStatus": "@{first(body('List_rows')?['value'])?['contoso_lifecyclestatus@OData.Community.Display.V1.FormattedValue']}"
    }
    ```

##### Branch 2: Case `InitiateOffboarding`
1. Add action: **Update a row** (Microsoft Dataverse).
   * **Table name:** `Employee Lifecycle Records`
   * **Row ID:** `first(body('List_rows')?['value'])?['contoso_employeelifecyclerecordid']`
   * **Lifecycle Status:** Select `Departure Pending`
2. Add action: **Create an event (V4)** (Office 365 Outlook) or **Post message in chat or channel** (Teams):
   * **Post as:** Flow bot
   * **Post in:** Chat with Flow bot
   * **Recipient:** `first(body('List_rows')?['value'])?['contoso_manageremail']`
   * **Message:**
     ```html
     <h3>⚠️ Offboarding Alert: Employee Resignation Notice</h3>
     <p>An employee in your department has submitted an offboarding notice via Copilot Studio.</p>
     <ul>
       <li><strong>Employee:</strong> @{first(body('List_rows')?['value'])?['contoso_fullname']}</li>
       <li><strong>Departure Date:</strong> @{triggerBody()?['DepartureDate']}</li>
       <li><strong>Assigned IT Assets:</strong> @{first(body('List_rows')?['value'])?['contoso_assignedassets']}</li>
     </ul>
     <p>Please initiate asset recovery procedures with IT Operations.</p>
     ```

#### 2.5 Configure the Return Action

1. At the bottom of the flow, add **Return value(s) to Copilot Studio**:
2. Add the following 5 outputs:

| Output Type | Parameter Name | Value Expression |
| :--- | :--- | :--- |
| **Text** | `EmployeeName` | `first(body('List_rows')?['value'])?['contoso_fullname']` |
| **Text** | `JobTitle` | `first(body('List_rows')?['value'])?['contoso_jobtitle']` |
| **Number** | `PTOBalance` | `first(body('List_rows')?['value'])?['contoso_ptobalancedays']` |
| **Text** | `LifecycleStatus` | `first(body('List_rows')?['value'])?['contoso_lifecyclestatus@OData.Community.Display.V1.FormattedValue']` |
| **Text** | `ExecutionResult` | `'Completed Successfully'` |

3. Click **Save** and verify status is **On**.

---

### Phase 3: Configure Copilot Studio RAG Knowledge & HR Topics

In this phase, you will configure generative answers over the benefits handbook and build the HR conversational topic.

#### 3.1 Ground Copilot with HR Knowledge (RAG)

1. Open Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open `Contoso Enterprise Operations Agent`.
3. In the top navigation, click **Knowledge** -> click **+ Add knowledge**.
4. Choose **Files** (or **SharePoint**):
   * Click **Upload files** -> select `sample_data/Contoso_Benefits_Handbook.txt`.
   * Click **Add**.
5. Wait 2 minutes for vector indexing to complete. Verify the file status shows **Ready**.
6. Go to **Settings** -> **Generative AI** -> ensure **Use generative answers** is toggled **On**.

#### 3.2 Create Topic: Employee HR Concierge

1. Click **Topics** -> **+ Add a topic** -> **From blank**.
2. Rename topic to: `Employee HR Concierge`.
3. Add **Trigger phrases**:
   * `Check my HR profile`
   * `How many vacation days do I have left?`
   * `What is my PTO balance?`
   * `I need to submit my resignation`
   * `What are my onboarding tasks?`
4. Add **Call an action** node -> select `HR_Lifecycle_Orchestrator_Flow`:
   * `ActionType`: Set as value `'QueryProfile'`
   * `EmployeeEmail`: Bind to `System.User.Email` *(or use test email `sjenkins@contoso.com`)*
   * `RequestedDays`: `0`
   * `DepartureDate`: `""`
5. Add a **Condition** node beneath the action evaluating `Topic.LifecycleStatus`:
   * **Branch 1:** If `Topic.LifecycleStatus` equals `'Active Onboarding'` OR `Topic.LifecycleStatus` equals `'Pre-Boarding'`:
     * Add **Send a message**:
       ```text
       👋 Hello {Topic.EmployeeName}! Welcome to Contoso.
       Your current onboarding status is **{Topic.LifecycleStatus}**.
       Please ensure you complete your benefits elections within 30 days of hire.
       Your current available PTO balance is **{Topic.PTOBalance} days**.
       ```
   * **Branch 2 (All other statuses):**
     * Add **Send a message**:
       ```text
       Hello {Topic.EmployeeName}!
       You currently hold the role of **{Topic.JobTitle}**.
       Your current available Paid Time Off (PTO) balance is **{Topic.PTOBalance} days**.
       ```
6. Click **Save**.

---

### Phase 4: Hands-On Verification & Testing

#### 4.1 Test Case 1: Relational Employee Profile & PTO Query
1. Open the **Test your agent** canvas.
2. Enter: `How many vacation days do I have left?`
3. Verify the agent invokes `HR_Lifecycle_Orchestrator_Flow`.
4. **Expected Output:**
   > "Hello Sarah Jenkins! You currently hold the role of Senior DevOps Engineer. Your current available Paid Time Off (PTO) balance is 18 days."

#### 4.2 Test Case 2: Generative Answers / RAG Policy Grounding
1. In the test canvas, enter:
   ```text
   What is the 401(k) retirement match at Contoso, and what is the vesting schedule?
   ```
2. **Execution Observation:**
   * Notice that no custom dialog topic matched.
   * The agent automatically routes to **Conversational Boosting / Generative Answers**.
   * It inspects `Contoso_Benefits_Handbook.txt`.
3. **Expected Output:**
   > "Contoso matches 100% of employee contributions up to 5% of base compensation. Employer matching funds vest immediately (100% immediate vesting upon contribution date)."
   * Verify citations link to `Contoso_Benefits_Handbook.txt`.

---

### Phase 5: Troubleshooting Reference

| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| **Flow returns empty row in List rows** | OData syntax error or email case sensitivity. | Verify the OData filter reads: `contoso_workemail eq '@{triggerBody()?['EmployeeEmail']}'`. Ensure single quotes wrap the parameter. |
| **Generative answers returns "I don't know" for benefits questions** | File indexing not finished or content moderation set to strict without matching keywords. | In Knowledge tab, verify `Contoso_Benefits_Handbook.txt` shows green "Ready". In Settings -> Generative AI, set Content moderation to Medium. |
| **Lifecycle status displays number instead of label** | Dataverse Choice column returns integer code by default. | Use expression `...['contoso_lifecyclestatus@OData.Community.Display.V1.FormattedValue']` to return the human-readable text. |
