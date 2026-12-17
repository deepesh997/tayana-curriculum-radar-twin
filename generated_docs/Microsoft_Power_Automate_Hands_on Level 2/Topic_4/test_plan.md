> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/FraudMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 4: Real-Time Fraud & Transaction Monitoring Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the Fraud & Transaction Monitoring cloud flow.

---

### 1. Preconditions Checklist

Before starting validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `crd6a_fraudriskprofile` is seeded with the test card profiles (`CARD-1111-2222`, `CARD-3333-4444`, `CARD-5555-6666`).
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/Fraud/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_fraudalertlog` exists with columns `crd6a_transactionid`, `crd6a_riskfactorscore`, `crd6a_triggeredrules`, and choice audit outcomes.
4.  **Teams access:** A developer testing Team with a Fraud Ops channel is configured.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Normal Transaction Approval | Dataverse Profile populated: US, Limit 2000, Risk 15. | Trigger webhook with valid parameters. | `{"TransactionID": "TXN-101", "CardNumber": "CARD-1111-2222", "Amount": 150.00, "CountryCode": "US"}` | 1. Flow runs successfully.<br>2. Dataverse `crd6a_transactionledger` status is `Approved`, reason `None`.<br>3. Dataverse logs outcome `Approved`. | |
| **TC-002** | Negative Path: Location Mismatch Decline | Dataverse Profile populated: US, Limit 2000, Risk 15. Transaction is UK. | Trigger Webhook with mismatched country code. | `{"TransactionID": "TXN-102", "CardNumber": "CARD-1111-2222", "Amount": 150.00, "CountryCode": "UK"}` | 1. Logic identifies mismatch.<br>2. Dataverse ledger status set to `Declined`, reason `Location Mismatch`.<br>3. Teams channel alert posted.<br>4. Client email block notification sent.<br>5. Dataverse outcome: `Declined`. | |
| **TC-003** | Negative Path: Amount Limit Breach | Dataverse Profile populated: FR, Limit 500, Risk 30. Transaction is 600. | Trigger Webhook with amount > limit. | `{"TransactionID": "TXN-103", "CardNumber": "CARD-5555-6666", "Amount": 600.00, "CountryCode": "FR"}` | 1. Logic identifies limit breach.<br>2. Dataverse ledger status set to `Declined`, reason `Limit Breach`.<br>3. Teams alert posted.<br>4. Client email sent.<br>5. Dataverse registers outcome `Declined`. | |
| **TC-004** | Negative Path: High Risk Profile Block | Dataverse Profile populated: UK, Limit 1000, Risk 85. Transaction valid. | Trigger Webhook with high risk score profile. | `{"TransactionID": "TXN-104", "CardNumber": "CARD-3333-4444", "Amount": 100.00, "CountryCode": "UK"}` | 1. Logic identifies high risk score.<br>2. Dataverse ledger status set to `Declined`, reason `High Profile Risk`. | |
| **TC-005** | Boundary Path: Runtime Try-Catch Audit | Dataverse repository connection offline. | Trigger Webhook with offline Dataverse repository status. | `{"TransactionID": "TXN-105", "CardNumber": "CARD-1111-2222", "Amount": 50.00, "CountryCode": "US"}` | 1. Dataverse logging fails.<br>2. Flow switches to Catch scope.<br>3. Diagnostics written to `fraud_failures.txt`.<br>4. Dataverse registers outcome `Error`. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `TransactionLedger` (`crd6a_transactionledger`) and verify database transaction states:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-001 Declined) |
| :--- | :--- | :--- | :--- |
| **TransactionID** | `crd6a_transactionid` | Single Line of Text | `TXN-101` |
| **CardNumber** | `crd6a_cardnumber` | Single Line of Text | `CARD-1111-2222` |
| **Amount** | `crd6a_amount` | Currency / Decimal | `150.00` |
| **TransactionStatus** | `crd6a_transactionstatus` | Choice | `Declined` |
| **FlaggedReason** | `crd6a_flaggedreason` | Single Line of Text | `Location Mismatch` |


#### 3.2 Verification of Teams Channel Notifications
1.  Open Microsoft Teams.
2.  Navigate to your testing Channel.
3.  Verify that a post card from the flow bot exists with content:
    *   `FRAUD ALERT: Card CARD-1111-2222 declined`
    *   Reason is `Location Mismatch`.
    *   Amount is `150.00`.

#### 3.3 Verification of Dataverse Audit Rows
1.  Open the Power Apps Maker Portal.
2.  Navigate to table `FraudAlertLogs`.
3.  Verify that a compliance audit row exists for `TXN-102` with AuditStatus = **Declined** and TriggeredRules = **Location Mismatch**.

#### 3.4 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/Fraud/SyncLogs/`.
2.  Open file `fraud_failures.txt`.
3.  Verify that a timestamped crash log entry exists matching Transaction ID `TXN-105` from `TC-005`.

#### 3.5 Compiler Flow Checker Verification
1.  Open the flow designer.
2.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
