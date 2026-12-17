> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PaymentRecoveryPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 8: Real-Time Payment Failure & Recovery System

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the Payment Failure & Recovery cloud flow.

---

### 1. Preconditions Checklist

Before starting validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `Tbl_Transactions` is provisioned and empty.
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/Payments/SyncLogs/` is created.
3.  **Dataverse Setup:** Table `crd6a_paymentrecoveryaudit` exists with columns `crd6a_transactionid`, `crd6a_attempts`, and choice outcomes.
4.  **Teams access:** A developer testing Team and Channel are created to receive bot message alerts.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Payment Recovers on Retry 1 | Dataverse table empty; gateway returns 201 on POST request. | Trigger Webhook with failure payload. | `{"TransactionID": "TXN-101", "OrderID": "ORD-400", "Amount": 150.00, "CustomerEmail": "client@test.com", "FailureReason": "ExpiredCard"}` | 1. Flow runs successfully.<br>2. Dataverse record has status `Recovered` and `RetryCount = 0` (first run is loop 0).<br>3. Dataverse logs status `Recovered`.<br>4. Outlook email received. | |
| **TC-002** | Negative Path: Exhausted Retry attempts & Teams Alert | Dataverse table empty; HTTP charge card action points to broken URL (returns 404). | Trigger Webhook; monitor attempts loop. | `{"TransactionID": "TXN-202", "OrderID": "ORD-500", "Amount": 99.50, "CustomerEmail": "client@test.com", "FailureReason": "InsufficientFunds"}` | 1. Loop runs exactly 3 times (15s delay between).<br>2. Dataverse record status set to `Failed` and `RetryCount = 3`.<br>3. Teams channel alert posted.<br>4. Client suspension email sent.<br>5. Dataverse outcome: `Escalated`. | |
| **TC-003** | Negative Path: Missing Required Schema Parameter | Webhook receiver expects structure check. | Trigger Webhook with missing TransactionID key. | `{"OrderID": "ORD-600", "Amount": 50.00, "CustomerEmail": "client@test.com", "FailureReason": "CardBlocked"}` | 1. Trigger fails (400 Bad Request) or Parse JSON throws exception.<br>2. No unexpected Dataverse rows created. | |
| **TC-004** | Boundary Path: Runtime Try-Catch Audit | Dataverse repository connection offline or server locked. | Trigger Webhook with offline Dataverse repository status. | `{"TransactionID": "TXN-303", "OrderID": "ORD-700", "Amount": 20.00, "CustomerEmail": "client@test.com", "FailureReason": "CardBlocked"}` | 1. Dataverse logging fails.<br>2. Flow switches to Catch scope.<br>3. Diagnostics written to `recovery_failures.txt`.<br>4. Dataverse registers outcome `Error`. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `FailedTransaction` (`crd6a_failedtransaction`) and verify payment recovery states:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-001 Recovered) |
| :--- | :--- | :--- | :--- |
| **TransactionID** | `crd6a_transactionid` | Single Line of Text | `TXN-101` |
| **OrderID** | `crd6a_orderid` | Single Line of Text | `ORD-555` |
| **Amount** | `crd6a_amount` | Currency / Decimal | `125.00` |
| **TransactionStatus** | `crd6a_transactionstatus` | Choice / Text | `Recovered` |
| **RetryCount** | `crd6a_retrycount` | Whole Number | `1` |


#### 3.2 Verification of Teams Incident Logs
1.  Open Microsoft Teams.
2.  Navigate to your testing Channel.
3.  Verify that a post card from the flow bot exists with content:
    *   `ALERT: Payment recovery attempts exhausted for Transaction ID: TXN-202`
    *   Status is `Escalated`.
    *   Amount is `99.50`.

#### 3.3 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/Payments/SyncLogs/`.
2.  Open file `recovery_failures.txt`.
3.  Verify that a diagnostic run log exists matching Transaction ID `TXN-303` from `TC-004`.

#### 3.4 Compiler Flow Checker Verification
1.  Open the flow designer in Power Automate.
2.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
