> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/GitHubOpsPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 5: Real-Time GitHub Engineering Operations Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the GitHub Engineering Operations cloud flow.

---

### 1. Preconditions Checklist

Before executing validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `Tbl_EngineeringMetrics` is seeded with test developer roster accounts (`linus@dev.com`, `grace@dev.com`).
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/GitHub/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_githubopsaudit` exists with columns `crd6a_eventtype`, `crd6a_repositoryname`, and choice outcomes.
4.  **Teams access:** A developer testing Team with an Engineering channel is configured.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: PR Opened Metric Increment | Dataverse Developer Roster empty; `linus@dev.com` has active PRs = 0. | Trigger Webhook with pull_request event, action opened. Include x-github-event header. | Header: `x-github-event: pull_request`<br>Payload: `{"action":"opened","pull_request":{"title":"Add User Profile","merged":false,"user":{"login":"linus"}},"repository":{"name":"webapp"}}` | 1. Flow routes to pull_request Case.<br>2. Dataverse `Tbl_EngineeringMetrics` for dev `linus` has `ActivePRsCount = 1`.<br>3. Teams channel posts PR opened notification card. | |
| **TC-002** | Happy Path: PR Merged Metric Adjustments | Developer `linus` has `ActivePRsCount = 1` and `MergedPRsCount = 0`. | Trigger Webhook with pull_request event, action closed, merged true. | Header: `x-github-event: pull_request`<br>Payload: `{"action":"closed","pull_request":{"title":"Add User Profile","merged":true,"user":{"login":"linus"}},"repository":{"name":"webapp"}}` | 1. Dataverse `ActivePRsCount` decrements to 0.<br>2. Dataverse `MergedPRsCount` increments to 1.<br>3. Teams channel posts PR merged notification card. | |
| **TC-003** | Happy Path: Issues Ingestion Metric Increment | Dataverse Developer Roster seeded; issues count = 0. | Trigger Webhook with issues event, action opened. | Header: `x-github-event: issues`<br>Payload: `{"action":"opened","issue":{"number":101,"title":"Database deadlock exception","user":{"login":"grace"}},"repository":{"name":"webapp"}}` | 1. Dataverse `Tbl_EngineeringMetrics` for dev `grace` has `OpenedIssuesCount = 1`.<br>2. Teams channel posts issue alert card. | |
| **TC-004** | Boundary Path: Unregistered Event Default Bypass | Webhook receiver gets star event. | Trigger Webhook with star event header. | Header: `x-github-event: star`<br>Payload: `{"action":"created","sender":{"login":"linus"}}` | 1. Switch routes to Default branch.<br>2. Dataverse developer roster remains unchanged.<br>3. Dataverse registers outcome status `Ignored`. | |
| **TC-005** | Boundary Path: Runtime Try-Catch Audit | Dataverse repository connection offline. | Trigger Webhook with offline Dataverse repository status. | Header: `x-github-event: issues`<br>Payload: `{"action":"opened","issue":{"number":101,"title":"Deadlock","user":{"login":"grace"}}}` | 1. Dataverse OData filter query fails.<br>2. Flow switches to Catch scope.<br>3. Diagnostics written to `git_failures.txt`.<br>4. Dataverse registers outcome `Error`. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `DevOpsRoster` (`crd6a_devopsroster`) and verify PR counters:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-001 PR Opened) |
| :--- | :--- | :--- | :--- |
| **DevEmail** | `crd6a_devemail` | Single Line of Text | `octocat@dev.com` |
| **ActivePRsCount** | `crd6a_activeprscount` | Whole Number | Incremented by `1` |
| **MergedPRsCount** | `crd6a_mergedprscount` | Whole Number | `0` (or prior baseline) |


#### 3.2 Verification of Teams Channel Notifications
1.  Open Microsoft Teams.
2.  Navigate to your testing Channel.
3.  Verify that:
    *   PR opened notification exists for `Feature/User-Auth` repository.
    *   PR merged notification exists for developer `linus`.
    *   Issue opened notification exists for ticket `101`.

#### 3.3 Verification of Dataverse Audit Rows
1.  Open the Power Apps Maker Portal.
2.  Navigate to table `GitHubOpsAudits`.
3.  Verify that a compliance audit row exists for the `star` event check with Status = **Ignored**.

#### 3.4 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/GitHub/SyncLogs/`.
2.  Open file `git_failures.txt`.
3.  Verify that a timestamped crash log entry exists matching `TC-005`.

#### 3.5 Compiler Flow Checker Verification
1.  Open the flow designer.
2.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
