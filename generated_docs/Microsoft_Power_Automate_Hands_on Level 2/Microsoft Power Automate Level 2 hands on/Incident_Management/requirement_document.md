# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 6: Real-Time Production Incident Management Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/ProductionIncidentPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time Production Incident Management Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a low-latency, resilient **Real-Time Production Incident Management Platform** in Power Automate. Trainees will build an event-driven flow triggered by monitoring system webhooks (HTTP Request trigger) that parses system incident alerts, logs tickets to a Microsoft Dataverse environment, dispatches alerts to Teams channel channels based on severity, executes timed SLA check gates (Delay function), re-queries database states to check resolution status, escalates unresolved SLA breaches to managers via email, and logs final escalation parameters inside Microsoft Dataverse.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/Incidents/SyncLogs/` to capture pipeline error reports.
    *   Triggering the flow dynamically using an HTTP POST webhook containing system metrics alerts.
    *   Implementing schema validation using the **Parse JSON** card.
    *   Provisioning a Microsoft Dataverse ticket table: `crd6a_productionincident`.
    *   Branching logic paths (Condition cards) to classify incident severity (`Critical` vs `Standard`).
    *   Routing notifications dynamically: posting standard alerts and critical pings to Microsoft Teams channels.
    *   Assigning engineering resources dynamically in Microsoft Dataverse based on severity levels.
    *   Implementing an SLA wait gate using the **Delay** control action (e.g., waiting 30 seconds to simulate a 30-minute SLA).
    *   Re-querying Microsoft Dataverse status using OData filtering (`Get row` or `Get rows` on key) to check for client ticket resolution.
    *   Escalating unresolved tickets: updating Dataverse state to `Escalated`, creating audit records in Dataverse table `crd6a_incidentescalationaudit`, and emailing escalation alerts to operations managers.
    *   Integrating Try/Catch scopes to log pipeline exceptions.
*   **Out of Scope:**
    *   Developing native production systems monitoring tools (Azure Monitor/Datadog agent installations).
    *   Integrating automated call/SMS dialing systems (PagerDuty integration).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize HTTP webhook, Dataverse, and Microsoft Dataverse connectors), OneDrive, and Teams.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Real-Time Incident Logging | System outages must be logged to a central engineering ticket table instantly to initiate recovery procedures. | High |
| **BRD-002** | Dynamic Resource Assignment | On-call engineering leads must be assigned to critical incidents immediately, while standard incidents go to the queue. | High |
| **BRD-003** | Automated SLA Monitoring | Critical tickets must check resolution status after 30 minutes; breaches must escalate automatically to management. | High |
| **BRD-004** | Redundant SLA Logs | All SLA escalation events and assignments must log to CRM audit tables (Dataverse) for SLA compliance verification. | High |
| **BRD-005** | Team Observability | All engineers must have immediate visibility into incident updates via dedicated Teams channels. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Alert Webhook Receiver | Captures alert JSON payloads instantly from infrastructure monitoring tools. | High |
| **PRD-002** | Timed SLA Checker | Suspends execution state to measure response durations without active polling. | High |
| **PRD-003** | Multi-Channel Informer | Automatically targets channels and mentions target engineering tags on Teams. | High |
| **PRD-004** | Configuration Variable Mapping | Parameterizes SLA thresholds to support zero-downtime ALM environment transitions. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Webhook Trigger | The flow shall expose a POST endpoint to receive incident alert payloads. | High |
| **FR-002** | Schema Parsing | The flow shall parse variables: `IncidentID`, `Source`, `Severity`, `Description`. | High |
| **FR-003** | Dataverse Ingest | The flow shall create a row in Dataverse `crd6a_productionincident` with status `New`. | High |
| **FR-004** | Classify Condition | The flow shall check if `Severity` is equal to `Critical`. | High |
| **FR-005** | Critical Setup | If critical, post to Teams on-call channel, set assignment to `On-Call Lead`, and start delay. | High |
| **FR-006** | Standard Setup | If standard, post to Teams general channel and set assignment to `Queue Engineer`. | High |
| **FR-007** | Delay Action | The flow shall pause execution for 30 seconds for critical items to simulate the SLA window. | High |
| **FR-008** | Status Re-query | After the delay, the flow shall query the Dataverse repository to fetch current ticket status. | High |
| **FR-009** | Escalation Check | If status is still `New`, update Dataverse status to `Escalated`, log to Dataverse, and email manager. | High |
| **FR-010** | Resolved Log | If status is modified, log completion parameters to Dataverse table. | High |
| **FR-011** | Try-Catch Log | If errors occur, the flow shall write diagnostics to `/PowerAutomateWork/Incidents/SyncLogs/incident_failures.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Accuracy | Re-queries must fetch live database states, avoiding cached or old records. | Run logs check |
| **NFR-002** | Performance | Webhook ingestion and Teams routing must complete in less than 5 seconds. | Timestamp audit |
| **NFR-003** | Security | Connection credentials must reside in solutions environments, keeping variables private. | Solution inspection |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Production Incident Table Schema):**
    *   **Entity:** `crd6a_productionincident`

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **IncidentID** | `crd6a_incidentid` | Single Line of Text | Primary ticket code |
| **Source** | `crd6a_source` | Single Line of Text | Alerting system |
| **Severity** | `crd6a_severity` | Choice | `P1`, `P2`, `P3`, `P4` |
| **Description** | `crd6a_description` | Multiple Lines of Text | Outage description |
| **AssignedEngineer** | `crd6a_assignedengineer` | Single Line of Text | Engineer contact |
| **IncidentStatus** | `crd6a_incidentstatus` | Choice | `Active`, `Investigating`, `Resolved`, `Escalated` |
| **CreatedDate** | `crd6a_createddate` | Date and Time | Logged timestamp |

*   **TR-002 (Dataverse Schema - `crd6a_incidentescalationaudit`):**
    *   Entity System Name: `crd6a_incidentescalationaudit`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_incidentid` (text), `crd6a_escalationstatus` (Choice: `Normal`, `Escalated`, `Error`), `crd6a_assignedmanager` (text), `crd6a_actiontimestamp` (Date and time).

*   **TR-003 (Inbound Alert JSON Schema):**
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

*   **TR-004 (SLA Timer Settings):**
    *   Timer Action: `Delay`
    *   Test duration: `30 Seconds` (Simulates a production 30-minute SLA).

*   **TR-005 (OData Dataverse Filter Query):**
    *   Query check: `IncidentStatus eq 'New'`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Architect, I want production monitoring alerts logged to Dataverse automatically, so that our team tracks system downtime history. | **Given** an inbound alert webhook, **When** received, **Then** Microsoft Dataverse inserts a ticket. | High | `FR-001`, `FR-002`, `FR-003` |
| **US-002** | As an On-Call Engineer, I want critical alerts routed to my Teams channel, so that I can immediately respond to service outages. | **Given** a critical severity alert, **When** processed, **Then** a Teams channel alert is posted and ticket is assigned to me. | High | `FR-004`, `FR-005` |
| **US-003** | As an Operations Manager, I want unresolved critical tickets escalated to my inbox after 30 minutes, so that I can reassign resources. | **Given** a critical ticket remaining in `New` state after delay, **When** checked, **Then** status updates to `Escalated` and an email is sent. | High | `FR-007`, `FR-008`, `FR-009`, `FR-010` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Webhook POST Endpoint** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **Dataverse Ticket Entry**     | `BRD-001` | — | `FR-003`           | `US-001` |
| **Severity Branching**   | `BRD-002` | — | `FR-004`, `FR-006` | `US-002` |
| **Teams Channel Alerts** | `BRD-005` | `PRD-003` | `FR-005`           | `US-002` |
| **SLA Delay Timer**      | `BRD-003` | `PRD-002` | `FR-007`           | `US-003` |
| **Status Verification**  | `BRD-003` | — | `FR-008`, `FR-009` | `US-003` |
| **CRM Compliance Logs**  | `BRD-004` | `PRD-004` | `FR-010`           | `US-003` |
| **OneDrive Crash Files** | `BRD-001` | — | `FR-011`           | — |

---

### 10. References
*   [Microsoft Power Automate Request Trigger connector reference](https://learn.microsoft.com/en-us/connectors/request/)
*   [Microsoft Dataverse Get row (V2) properties](https://learn.microsoft.com/en-us/connectors/dataverse/#get-row-(v2))
*   [Configure Delay timer actions details](https://learn.microsoft.com/en-us/power-automate/schedule-tasks-delays)
*   [Office 365 Outlook Send Email connector references](https://learn.microsoft.com/en-us/connectors/office365/)
