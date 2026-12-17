# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 5: Real-Time GitHub Engineering Operations Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/GitHubOpsPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time GitHub Engineering Operations Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a low-latency, event-driven **GitHub Engineering Operations Platform** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by GitHub webhook events (HTTP Request trigger) that extracts request header properties (`x-github-event`), routes processing pathways using a Switch block (Pull Requests, Issues, Releases), queries and increments team productivity KPIs in Microsoft Dataverse environment tables, logs event audits, and posts structured announcement cards to MS Teams developer channels.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/GitHub/SyncLogs/` to capture run exceptions.
    *   Triggering the flow dynamically using an HTTP POST webhook exposed to GitHub repository settings.
    *   Extracting custom HTTP request headers (`x-github-event`) dynamically inside expressions.
    *   Parsing multi-structure JSON bodies using the **Parse JSON** card.
    *   Provisioning two Microsoft Dataverse tables: `Tbl_EngineeringMetrics` (developer KPIs) and `Tbl_GitHubAuditLogs` (historical logs).
    *   Routing logical execution branches using a **Switch** control block based on the header value (`pull_request`, `issues`, `release`).
    *   Executing Dataverse repository incremental updates: adding to active PR counts, merged PR counts, and issue counts.
    *   Creating audit rows in Dataverse table `crd6a_githubopsaudit` to record events.
    *   Posting structured notifications to Microsoft Teams engineering channels using Teams connectors.
    *   Integrating Try/Catch scopes to log run failures.
*   **Out of Scope:**
    *   Creating automated git code branching or branch merging routines.
    *   Integrating third-party code validation tools (SonarQube API triggers).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate Premium, OneDrive, and Teams.
*   Access to an active Microsoft Dataverse environment.
*   A free personal GitHub account to configure webhooks.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Real-Time Activity Monitoring | GitHub updates (PRs, Issues, Releases) must propagate to operations metrics systems instantly to evaluate team performance. | High |
| **BRD-002** | Automated Metrics Calculations | Dev contributions (merged PRs, active tickets) must update automatically in team rosters to eliminate manual logs. | High |
| **BRD-003** | Operations Event Audit Ledger | All repository events must write to CRM registers (Dataverse) to provide audit metrics for product managers. | High |
| **BRD-004** | Immediate Teams Visibility | Development squads must receive immediate channel updates containing commit and issue links. | High |
| **BRD-005** | Solution Configuration Security | Webhook paths and database credentials must remain secure and managed via solution ALM parameters. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Header Extracting Engine | Extracts event-type strings dynamically from HTTP request headers. | High |
| **PRD-002** | Event Routing Switch | branches operations to handle distinct JSON payload structures dynamically. | High |
| **PRD-003** | Teams Announcer Bot | Formats and posts markdown notifications to targeted engineering chats. | High |
| **PRD-004** | Solution ALM Package | Packages variables to ensure safe environment promotions. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | HTTP Trigger | The flow shall expose a POST endpoint to receive GitHub webhook alerts. | High |
| **FR-002** | Header Parse | The flow shall extract the value of HTTP header `x-github-event`. | High |
| **FR-003** | Event Switch | The flow shall switch paths on: `pull_request`, `issues`, or `release`. | High |
| **FR-004** | PR Open Path | If `pull_request` and action is `opened`, increment Dataverse developer `ActivePRsCount`. | High |
| **FR-005** | PR Merge Path | If `pull_request` and action is `closed` (merged = true), increment `MergedPRsCount`. | High |
| **FR-006** | Issues Path | If `issues` and action is `opened`, increment developer `OpenedIssuesCount`. | High |
| **FR-007** | Release Path | If `release` and action is `published`, post an announcement card to Teams. | High |
| **FR-008** | Dataverse Log | The flow shall insert a row in `Tbl_GitHubAuditLogs` for every processed event. | High |
| **FR-009** | Teams alerts | The flow shall post details (PR title, dev name, repository) to MS Teams. | High |
| **FR-010** | Dataverse Log | The flow shall log event statistics (type, repository, timestamp) to Dataverse. | High |
| **FR-011** | Try-Catch Log | If errors occur, the flow shall log diagnostics to OneDrive log files. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Webhook extraction, switch routing, and database updates must run under 5 seconds. | Execution tracking |
| **NFR-002** | Reliability | The switch block must handle unregistered events (Default case) gracefully without throwing errors. | Default case check |
| **NFR-003** | Security | GitHub client secrets must be verified via solution parameters. | Solutions review |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse DevOps Roster & GitHub Audit Schemas):**
    *   **Table 1: Developer Roster (`crd6a_devopsroster`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **RosterID** | `crd6a_rosterid` | Single Line of Text | Engineer ID |
| **DevName** | `crd6a_devname` | Single Line of Text | Developer full name |
| **DevEmail** | `crd6a_devemail` | Single Line of Text | Notification email |
| **ActivePRsCount** | `crd6a_activeprscount` | Whole Number | Open PR metric |
| **MergedPRsCount** | `crd6a_mergedprscount` | Whole Number | Completed PR metric |
| **OpenedIssuesCount** | `crd6a_openedissuescount` | Whole Number | Assigned issues |

    *   **Table 2: GitHub Audit Logs (`crd6a_githubauditlogs`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **EventID** | `crd6a_eventid` | Single Line of Text | Webhook delivery GUID |
| **EventType** | `crd6a_eventtype` | Single Line of Text | GitHub event header value |
| **Action** | `crd6a_action` | Single Line of Text | Action verb |
| **Repository** | `crd6a_repository` | Single Line of Text | Target repo |
| **Actor** | `crd6a_actor` | Single Line of Text | User handle |
| **Timestamp** | `crd6a_timestamp` | Date and Time | Ingest timestamp |

    *   **Developer Roster Seed Data:**

| RosterID | DevName | DevEmail | ActivePRsCount | MergedPRsCount | OpenedIssuesCount |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DEV-001` | Sarah Connor | sconnor@cyberdyne.io | 2 | 14 | 3 |
| `DEV-002` | John Doe | jdoe@matrixdev.org | 5 | 8 | 1 |

*   **TR-002 (Dataverse Schema - `crd6a_githubopsaudit`):**
    *   Entity System Name: `crd6a_githubopsaudit`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_eventtype` (text), `crd6a_repositoryname` (text), `crd6a_status` (Choice: `Logged`, `Ignored`, `Error`), `crd6a_actiontimestamp` (Date and time).

*   **TR-003 (Header Extraction Expression):**
    *   Expression to extract event header: `triggerOutputs()?['headers']?['x-github-event']`

*   **TR-004 (Inbound JSON schemas):**
    *   Since different events have different schemas, we will parse the payload dynamically using OData selectors or separate Parse JSON actions inside Switch cases.
    *   *Issue Payload Selector:* `body('ReceiveGitHubWebhook')?['issue']?['title']`
    *   *PR Payload Selector:* `body('ReceiveGitHubWebhook')?['pull_request']?['title']`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Squad Lead, I want pull requests updates routed to MS Teams channels, so that team members can immediately review and test the code. | **Given** a new PR opened event, **When** received, **Then** Dataverse metrics update and Teams alert card is posted. | High | `FR-001`, `FR-002`, `FR-004`, `FR-009` |
| **US-002** | As an Engineering Director, I want developer KPI metrics (PR counts, closed tickets) updated automatically in Dataverse, so that performance reviews are data-backed. | **Given** PR merge and Issue events, **When** processed, **Then** Dataverse metrics tables are incremented. | High | `FR-005`, `FR-006`, `FR-008` |
| **US-003** | As a Release Manager, I want new release announcements posted in MS Teams, so that the operations squad knows a new tag is ready. | **Given** a published release event, **When** parsed, **Then** an announcement channel card is posted. | High | `FR-007`, `FR-009` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Webhook POST Endpoint** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **Switch Route Engine**   | `BRD-001` | `PRD-002` | `FR-003`           | `US-001`, `US-002`, `US-003` |
| **KPI Dataverse Metrics Increments**| `BRD-002` | — | `FR-004`, `FR-005`, `FR-006` | `US-001`, `US-002` |
| **Teams Rich Cards**     | `BRD-004` | `PRD-003` | `FR-007`, `FR-009` | `US-001`, `US-003` |
| **Dataverse & Dataverse logs**  | `BRD-003` | — | `FR-008`, `FR-010` | `US-002` |
| **OneDrive Crash Files** | `BRD-001` | — | `FR-011`           | — |

---

### 10. References
*   [Microsoft Power Automate Request Trigger connector reference](https://learn.microsoft.com/en-us/connectors/request/)
*   [GitHub Webhook Event types and HTTP headers specs](https://docs.github.com/en/webhooks/webhook-events-and-payloads)
*   [Microsoft Dataverse Update row (V2) parameters](https://learn.microsoft.com/en-us/connectors/dataverse/#update-row-(v2))
*   [Microsoft Teams Post message action rules](https://learn.microsoft.com/en-us/connectors/teams/#post-message-in-a-chat-or-channel)
