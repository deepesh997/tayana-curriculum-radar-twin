> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/CloudCostMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 2: Real-Time Cloud Cost & Resource Monitoring Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the Cloud Cost & Resource Monitoring cloud flow.

---

### 1. Preconditions Checklist

Before executing validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `Tbl_DailyCloudCosts` is provisioned and seeded with the historical baseline records.
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/FinOps/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_finopsalertlog` exists with columns `crd6a_logdate`, `crd6a_costamount`, `crd6a_baselineamount`, `crd6a_deviationpercent`, and alert status.
4.  **Teams access:** A developer testing Team with a FinOps channel is configured.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Normal Daily Cost Check | Database baseline is $152.00. | Run scheduled flow manually; query mock API todo 1. | Dataverse Baseline: `152.00`<br>Todo ID: `1` (VMCount = 1) | 1. Current Cost computed = $75.50.<br>2. Dataverse record has AnomalyFlag = `0`.<br>3. Dataverse logs outcome `Normal`. | |
| **TC-002** | Negative Path: Daily Budget Breach | Database baseline is $152.00. | Run scheduled flow manually; mock VMCount = 10. | Dataverse Baseline: `152.00`<br>VMCount: `10` | 1. Current Cost computed = $525.50.<br>2. Cost exceeds $500 budget.<br>3. Dataverse status set to `1` (Anomaly).<br>4. Outlook alert email received.<br>5. Dataverse status: `ActionRequired`. | |
| **TC-003** | Negative Path: Anomaly Spike Detection | Database baseline is $152.00. Baseline is cheap. | Run scheduled flow manually; mock VMCount = 12. | Dataverse Baseline: `152.00`<br>VMCount: `12` | 1. Current Cost computed = $625.50.<br>2. Cost deviation = 311.51%.<br>3. Teams channel alert posted.<br>4. Dataverse registers status `ActionRequired`. | |
| **TC-004** | Boundary Path: Runtime Try-Catch Audit | Dataverse repository connection offline. | Run scheduled flow manually with Dataverse gateway disabled. | Seeded DB offline. | 1. Dataverse baseline lookup fails.<br>2. Flow switches to Catch scope.<br>3. Diagnostics written to `finops_failures.txt`.<br>4. Dataverse registers outcome `Error`. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `DailyCloudCosts` and verify database cost ledger states:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-002 Anomaly) |
| :--- | :--- | :--- | :--- |
| **LogDate** | `crd6a_logdate` | Date and Time | Current run timestamp |
| **TotalCostDecimal** | `crd6a_totalcostdecimal` | Currency / Decimal | `625.50` |
| **VMCount** | `crd6a_vmcount` | Whole Number | `12` |
| **StorageBytes** | `crd6a_storagebytes` | Decimal number | `1000000000` |
| **NetworkOutGB** | `crd6a_networkoutgb` | Decimal number | `250` |
| **AnomalyFlag** | `crd6a_anomalyflag` | Yes/No (Boolean) | `Yes` (1) |


#### 3.2 Verification of Teams Channel Notifications
1.  Open Microsoft Teams.
2.  Navigate to your testing Channel.
3.  Verify that a warning card from the flow bot exists with content:
    *   `FINOPS WARNING: Cloud cost spiked to 625.5`
    *   Baseline is `152`.
    *   Deviation is `311.51%`.

#### 3.3 Verification of Dataverse Audit Rows
1.  Open the Power Apps Maker Portal.
2.  Navigate to table `FinOpsAlertLogs`.
3.  Verify that a compliance audit row exists for the anomaly run with AlertStatus = **ActionRequired** and DeviationPercent = **311.51**.

#### 3.4 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/FinOps/SyncLogs/`.
2.  Open file `finops_failures.txt`.
3.  Verify that a timestamped crash log entry exists matching `TC-004`.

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
