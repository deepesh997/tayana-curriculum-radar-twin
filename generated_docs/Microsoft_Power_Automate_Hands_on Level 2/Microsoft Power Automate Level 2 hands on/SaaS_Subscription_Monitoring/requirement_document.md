# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Real-Time SaaS Subscription & Usage Monitoring Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/SaaSUsageMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time SaaS Subscription & Usage Monitoring Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a scheduled **SaaS Subscription & Usage Monitoring Platform** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by a scheduled Recurrence trigger that queries active accounts from a Microsoft Dataverse subscription table, loops concurrently to query live usage volumes via an external billing API, evaluates usage against plan thresholds, updates overage billing states, creates compliance records in Microsoft Dataverse, and emails alerts to customers when thresholds are exceeded.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/SaaS/SyncLogs/` to log pipeline run metrics.
    *   Triggering the flow dynamically on a scheduled **Recurrence** trigger (e.g., hourly or daily checks).
    *   Retrieving subscription accounts in bulk from Microsoft Dataverse table `crd6a_saassubscription`.
    *   Executing loops concurrently using **Concurrency Control** (Parallelism = `20`).
    *   Integrating HTTP GET calls targeting a mock billing API endpoint using account ID parameters.
    *   Extracting and casting API JSON values (usage counts) into floating-point numbers in-memory.
    *   Branching logic paths (Condition cards) to evaluate usage overages (`CurrentUsage > UsageLimit`).
    *   Updating Microsoft Dataverse rows to set usage volumes and toggle billing status columns (`Normal`, `Overage`).
    *   Creating audit rows in Microsoft Dataverse `crd6a_usageoverageaudit` to track compliance warnings.
    *   Sending customer overage alert warnings via standard Outlook email connectors.
    *   Integrating Try/Catch error scopes to capture API dropouts and write exception files.
*   **Out of Scope:**
    *   Building active payment capturing interfaces (Stripe billing calls).
    *   Developing SaaS application dashboards or customer portals.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize Microsoft Dataverse, Dataverse, and HTTP connectors) and OneDrive.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Scheduled Usage Audits | Customer resource consumption must be checked regularly to prevent system resource abuse. | High |
| **BRD-002** | Overage State Tracking | Accounts exceeding plan limits must be flagged in the CRM to ensure accurate overage invoicing. | High |
| **BRD-003** | Automated Customer Warnings | Customers must receive instant email warnings when their usage limits are exceeded. | High |
| **BRD-004** | Solution Packaging | Environment variables must parameterize API endpoints to support zero-downtime ALM deployments. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Recurrence Check Scheduler | Runs checks at customizable intervals without manual operations intervention. | High |
| **PRD-002** | Parallel Consumption Queries | Interrogates usage endpoints concurrently to scale across thousands of subscriptions. | High |
| **PRD-003** | Dynamic Threshold Evaluator | Casts string outputs to numbers and runs mathematical limit checks in-memory. | High |
| **PRD-004** | Compliance Auditor | Logs warning notifications to central Dataverse tables for historical trace audits. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Scheduled Trigger | The flow shall initiate automatically based on a set Recurrence schedule. | High |
| **FR-002** | Subscription Fetch | The flow shall query table `crd6a_saassubscription` to fetch active records. | High |
| **FR-003** | Parallel Iteration | The flow shall loop through subscriptions in parallel with concurrency set to `20`. | High |
| **FR-004** | API Consumption call | The flow shall call HTTP GET using `SubscriptionID` to query usage counts. | High |
| **FR-005** | Limit Condition | The flow shall check if the retrieved usage count exceeds the database `UsageLimit` column. | High |
| **FR-006** | Overage Update | If usage is over limit, the flow shall update Dataverse billing status to `OverQuota`. | High |
| **FR-007** | Dataverse Warning Log | If usage is over limit, the flow shall create a row in `crd6a_usageoverageaudit`. | High |
| **FR-008** | Customer Warning Email | If usage is over limit, the flow shall email a threshold alert warning to the customer. | High |
| **FR-009** | Normal State Update | If usage is within limits, the flow shall update Dataverse with current usage and set status to `Active`. | High |
| **FR-010** | System Error Log | If database or API actions fail, the flow shall append stack traces to OneDrive logs. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | The flow must process 100 active subscriptions in parallel under 2 minutes. | Execution run tracking |
| **NFR-002** | Security | Customer email addresses and endpoint URLs must be mapped inside solutions connection references. | Solutions validation |
| **NFR-003** | Scalability | Microsoft Dataverse connectors must enable pagination thresholds to load up to 5,000 subscriptions. | Row count tests |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse SaaS Subscription Table Schema):**
    *   **Entity:** `crd6a_saassubscription`

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **SubscriptionID** | `crd6a_subscriptionid` | Single Line of Text | Subscription key |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Account owner email |
| **PlanType** | `crd6a_plantype` | Choice | `Starter`, `Pro`, `Enterprise` |
| **UsageLimit** | `crd6a_usagelimit` | Whole Number | Tier monthly quota |
| **CurrentUsage** | `crd6a_currentusage` | Whole Number | Consumed capacity |
| **BillingStatus** | `crd6a_billingstatus` | Choice | `Active`, `OverQuota`, `Suspended` |
| **LastUpdated** | `crd6a_lastupdated` | Date and Time | Synchronization date |

    *   **Subscription Seed Data:**

| SubscriptionID | CustomerEmail | PlanType | UsageLimit | CurrentUsage | BillingStatus |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SUB-001` | dev@startup.io | Starter | 10000 | 8500 | Active |
| `SUB-002` | ops@enterprise.org | Pro | 50000 | 54200 | OverQuota |
| `SUB-003` | admin@fintech.net | Enterprise | 200000 | 112000 | Active |

*   **TR-002 (Dataverse Schema - `crd6a_usageoverageaudit`):**
    *   Entity System Name: `crd6a_usageoverageaudit`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_subscriptionid` (text), `crd6a_overageamount` (Whole Number), `crd6a_warningsentdate` (Date and Time).

*   **TR-003 (Mock API Usage Endpoint Settings):**
    *   GET URL: `https://jsonplaceholder.typicode.com/todos/@{items('ProcessSubscriptionUsage')?['SubscriptionID']}` (Exposes field `id` which we map to simulate current API usage count. For SUB-001, ID=1. For SUB-002, ID=2).
    *   *To simulate overage during testing:* We will configure the Dataverse `UsageLimit` for `SUB-002` to `1` (low threshold), so that an API usage ID of `2` triggers the overage branch.

*   **TR-004 (OData Dataverse Filter Query):**
    *   Select active query: `BillingStatus ne 'Suspended'`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a SaaS Administrator, I want customer resource usage audited automatically daily, so that we identify plan violations. | **Given** active accounts in Dataverse, **When** daily recurrence triggers, **Then** usage APIs are queried for each ID. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As a Billing Manager, I want clients exceeding their limits flagged in CRM, so that we apply overage invoices at the end of the month. | **Given** an API usage metric greater than the Dataverse limit, **When** checked, **Then** Dataverse status updates to `Overage` and logs to Dataverse. | High | `FR-005`, `FR-006`, `FR-007` |
| **US-003** | As a Customer, I want an email alert when I exceed my limits, so that I can upgrade my plan or scale down my system calls. | **Given** a plan overage event, **When** detected, **Then** an email alert containing the overage count is delivered. | High | `FR-008` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Recurrence Trigger**   | `BRD-001` | `PRD-001` | `FR-001`           | `US-001` |
| **Dataverse Subscriptions List**| `BRD-001` | — | `FR-002`           | `US-001` |
| **Parallel Loop Metrics**| `BRD-001` | `PRD-002` | `FR-003`, `FR-004` | `US-001` |
| **Overage Check Branch** | `BRD-002` | `PRD-003` | `FR-005`, `FR-009` | `US-002` |
| **Dataverse & Dataverse Logs** | `BRD-002`, `BRD-003` | `PRD-004` | `FR-006`, `FR-007` | `US-002` |
| **Overage Warning Email**| `BRD-003` | — | `FR-008`           | `US-003` |
| **Fail-safe Error Files**| `BRD-001` | — | `FR-010`           | — |

---

### 10. References
*   [Recurrence Trigger connector properties in Power Automate](https://learn.microsoft.com/en-us/power-automate/run-scheduled-tasks)
*   [Microsoft Dataverse Get rows (V2) pagination limits](https://learn.microsoft.com/en-us/connectors/dataverse/#get-rows-(v2))
*   [Apply to Each concurrency controls setup](https://learn.microsoft.com/en-us/power-automate/apply-to-each#concurrency-control)
*   [HTTP GET API connection configurations](https://learn.microsoft.com/en-us/connectors/http/)
