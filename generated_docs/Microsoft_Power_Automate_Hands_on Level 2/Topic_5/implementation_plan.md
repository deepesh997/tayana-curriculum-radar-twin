> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/GitHubOpsPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 5: Real-Time GitHub Engineering Operations Platform

This guide walks you through building an automated GitHub Engineering Operations Platform. You will execute database script installations, configure Dataverse audit columns, create an event-driven flow triggered by incoming GitHub webhook POST streams, extract request headers, branch paths using Switch blocks (Pull Requests, Issues, Releases), increment developer metrics in Microsoft Dataverse, log compliance audits, and post announcement cards to Microsoft Teams.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `GitHub` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/GitHub/SyncLogs`.

---

### Step 2: Provision Dataverse DevOps Roster & GitHub Audit Tables

Create the Dataverse tables to represent the developer engineering roster and repository audit logs.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the sidebar -> click **+ New table** -> select **New table**.
3.  **Table 1: Developer Roster (`crd6a_devopsroster`):**
    *   **Display name:** `DevOpsRoster`
    *   **Schema name:** `crd6a_devopsroster`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **RosterID** | `crd6a_rosterid` | Single Line of Text | Developer ID |
| **DevName** | `crd6a_devname` | Single Line of Text | Developer name |
| **DevEmail** | `crd6a_devemail` | Single Line of Text | Developer email |
| **ActivePRsCount** | `crd6a_activeprscount` | Whole Number | Open pull requests count |
| **MergedPRsCount** | `crd6a_mergedprscount` | Whole Number | Merged pull requests count |
| **OpenedIssuesCount** | `crd6a_openedissuescount` | Whole Number | Open issues count |

    *   Click **Save Table**.

4.  **Table 2: GitHub Audit Logs (`crd6a_githubauditlogs`):**
    *   Click **+ New table** -> select **New table**.
    *   **Display name:** `GitHubAuditLogs`
    *   **Schema name:** `crd6a_githubauditlogs`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **EventID** | `crd6a_eventid` | Single Line of Text | Inbound event ID |
| **EventType** | `crd6a_eventtype` | Single Line of Text | Event type (`pull_request`, `issues`, `release`) |
| **Action** | `crd6a_action` | Single Line of Text | Action taken (`opened`, `closed`, `published`) |
| **Repository** | `crd6a_repository` | Single Line of Text | Repository full name |
| **Actor** | `crd6a_actor` | Single Line of Text | GitHub username |
| **Timestamp** | `crd6a_timestamp` | Date and Time | Event occurrence timestamp |

    *   Click **Save Table**.

5.  **Seed Developer Roster Data:**
    *   In the table view for `DevOpsRoster`, add developer records:

| RosterID | DevName | DevEmail | ActivePRsCount | MergedPRsCount | OpenedIssuesCount |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DEV-001` | Sarah Connor | sconnor@cyberdyne.io | 2 | 14 | 3 |
| `DEV-002` | John Doe | jdoe@matrixdev.org | 5 | 8 | 1 |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure parameters:
    *   **Display name:** `GitHubOpsAudit`
    *   **Schema name:** `crd6a_githubopsaudit`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **EventType Column:** Click **+ New column** -> Name: `EventType` -> Type: **Single line of text** -> click **Save**.
    *   **RepositoryName Column:** Click **+ New column** -> Name: `RepositoryName` -> Type: **Single line of text** -> click **Save**.
    *   **ActionTimestamp Column:** Click **+ New column** -> Name: `ActionTimestamp` -> Type: **Date and time** -> click **Save**.
    *   **Status Column:** Click **+ New column** -> Name: `Status` -> Type: **Choice**.
        *   Create choices: `Logged`, `Ignored`, `Error`.
        *   Default value: `Logged`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and Webhook Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Instant**.
4.  Configure flow parameters:
    *   **Flow name:** `GitHubOpsPipeline`
    *   **Trigger:** Search and select **When an HTTP request is received - Request**.
5.  Click **Create**.
6.  Rename trigger card to: `ReceiveGitHubWebhook`. (Leave the JSON schema field empty to accept dynamic event types).

---

### Step 5: Extract GitHub Event Header

To determine the incoming event type, extract the custom HTTP request header value.

1.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `ExtractGitHubEventHeader`.
2.  **Inputs (Expression):** Type the header extraction formula:
    ```text
    triggerOutputs()?['headers']?['x-github-event']
    ```

---

### Step 6: Configure the Event Router Switch Block

1.  Click **+ New step** -> search for and select **Switch - Control**. Rename card to: `RouteGitHubEvent`.
2.  **On:** Select **Outputs** dynamic token from `ExtractGitHubEventHeader`.
3.  Configure case branches:

#### Branch 6.1: [Case pull_request]
*   Type value: `pull_request`
1.  Click **Add an action** -> select **Parse JSON - Data Operations**. Rename card to: `ParsePRPayload`.
    *   **Content:** Select **Body** dynamic content from `ReceiveGitHubWebhook`.
    *   **Schema:** Paste the JSON schema below:
        ```json
        {
            "type": "object",
            "properties": {
                "action": { "type": "string" },
                "number": { "type": "integer" },
                "pull_request": {
                    "type": "object",
                    "properties": {
                        "title": { "type": "string" },
                        "merged": { "type": "boolean" },
                        "user": {
                            "type": "object",
                            "properties": { "login": { "type": "string" } }
                        }
                    }
                },
                "repository": {
                    "type": "object",
                    "properties": { "name": { "type": "string" } }
                }
            }
        }
        ```
2.  Click **Add an action** -> select **List rows - Microsoft Dataverse**. Rename card to: `QueryPRDeveloper`.
    *   Select Server, Database, Table `crd6a_devopsroster`.
    *   **Filter Query:** Type (use lowercase logical name, e.g. `crd6a_devemail`):
        ```text
        crd6a_devemail eq '@{body('ParsePRPayload')?['pull_request']?['user']?['login']}@dev.com'
        ```
3.  Click **Add an action** -> select **Compose - Data Operations**. Rename card to: `GetPRDeveloperRow`.
    *   **Inputs:** Expression: `first(outputs('QueryPRDeveloper')?['body/value'])`.
4.  Click **Add an action** -> select **Condition - Control**. Rename card to: `CheckPRAction`.
    *   **Condition:** Left Value: `action` dynamic token from `ParsePRPayload`. Operator: **is equal to**. Right Value: Type `opened`.
    *   **If Yes (PR Opened):**
        *   Add action: **Update a row - Microsoft Dataverse**. Rename to: `IncrementActivePRs`.
            > **Critical Rule:** Row ID must be the record primary GUID:
            **Row ID:** `outputs('GetPRDeveloperRow')?['crd6a_devopsrosterid']` (or select DevOpsRoster unique identifier). Set `ActivePRsCount` to expression:
            `add(int(outputs('GetPRDeveloperRow')?['ActivePRsCount']), 1)`
        *   Add action: **Post message in a chat or channel - Teams**. Rename to: `PostPROpenedToTeams`. Message: `PR Opened by @{body('ParsePRPayload')?['pull_request']?['user']?['login']} in Repo @{body('ParsePRPayload')?['repository']?['name']}. Title: @{body('ParsePRPayload')?['pull_request']?['title']}.`
    *   **If No (Check if PR Merged):**
        *   Add action: **Condition - Control**. Rename to: `CheckPRMerged`. Left: `merged` from `ParsePRPayload`. Operator: **is equal to**. Right (expression): `true`.
        *   *If Yes (Merged):*
            *   Add action: **Update a row - Microsoft Dataverse**. Rename to: `DecrementActiveIncrementMerged`.
                **Row ID:** `outputs('GetPRDeveloperRow')?['crd6a_devopsrosterid']`. Set `ActivePRsCount` to `sub(int(outputs('GetPRDeveloperRow')?['ActivePRsCount']), 1)`. Set `MergedPRsCount` to `add(int(outputs('GetPRDeveloperRow')?['MergedPRsCount']), 1)`.
            *   Add action: **Post message in a chat or channel - Teams**. Rename to: `PostPRMergedToTeams`. Message: `PR Merged by @{body('ParsePRPayload')?['pull_request']?['user']?['login']}.`
5.  Click **Add an action** -> select **Add a new row - Microsoft Dataverse**. Rename card to: `LogPRCheckHistory`.
    *   Select Table `Tbl_GitHubAuditLogs`. Map EventID (expression `concat('EVT-', guid())`), EventType `pull_request`, Action (`action`), Repository (`name`), Actor (`login`).
6.  Click **Add an action** -> select **Add a new row - Dataverse**. Rename card to: `RegisterPROpsAudit`. Set table `GitHubOpsAudits`. Map EventType `pull_request`, RepositoryName (`name`), Status `Logged`, ActionTimestamp `utcNow()`.

#### Branch 6.2: [Case issues]
*   Type value: `issues`
1.  Add action: **Parse JSON**. Rename to: `ParseIssuesPayload`. Ingest webhook body. Use schema:
    ```json
    {
        "type": "object",
        "properties": {
            "action": { "type": "string" },
            "issue": {
                "type": "object",
                "properties": {
                    "number": { "type": "integer" },
                    "title": { "type": "string" },
                    "user": {
                        "type": "object",
                        "properties": { "login": { "type": "string" } }
                    }
                }
            },
            "repository": {
                "type": "object",
                "properties": { "name": { "type": "string" } }
            }
        }
    }
    ```
2.  Add action: **Get rows (V2)**. Rename to: `QueryIssueDeveloper`. Filter on `DevEmail eq '<login>@dev.com'`.
3.  Add action: **Compose**. Rename to: `GetIssueDeveloperRow`. `first(...)`.
4.  Add action: **Condition**. Check if `action` is equal to `opened`.
    *   *If Yes:*
        *   Add action: **Update row (V2)**. Rename to: `IncrementOpenedIssues`. Row ID maps to RosterID. Set `OpenedIssuesCount` to `add(int(outputs('GetIssueDeveloperRow')?['OpenedIssuesCount']), 1)`.
        *   Add action: **Teams - Post message**. Rename to: `PostIssueOpenedToTeams`.
5.  Add action: **Insert row (V2)** and **Dataverse - Add a new row** to log audit entries.

#### Branch 6.3: [Case release]
*   Type value: `release`
1.  Add action: **Parse JSON** to extract release payloads.
2.  Add action: **Teams - Post message** to announce the deployment.
3.  Add action: **Dataverse Insert** and **Dataverse Log** to log auditing parameters.

#### Branch 6.4: [Default Case]
1.  Add action: **Add a new row - Dataverse**. Rename to: `RegisterIgnoredOpsAudit`. Set table `GitHubOpsAudits`, Status to **Ignored**.

---

### Step 7: Configure Try-Catch Exception Scope

1.  **Below the outer `RouteGitHubEvent` Switch block**, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/GitHub/SyncLogs/git_failures.txt`.
    *   **File Content:** Expression:
        `concat('GitHub Pipeline Error - Date: ', utcNow(), decodeUriComponent('%0A'))`
3.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterSystemErrorAudit`. Set Status to **Error**.
4.  **Configure Run After (Critical Configuration):**
    *   Click the three dots (`...`) on `Catch_Exception_Scope` -> select **Configure run after**.
    *   ❌ **UNCHECK "is successful"** *(Ensures exception scope does not trigger on successful runs)*.
    *   ✅ **CHECK "has failed"**
    *   ✅ **CHECK "is skipped"**
    *   ✅ **CHECK "has timed out"**
    *   Click **Done**.

---

### Step 8: Test and Verify the Workflow

1.  Click **Save** in the top-right corner.
2.  Click **Test** -> select **Manually** -> click **Test**.
3.  **Simulate Webhook Trigger:** Use curl to POST a mock pull request payload, specifying the custom header `x-github-event`:
    ```bash
    curl -X POST -H "Content-Type: application/json" -H "x-github-event: pull_request" -d '{"action":"opened","number":1,"pull_request":{"title":"Feature/User-Auth","merged":false,"user":{"login":"linus"}},"repository":{"name":"kernel"}}' "YOUR_HTTP_POST_URL"
    ```
4.  Verify the flow run:
    *   Verify the `ExtractGitHubEventHeader` outputs `pull_request`.
    *   Verify `RouteGitHubEvent` switches to Case `pull_request`.
    *   Verify Dataverse table `crd6a_devopsroster` for developer `linus@dev.com` increments `ActivePRsCount` to `1`.
    *   Verify MS Teams General channel receives the open notification.
5.  **Simulate PR Merge:** Trigger the webhook again with action set to `closed` and merged set to `true`:
    ```bash
    curl -X POST -H "Content-Type: application/json" -H "x-github-event: pull_request" -d '{"action":"closed","number":1,"pull_request":{"title":"Feature/User-Auth","merged":true,"user":{"login":"linus"}},"repository":{"name":"kernel"}}' "YOUR_HTTP_POST_URL"
    ```
    *   Verify that `ActivePRsCount` drops to `0` and `MergedPRsCount` increments to `1`.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Trigger fails: 400 Bad Request** | The payload did not specify headers, or custom header `x-github-event` is missing. | Verify that the HTTP POST request client specifies the custom header: key `x-github-event` and value (e.g. `pull_request`). |
| **Dataverse OData filter query fails: DevEmail not found** | GitHub login handle is not mapped correctly in the Dataverse developer roster email list. | Ensure that you have seeded the Dataverse table `crd6a_devopsroster` with DevEmail matching the structure: `<GitHub_Username>@dev.com`. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 5: Real-Time GitHub Engineering Operations Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **ExtractGitHubEventHeader (Compose)** | `Inputs` | `triggerOutputs()['headers']?['x-github-event']` | Extracts the GitHub webhook event type header (e.g. 'pull_request', 'release', 'issues'). |
| **RouteGitHubEvent (Switch)** | `On Value` | `outputs('ExtractGitHubEventHeader')` | Directs flow execution into specific cases matching the extracted GitHub event header. |
| **QueryPRDeveloper (Dataverse)** | `Filter rows ($filter)` | `crd6a_devemail eq '@{body('ParsePRPayload')?['pull_request']?['user']?['email']}'` | OData filter locating developer record in DevOps roster by author email. |
| **IncrementActivePRs (Dataverse Update row)** | `crd6a_activeprscount` | `add(int(outputs('GetPRDeveloperRow')?['crd6a_activeprscount']), 1)` | Increments developer active PR count by 1 upon new pull request opening. |
| **LogGitHubOpsAudit (Dataverse)** | `crd6a_actiontimestamp` | `utcNow()` | Timestamps GitHub event processing in the DevOps compliance audit table. |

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
