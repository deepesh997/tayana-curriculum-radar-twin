> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/SaaSUsageMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Real-Time SaaS Subscription & Usage Monitoring Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the SaaS Subscription & Usage Monitoring cloud flow.

---

### 1. Preconditions Checklist

Before executing validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `crd6a_saassubscription` is seeded with at least 3 active accounts (with `SUB-002` having limit = `1` to force overage check).
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/SaaS/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_usageoverageaudit` exists with columns `crd6a_subscriptionid`, `crd6a_overageamount`, and date.
4.  **Outlook Access:** An active Outlook inbox is configured to receive alert emails.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Subscription Within Limits | `SUB-001` has limit = 1000. API returns simulated usage. | Run scheduled flow manually; check database. | Dataverse Account: `SUB-001`<br>Usage limit: `1000`<br>API Usage: within limit | 1. Flow processes successfully.<br>2. Dataverse record updates CurrentUsage.<br>3. BillingStatus stays `Active`. | |
| **TC-002** | Negative Path: Usage Overage & Customer Warning | `SUB-002` has limit exceeded. | Run scheduled flow manually; check warning logs. | Dataverse Account: `SUB-002`<br>Usage limit: `10000`<br>Simulated Usage: `12500` | 1. Flow branches to Overage Path.<br>2. Dataverse record updates CurrentUsage to `12500`, BillingStatus to `OverQuota`.<br>3. Dataverse registers a warning audit row in `UsageOverageAudit`.<br>4. Outlook email alert delivered. | |
| **TC-003** | Boundary Path: Target API Timeout / Gateway Offline | Simulate API downtime (point HTTP card to broken URL). | Run scheduled flow manually; check error scopes. | Dataverse Accounts seeded. | 1. HTTP metric charge returns 404/Timeout.<br>2. Flow switches to Catch scope.<br>3. Exception logged to `usage_check_failures.txt`. | |
| **TC-004** | Boundary Path: Dataverse repository Offline | Simulates database gateway disconnection. | Run scheduled flow manually; verify timeout. | Dataverse Gateway disconnected. | 1. Initial Dataverse OData filter query fails.<br>2. Flow logs pipeline crash.<br>3. Execution halts gracefully. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `SaaSSubscription` (`crd6a_saassubscription`) and verify subscription usage states:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-002 Overage) |
| :--- | :--- | :--- | :--- |
| **SubscriptionID** | `crd6a_subscriptionid` | Single Line of Text | `SUB-002` |
| **PlanType** | `crd6a_plantype` | Choice | `Pro` |
| **UsageLimit** | `crd6a_usagelimit` | Whole Number | `10000` |
| **CurrentUsage** | `crd6a_currentusage` | Whole Number | `12500` |
| **BillingStatus** | `crd6a_billingstatus` | Choice | `OverQuota` |


#### 3.2 Verification of Dataverse Warning Audits
1.  Open the Power Apps Maker Portal.
2.  Navigate to table `UsageOverageAudits`.
3.  Verify that a compliance row exists with:
    *   **SubscriptionID:** `2`
    *   **OverageAmount:** `1` (CurrentUsage 2 - Limit 1)
    *   **WarningSentDate:** Recent timestamp.

#### 3.3 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/SaaS/SyncLogs/`.
2.  Open file `usage_check_failures.txt`.
3.  Verify that a timestamped crash log entry exists matching `TC-003`.

#### 3.4 Compiler Flow Checker Verification
1.  Open the flow designer.
2.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
