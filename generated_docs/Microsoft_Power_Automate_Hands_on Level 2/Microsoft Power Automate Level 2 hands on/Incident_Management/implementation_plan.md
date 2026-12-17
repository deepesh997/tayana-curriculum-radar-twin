> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/ProductionIncidentPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 6: Real-Time Production Incident Management Platform

This guide walks you through building an automated Production Incident Management Platform. You will execute database script installations, configure Dataverse audit columns, create an event-driven flow triggered by monitoring system webhooks, branch ticket assignments by severity, post channel alerts to Teams, configure timed delay SLA checks, re-query database states, and escalate breaches.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `Incidents` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/Incidents/SyncLogs`.

---

### Step 2: Provision Dataverse Production Incident Table

Create the Dataverse table to record incident tickets, severity, assigned engineers, and resolution states.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the sidebar -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `ProductionIncident`
    *   **Schema name:** `crd6a_productionincident`
    *   Click **Save**.
4.  Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **IncidentID** | `crd6a_incidentid` | Single Line of Text | Incident ticket ID |
| **Source** | `crd6a_source` | Single Line of Text | Monitoring source (e.g. Datadog, Prometheus) |
| **Severity** | `crd6a_severity` | Choice | `P1`, `P2`, `P3`, `P4` |
| **Description** | `crd6a_description` | Multiple Lines of Text | Incident summary details |
| **AssignedEngineer** | `crd6a_assignedengineer` | Single Line of Text | On-call engineer email |
| **IncidentStatus** | `crd6a_incidentstatus` | Choice | `Active`, `Investigating`, `Resolved`, `Escalated` |
| **CreatedDate** | `crd6a_createddate` | Date and Time | Alert creation time |

5.  Click **Save Table**.

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure parameters:
    *   **Display name:** `IncidentEscalationAudit`
    *   **Schema name:** `crd6a_incidentescalationaudit`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **IncidentID Column:** Click **+ New column** -> Name: `IncidentID` -> Type: **Single line of text** -> click **Save**.
    *   **AssignedManager Column:** Click **+ New column** -> Name: `AssignedManager` -> Type: **Single line of text** -> click **Save**.
    *   **EscalationStatus Column:** Click **+ New column** -> Name: `EscalationStatus` -> Type: **Choice**.
        *   Create choices: `Normal`, `Escalated`, `Error`.
        *   Default value: `Normal`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and HTTP Request Webhook Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Instant**.
4.  Configure flow parameters:
    *   **Flow name:** `ProductionIncidentPipeline`
    *   **Trigger:** Search and select **When an HTTP request is received - Request**.
5.  Click **Create**.
6.  Rename the trigger card to: `ReceiveIncidentWebhook`.
7.  **Request Body JSON Schema:** Paste the schema below:
    ```json
    {
        "type": "object",
        "properties": {
            "IncidentID": { "type": "string" },
            "Source": { "type": "string" },
            "Severity": { "type": "string" },
            "Description": { "type": "string" }
        },
        "required": ["IncidentID", "Source", "Severity", "Description"]
    }
    ```
8.  Click **Save** to generate the unique HTTP POST URL.

---

### Step 5: Configure JSON Parsing & Initial Dataverse Ingestion

1.  Click **+ New step** -> search for and select **Parse JSON - Data Operations**. Rename card to: `ParseIncidentJSON`.
    *   **Content:** Select **Body** dynamic content from `ReceiveIncidentWebhook`.
    *   **Schema:** Click **Use sample payload to generate schema** -> paste the JSON below and click **Done**:
        ```json
        {
            "IncidentID": "INC-808",
            "Source": "DatabaseServer",
            "Severity": "Critical",
            "Description": "CPU Overage breach > 98%"
        }
        ```
2.  Click **+ New step** -> search for and select **Add a new row - Microsoft Dataverse**. Rename card to: `CreateDataverseTicket`.
    *   Select Server, Database, Table `crd6a_productionincident`.
    *   **IncidentID:** `IncidentID` dynamic token.
    *   **Source:** `Source` dynamic token.
    *   **Severity:** `Severity` dynamic token.
    *   **Description:** `Description` dynamic token.
    *   **IncidentStatus:** Type `New`.
    *   **AssignedEngineer:** Type `Unassigned`.

---

### Step 6: Configure Severity Classification Routing

1.  Click **+ New step** -> search for and select **Condition - Control**. Rename card to: `ClassifySeverity`.
2.  **Condition:**
    *   **Left Value:** `Severity` dynamic token from `ParseIncidentJSON`.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `Critical`.

#### Branch 6.1: [If No (Standard Severity Queue Path)]
Inside the **If no** container:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `AssignStandardEngineer`.
    *   Select server, database, table `crd6a_productionincident`.
    *   **Row ID:**
        > **Critical Rule:** Row ID must be the record primary GUID:
        `outputs('CreateDataverseTicket')?['body/crd6a_productionincidentid']` (or select ProductionIncident unique identifier from `CreateDataverseTicket`).
    *   **AssignedEngineer:** Type `Queue Engineer`.
2.  Add action: **Post message in a chat or channel - Microsoft Teams**. Rename to: `PostStandardAlertToTeams`.
    *   **Post as:** Select **Flow bot**.
    *   **Post in:** Select **Channel**. Specify Team and Channel.
    *   **Message:** Type: `Standard incident logged: Ticket @{body('ParseIncidentJSON')?['IncidentID']} is assigned to Queue Engineer.`

#### Branch 6.2: [If Yes (Critical On-Call Path)]
Inside the **If yes** container:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `AssignCriticalEngineer`.
    *   Select server, database, table `crd6a_productionincident`.
    *   **Row ID:** `outputs('CreateDataverseTicket')?['body/crd6a_productionincidentid']`.
    *   **AssignedEngineer:** Type `On-Call Lead`.
2.  Add action: **Post message in a chat or channel - Microsoft Teams**. Rename to: `PostCriticalAlertToTeams`.
    *   **Post as:** Select **Flow bot**.
    *   **Post in:** Select **Channel**. Specify Team and Channel.
    *   **Message:** Type: `CRITICAL OUTAGE DETECTED: Ticket @{body('ParseIncidentJSON')?['IncidentID']} is assigned to On-Call Lead. SLA timer initiated.`
3.  Add action: **Delay - Schedule**. Rename to: `StartSLATimer`.
    *   **Count:** Type `30`.
    *   **Unit:** Select **Second**. (Simulates a production 30-minute SLA).
4.  Add action: **Get row (V2) - Microsoft Dataverse**. Rename to: `CheckTicketResolutionState`.
    *   Select server, database, table `crd6a_productionincident`.
    *   **Row ID:** `outputs('CreateDataverseTicket')?['body/crd6a_productionincidentid']`.
5.  Add action: **Condition - Control**. Rename to: `EvaluateResolutionState`.
    *   **Left Value:** `IncidentStatus` dynamic content from `CheckTicketResolutionState`.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `New`.

##### Sub-Branch 6.2.1: [If Yes (SLA Breach Escalation Path)]
Inside **If yes** of resolution check:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `MarkIncidentEscalated`.
    *   Select table `crd6a_productionincident`.
    *   **Row ID:** `outputs('CreateDataverseTicket')?['body/crd6a_productionincidentid']`.
    *   Set `IncidentStatus` to `Escalated`.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterEscalationAudit`.
    *   Select Table `IncidentEscalationAudits`.
    *   **IncidentID:** `IncidentID` dynamic token.
    *   **AssignedManager:** Type `Operations Lead`.
    *   **EscalationStatus:** Select **Escalated**.
    *   **ActionTimestamp:** Expression: `utcNow()`.
3.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `EscalateToManagement`.
    *   **To:** Type your manager or IT alert email.
    *   **Subject:** `CRITICAL SLA BREACH: Incident @{body('ParseIncidentJSON')?['IncidentID']} Escalated`.
    *   **Body:** `Incident ID @{body('ParseIncidentJSON')?['IncidentID']} has breached SLA limits. Assigned Engineer: On-Call Lead. Status is Escalated.`

##### Sub-Branch 6.2.2: [If No (Resolved Path)]
Inside **If no** of resolution check:
1.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterResolvedAudit`.
    *   Select Table `IncidentEscalationAudits`. Map IncidentID. Set EscalationStatus to **Normal**.

---

### Step 7: Configure Try-Catch Exception Scope

1.  **Below the outer `ClassifySeverity` condition block**, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/Incidents/SyncLogs/incident_failures.txt`.
    *   **File Content:** Expression:
        `concat('Incident Pipeline Error - TicketID: ', body('ParseIncidentJSON')?['IncidentID'], ' - Timestamp: ', utcNow(), decodeUriComponent('%0A'))`
3.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterSystemErrorAudit`.
    *   Select Table `IncidentEscalationAudits`. Map IncidentID. Set EscalationStatus to **Error**.
4.  **Configure Run After (Critical Configuration):**
    *   Click the three dots (`...`) on `Catch_Exception_Scope` -> select **Configure run after**.
    *   ❌ **UNCHECK "is successful"** *(Ensures exception logger does not run on normal executions)*.
    *   ✅ **CHECK "has failed"**
    *   ✅ **CHECK "is skipped"**
    *   ✅ **CHECK "has timed out"**
    *   Click **Done**.

---

### Step 8: Test and Verify the Workflow

1.  Click **Save** in the top-right corner.
2.  Click **Test** -> select **Manually** -> click **Test**.
3.  Trigger webhook using Postman or curl:
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"IncidentID":"INC-900","Source":"Webserver","Severity":"Critical","Description":"502 Bad Gateway"}' "YOUR_HTTP_POST_URL"
    ```
4.  **Simulate SLA Breach (Escalation Path):** Leave the database ticket alone during the 30-second delay. Verify that:
    *   The delay pauses the flow.
    *   The second status check finds the status is still `New`.
    *   The flow updates Dataverse to `Escalated`.
    *   Outlook delivers the escalation notice.
    *   Dataverse logs the audit entry.
5.  **Simulate Resolution (Normal Path):** Trigger the flow again with ID `INC-901`. During the 30-second delay, open your database console and manually resolve the ticket:
    **Table Definition (`crd6a_productionincident`):**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **UPDATE** | `crd6a_update` | Single Line of Text | Dataverse attribute |

    *   Wait for the 30-second delay to complete.
    *   Verify that the flow re-queries Dataverse, detects that status is not `New`, and exits without triggering the email alert.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Delay action fails: Timeout** | Delay count value contains unsupported units or format parameters. | Ensure Delay count is set to `30` and **Unit** is selected as `Second` from the dropdown. |
| **Get row (V2) fails: RowNotFound** | OData lookup is trying to search for the record before the initial Dataverse write is completed. | Verify that the `Get row (V2)` card is configured to execute *after* the delay, giving the database ample time to complete the transaction. |
| **Teams action fails: ChannelNotFound** | The specified Channel ID does not exist or was renamed in MS Teams. | Check the Teams connector configuration parameter, re-selecting the Team and Channel IDs directly from the dropdown fields. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 6: Real-Time Production Incident Management Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **ClassifySeverity (Condition)** | `Condition Expression` | `equals(body('ParseIncidentJSON')?['Severity'], 'Critical')` | Tests if incoming incident alert has 'Critical' severity requiring P1 war room routing. |
| **AssignCriticalEngineer (Dataverse Update row)** | `Record ID` | `outputs('CreateDataverseTicket')?['body/crd6a_productionincidentid']` | References the primary key GUID of the newly created production incident record. |
| **EvaluateResolutionState (Condition)** | `Condition Expression` | `equals(outputs('CheckTicketResolutionState')?['body/crd6a_incidentstatus'], 878550000)` | Checks if incident status is still 'New / Active' (878550000) after SLA timeout countdown. |
| **RegisterEscalationAudit (Dataverse)** | `crd6a_actiontimestamp` | `utcNow()` | Logs exact timestamp when unacknowledged incident was escalated to executive management. |

#### 💡 How to Enter Expressions in Power Automate Maker Portal
1. Click on the action input field or parameter where the expression is required.
2. In the dynamic content popup menu that appears on the right side, switch from **Dynamic content** to the **Expression** tab (`fx`).
3. Type or paste the exact formula string shown in the table above **WITHOUT** typing an `@` sign at the beginning (Power Automate automatically handles the `@` prefix).
4. Click **OK** or **Add** to insert the pink expression token into the input parameter.
5. For text fields combining plain text and expressions (e.g. email bodies or subject lines), type your text directly in the box and insert dynamic tokens inline using the syntax `@Ellipsis`.

#### ⚠️ Critical Expression Gotchas & Rules
* **OData Filter String Literals:** In Dataverse `$filter` expressions, string comparisons **must be enclosed in single quotes** (e.g. `crd6a_category eq '@Ellipsis'`). Numeric comparisons (such as status codes or integer counts) must **never** be quoted (e.g. `crd6a_ticketstatus eq 878550000`).
* **Lowercased Schema Names:** Always use the lowercase schema name (e.g. `crd6a_category`), never user-facing display names (`Category`).
* **Safe Navigation Operator (`?`):** Always include `?` before indexing JSON keys (e.g. `body('ParseJSON')?['Field']`) to prevent flow crashes when an optional property is null.
* **Timestamp Comparisons:** For date calculations, convert date strings to integer ticks using `ticks(timestamp_string)`. One tick equals 100 nanoseconds (10,000,000 ticks = 1 second; 36,000,000,000 ticks = 1 hour).
