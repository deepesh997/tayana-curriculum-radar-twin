> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/ProductionIncidentPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 6: Real-Time Production Incident Management Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the Production Incident Management cloud flow.

---

### 1. Preconditions Checklist

Before executing validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `crd6a_productionincident` is provisioned and empty.
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/Incidents/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_incidentescalationaudit` exists with columns `crd6a_incidentid`, `crd6a_assignedmanager`, and choice statuses.
4.  **Teams access:** A developer testing Team with General and On-Call channels is created.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Standard Incident Routing | Dataverse table empty; Severity is set to Standard. | Trigger POST Webhook with standard alert. | `{"IncidentID": "INC-001", "Source": "Webserver", "Severity": "Standard", "Description": "SSL Certificate warning"}` | 1. Flow runs successfully.<br>2. Dataverse record has AssignedEngineer = `Queue Engineer` and Status = `New`.<br>3. Alert posted to Teams General channel. | |
| **TC-002** | Negative Path: Critical SLA Breach & Escalation | Dataverse table empty; Severity is set to Critical. | Trigger Webhook; do not update database. | `{"IncidentID": "INC-002", "Source": "DatabaseServer", "Severity": "Critical", "Description": "Disk Full Outage"}` | 1. Alert posted to Teams On-Call channel.<br>2. Flow delays 30s.<br>3. Dataverse status changes to `Escalated`.<br>4. Outlook escalation email sent to manager.<br>5. Dataverse logs outcome `Escalated`. | |
| **TC-003** | Positive Path: Critical Incident Resolved in Time | Dataverse table empty; Severity is set to Critical. | Trigger Webhook; manually resolve ticket during delay. | `{"IncidentID": "INC-003", "Source": "MailServer", "Severity": "Critical", "Description": "Smtp connection timeout"}` | 1. Flow triggers and delays.<br>2. Manually run Dataverse update script to set status = `Resolved`.<br>3. Flow resumes, detects resolution, and exits without escalation email. | |
| **TC-004** | Boundary Path: Runtime Try-Catch Audit | Dataverse repository connection offline. | Trigger Webhook with offline Dataverse repository status. | `{"IncidentID": "INC-004", "Source": "Gateway", "Severity": "Standard", "Description": "Timeout alert"}` | 1. Dataverse logging fails.<br>2. Flow switches to Catch scope.<br>3. Diagnostics written to `incident_failures.txt`.<br>4. Dataverse registers outcome `Error`. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `ProductionIncident` (`crd6a_productionincident`) and verify incident states:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-001 Critical SLA Breach) |
| :--- | :--- | :--- | :--- |
| **IncidentID** | `crd6a_incidentid` | Single Line of Text | `INC-88902` |
| **Source** | `crd6a_source` | Single Line of Text | `DatabaseServer` |
| **Severity** | `crd6a_severity` | Single Line of Text | `Critical` |
| **IncidentStatus** | `crd6a_incidentstatus` | Choice / Text | `Escalated` |
| **AssignedEngineer** | `crd6a_assignedengineer` | Single Line of Text | `On-Call Lead` |


#### 3.2 Verification of Teams Channel Notifications
1.  Open Microsoft Teams.
2.  Navigate to your testing Channels.
3.  Verify that:
    *   Teams General channel contains the post for standard ticket `INC-001`.
    *   Teams On-Call channel contains the post for critical ticket `INC-002`.

#### 3.3 Verification of Dataverse Audit Rows
1.  Open the Power Apps Maker Portal.
2.  Navigate to table `IncidentEscalationAudits`.
3.  Verify that a compliance audit row exists for `INC-002` with EscalationStatus = **Escalated**.

#### 3.4 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/Incidents/SyncLogs/`.
2.  Open file `incident_failures.txt`.
3.  Verify that a timestamped crash log entry exists matching Incident ID `INC-004` from `TC-004`.

#### 3.5 Compiler Flow Checker Verification
1.  Open the flow designer.
2.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
```
