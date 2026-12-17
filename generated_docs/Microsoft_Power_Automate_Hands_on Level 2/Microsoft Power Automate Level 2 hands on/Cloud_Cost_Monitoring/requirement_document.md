# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 2: Real-Time Cloud Cost & Resource Monitoring Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/CloudCostMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time Cloud Cost & Resource Monitoring Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a scheduled **Cloud Cost & Resource Monitoring Platform** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by a daily scheduled Recurrence trigger that queries infrastructure usage metrics from a cloud resource API, queries a Microsoft Dataverse environment view to check the 7-day rolling average cost baseline, calculates daily VM and storage consumption costs in-memory, identifies pricing thresholds or anomaly deviations (>150% baseline), updates Dataverse daily ledgers, logs warnings in Microsoft Dataverse audits, emails alert warnings to FinOps analysts, and posts incident cards to MS Teams channels.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/FinOps/SyncLogs/` to log error diagnostics.
    *   Triggering the flow dynamically on a daily scheduled **Recurrence** trigger.
    *   Querying live cloud infrastructure metrics using HTTP GET requests targeting resource APIs.
    *   Implementing JSON payload parsing using the **Parse JSON** card.
    *   Provisioning a Microsoft Dataverse tracking table `crd6a_dailycloudcosts` and a rolling baseline average view `Vw_SevenDayCostAverage`.
    *   Executing Dataverse repository reads targeting views using standard connectors.
    *   Executing float-casting and arithmetic math calculations in-memory to compute daily costs and deviation percentages.
    *   Branching logic paths (Condition cards) to check if costs exceed budget limits (e.g. $500) OR deviation meets anomaly limits.
    *   Inserting daily logs to Microsoft Dataverse table `crd6a_dailycloudcosts`.
    *   Creating audit rows in Dataverse table `crd6a_finopsalertlog` to record alerts.
    *   Sending warnings to FinOps analysts via standard Outlook email connectors.
    *   Posting critical alert messages containing customer context to Microsoft Teams channels.
    *   Integrating Try/Catch scopes to log run exceptions.
*   **Out of Scope:**
    *   Creating automated scripts to shut down cloud VMs or terminate cloud accounts.
    *   Integrating active cloud management CLI tools (Azure CLI / AWS CLI scripting).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize HTTP, Dataverse, and Microsoft Dataverse connectors), OneDrive, and Teams.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Scheduled Cloud Ingestion | Resource usage metrics must be checked daily to track billing costs automatically. | High |
| **BRD-002** | Automated Anomaly Detection | The system must calculate percentage cost spikes against 7-day averages to detect resource leaks in real-time. | High |
| **BRD-003** | Permanent FinOps Logs | Daily cost logs, anomaly flags, and baseline statistics must log to Dataverse repositorys and CRM audits (Dataverse). | High |
| **BRD-004** | Direct Analyst Notifications | FinOps analysts must receive instant email warnings when a budget limit or anomaly deviation is breached. | High |
| **BRD-005** | Teams Engineering Warning | Critical anomaly warnings must post to MS Teams channels to let engineers review active VM systems. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Recurrence Check Scheduler | Initiates scanning operations daily without human intervention. | High |
| **PRD-002** | Baseline Dataverse view Connector | Reads calculated rolling averages from Dataverse views dynamically. | High |
| **PRD-003** | In-Memory Cost Calculator | Computes daily consumption and calculates cost deviations. | High |
| **PRD-004** | MS Teams Alert Channel Bot | Formats and posts markdown notifications to targeted engineering chats. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Scheduled Trigger | The flow shall execute automatically based on a set daily Recurrence timer. | High |
| **FR-002** | Metric API Call | The flow shall call HTTP GET using authorization tokens to fetch usage metrics. | High |
| **FR-003** | Parsing JSON | The flow shall parse variables: `VMCount`, `StorageBytes`, `NetworkOutGB`. | High |
| **FR-004** | Fetch Dataverse Baseline | The flow shall query Dataverse view `Vw_SevenDayCostAverage` to retrieve the baseline cost. | High |
| **FR-005** | Cost Calculation | The flow shall calculate: `(VMCount * 50) + (NetworkOutGB * 0.10)` in-memory. | High |
| **FR-006** | Deviation Calculate | The flow shall calculate: `(CurrentCost - Baseline) / Baseline * 100` in-memory. | High |
| **FR-007** | Overage Condition | The flow shall check if `CurrentCost > $500` OR `DeviationPercent > 150`. | High |
| **FR-008** | Dataverse Log Insert | The flow shall write daily metrics and anomaly flags (`0` or `1`) to Dataverse `crd6a_dailycloudcosts`. | High |
| **FR-009** | Dataverse Audit | If flagged, the flow shall log audit rows to `crd6a_finopsalertlog` with status `ActionRequired`. | High |
| **FR-010** | Outlook & Teams Alert | If flagged, the flow shall email alerts to the FinOps team and post warnings on Teams. | High |
| **FR-011** | Try-Catch Log | If errors occur, the flow shall write diagnostics to `/PowerAutomateWork/FinOps/SyncLogs/pricing_failures.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Webhook ingestion, date calculation, and database updates must execute under 5 seconds. | Execution tracking |
| **NFR-002** | Security | Customer email addresses and Dataverse connections must be managed via solution variables. | Solutions audit |
| **NFR-003** | Accuracy | Date math calculations must return correct integer differences, avoiding negative calculations. | Testing validation |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Daily Cloud Costs Table Schema):**
    *   **Entity:** `crd6a_dailycloudcosts`

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **LogDate** | `crd6a_logdate` | Date and Time | Primary date stamp |
| **TotalCostDecimal** | `crd6a_totalcostdecimal` | Currency / Decimal | Daily spend figure |
| **VMCount** | `crd6a_vmcount` | Whole Number | Total active VMs |
| **StorageBytes** | `crd6a_storagebytes` | Decimal number | Total storage bytes |
| **NetworkOutGB** | `crd6a_networkoutgb` | Decimal number | Outbound data volume |
| **AnomalyFlag** | `crd6a_anomalyflag` | Yes/No (Boolean) | Threshold overage indicator |

    *   **Seed Historical Records:**

| LogDate | TotalCostDecimal | VMCount | StorageBytes | NetworkOutGB | AnomalyFlag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-08-15` | $450.00 | 12 | 1048576000 | 250 | No |
| `2026-08-16` | $465.50 | 12 | 1073741824 | 260 | No |
| `2026-08-17` | $480.20 | 13 | 1100000000 | 275 | No |
| `2026-08-18` | $455.00 | 12 | 1080000000 | 255 | No |
| `2026-08-19` | $890.00 | 18 | 1500000000 | 580 | Yes |

*   **TR-002 (Dataverse Schema - `crd6a_finopsalertlog`):**
    *   Entity System Name: `crd6a_finopsalertlog`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_logdate` (Date only), `crd6a_costamount` (Currency), `crd6a_baselineamount` (Currency), `crd6a_deviationpercent` (Decimal), `crd6a_alertstatus` (Choice: `Normal`, `ActionRequired`, `Error`).

*   **TR-003 (Mock Cloud API JSON Schema):**
    ```json
    {
        "type": "object",
        "properties": {
            "VMCount": { "type": "integer" },
            "StorageBytes": { "type": "integer" },
            "NetworkOutGB": { "type": "integer" }
        },
        "required": ["VMCount", "StorageBytes", "NetworkOutGB"]
    }
    ```
    *   *GET Mock Endpoint:* We will GET `https://jsonplaceholder.typicode.com/todos/1` representing usage details.
    *   *Usage Mapping:* We will map variables in-memory using Compose:
        *   `VMCount`: Extract field `id` from the todo JSON (e.g. `1` or `10`).
        *   `StorageBytes`: 1000000000
        *   `NetworkOutGB`: 250
    *   *To simulate an anomaly check:* If `id` (VMCount) is `1` (Normal) -> Cost = $75. If we simulate `id` = `12` (Spike) -> Cost = $625, which exceeds the budget and triggers the anomaly branch.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a FinOps Lead, I want cloud billing metrics audited daily, so that we identify budget overruns dynamically. | **Given** Dataverse repository tables seeded, **When** daily scheduler runs, **Then** cloud usage APIs are fetched. | High | `FR-001`, `FR-002`, `FR-003` |
| **US-002** | As a Cloud Operations Lead, I want spikes (>150% baseline) flagged in MS Teams, so that our team can instantly review active VM clusters. | **Given** a calculation finding a cost spike, **When** checked, **Then** Dataverse writes an anomaly flag and a Teams warning card is posted. | High | `FR-005`, `FR-006`, `FR-007`, `FR-010` |
| **US-003** | As a Financial Officer, I want warning alerts emailed for budget overruns, so that we can optimize active cloud resources. | **Given** a daily cost > $500, **When** detected, **Then** a warning email containing the deviation details is sent. | High | `FR-007`, `FR-009`, `FR-010` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Recurrence Trigger**   | `BRD-001` | `PRD-001` | `FR-001`           | `US-001` |
| **Cloud API Metrics**    | `BRD-001` | — | `FR-002`, `FR-003` | `US-001` |
| **Dataverse view Baseline**    | `BRD-002` | `PRD-002` | `FR-004`           | `US-002` |
| **In-Memory Cost Logic** | `BRD-002` | `PRD-003` | `FR-005`, `FR-006` | `US-002`, `US-003` |
| **Dataverse & Dataverse logs**  | `BRD-003` | — | `FR-008`, `FR-009` | `US-002`, `US-003` |
| **Teams Anomaly Alerts** | `BRD-005` | `PRD-004` | `FR-010`           | `US-002` |
| **OneDrive Crash Files** | `BRD-001` | — | `FR-011`           | — |

---

### 10. References
*   [Recurrence Trigger connector reference details](https://learn.microsoft.com/en-us/power-automate/run-scheduled-tasks)
*   [Microsoft Dataverse Get rows (V2) connector parameters](https://learn.microsoft.com/en-us/connectors/dataverse/#get-rows-(v2))
*   [HTTP GET API connection configurations](https://learn.microsoft.com/en-us/connectors/http/)
*   [Microsoft Teams Post message action rules](https://learn.microsoft.com/en-us/connectors/teams/#post-message-in-a-chat-or-channel)
