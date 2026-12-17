# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 8: Real-Time Payment Failure & Recovery System

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PaymentRecoveryPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time Payment Failure & Recovery System |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a robust **Real-Time Payment Failure & Recovery System** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by payment failure events (via webhook) that registers transaction statuses in a Microsoft Dataverse environment, runs an automated retry loop with custom delay backoffs, queries external gateway APIs to verify transaction recovery, updates target status fields, notifies customers, and escalates unresolved failures to engineering operations teams via email and Microsoft Teams channel alerts.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/Payments/SyncLogs/` to log pipeline run issues.
    *   Triggering the flow dynamically using an HTTP POST webhook containing payment failure details.
    *   Initializing variables for loop control (`RetryCounter` and `IsPaymentResolved`).
    *   Provisioning a Microsoft Dataverse transaction tracking table: `Tbl_Transactions`.
    *   Configuring a **Do Until** loop block executing up to 3 retries with custom delay pause intervals.
    *   Integrating HTTP POST requests targeting a mock credit card transaction gateway endpoint to retry charging cards.
    *   Branching logic paths (Condition cards) to evaluate payment gateway response status codes.
    *   Deducting, updating, and saving Microsoft Dataverse transaction states dynamically.
    *   Creating audit rows in Microsoft Dataverse `crd6a_paymentrecoveryaudit` to log recovery outcomes.
    *   Notifying customers of successful recovery or permanent charge cancellation via standard Outlook connectors.
    *   Escalating unresolved failures to operations by posting cards to Microsoft Teams channels.
*   **Out of Scope:**
    *   Creating a fully certified PCI-DSS compliant payment processing service.
    *   Developing secure tokenized customer bank database storage ledgers.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize HTTP, Dataverse, and Microsoft Dataverse connectors), OneDrive, and Teams.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Immediate Failure Detection | Unpaid invoice transactions must trigger recovery routines instantly to reduce revenue churn. | High |
| **BRD-002** | Automated Payment Recovery | The system must execute up to 3 automated retries with wait delays before asking for manual customer updates. | High |
| **BRD-003** | Auditable Recovery Ledger | All recovery transactions, attempts, and final statuses must write to a central compliance CRM (Dataverse). | High |
| **BRD-004** | Direct Client Notification | Customers must be notified instantly if their payment recovers successfully, or if their service is suspended due to permanent failures. | High |
| **BRD-005** | High-Priority Engineering Escalation | Transactions that fail all 3 retries must escalate to IT operations to prevent customer account lockouts. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Webhook Fail-Event Listener | Captures transaction failure events instantly from billing systems. | High |
| **PRD-002** | Configurable Do-Until Iterations | Coordinates up to 3 retry loops with delay functions without overloading APIs. | High |
| **PRD-003** | Operations Incident Alerter | Automatically flags engineering channels on MS Teams with complete transaction data. | High |
| **PRD-004** | Solution Packaging | Packages connection configurations to support safe promotion across environments. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Webhook Trigger | The flow shall expose a POST endpoint to receive payment failure notifications. | High |
| **FR-002** | Schema Parsing | The flow shall parse variables: `TransactionID`, `OrderID`, `CustomerEmail`, `Amount`, `FailureReason`. | High |
| **FR-003** | Dataverse Insert | The flow shall insert a row in Dataverse table `Tbl_Transactions` with status set to `PendingRetry`. | High |
| **FR-004** | Loop Initialization | The flow shall initialize integer `RetryCounter` = 0 and boolean `IsPaymentResolved` = false. | High |
| **FR-005** | Retry Loop | The flow shall execute a loop (Do Until) until `RetryCounter == 3` OR `IsPaymentResolved == true`. | High |
| **FR-006** | Gateway Call | Inside the loop, the flow shall POST to the gateway API endpoint to re-attempt payment. | High |
| **FR-007** | Delay Step | The loop shall execute a delay pause action for 15 seconds after each failed attempt. | High |
| **FR-008** | Success Update | On successful charge, set status to `Recovered` in Dataverse, email client, and exit loop. | High |
| **FR-009** | Escalation Branch | If all 3 retries fail, set status to `Failed` in Dataverse, post a message to Teams, and email client. | High |
| **FR-010** | Dataverse Audit | The flow shall write final recovery outcomes (`Recovered` or `Failed`) to Dataverse. | High |
| **FR-011** | Try-Catch Log | If runtime errors occur, the system shall append details to OneDrive diagnostic files. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Reliability | The loop must guarantee termination conditions are met to avoid infinite loops and account bans. | Max count configuration checks |
| **NFR-002** | Security | Endpoint API keys and customer names must remain secure and referenced through solutions. | Settings audit |
| **NFR-003** | Performance | Webhook ingestion and initial Dataverse logging must finish in less than 3 seconds. | Run history timestamps |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Failed Transaction Table Schema):**
    *   **Entity:** `crd6a_failedtransaction`

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **TransactionID** | `crd6a_transactionid` | Single Line of Text | Unique payment reference |
| **OrderID** | `crd6a_orderid` | Single Line of Text | Order identifier |
| **Amount** | `crd6a_amount` | Currency / Decimal | Uncollected payment balance |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Billing contact email |
| **TransactionStatus** | `crd6a_transactionstatus` | Choice | `Failed`, `Retrying`, `Recovered`, `Abandoned` |
| **RetryCount** | `crd6a_retrycount` | Whole Number | Dunning iteration counter |
| **LastChecked** | `crd6a_lastchecked` | Date and Time | Retry timestamp |

*   **TR-002 (Dataverse Schema - `crd6a_paymentrecoveryaudit`):**
    *   Entity System Name: `crd6a_paymentrecoveryaudit`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_transactionid` (text), `crd6a_outcome` (Choice: `Recovered`, `Escalated`, `Error`), `crd6a_attempts` (Whole Number).

*   **TR-003 (Inbound Failure JSON Schema):**
    ```json
    {
        "type": "object",
        "properties": {
            "TransactionID": { "type": "string" },
            "OrderID": { "type": "string" },
            "Amount": { "type": "number" },
            "CustomerEmail": { "type": "string" },
            "FailureReason": { "type": "string" }
        },
        "required": ["TransactionID", "OrderID", "Amount", "CustomerEmail", "FailureReason"]
    }
    ```

*   **TR-004 (Mock API Charge Endpoint):**
    *   Base URI: `https://jsonplaceholder.typicode.com/posts`
    *   Body sent on POST: `{ "TransactionID": "<TransactionID>", "Amount": <Amount> }`
    *   Condition checks: status code 201 represents success, status code 400+ represents failure.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Finance Director, I want card retries automated, so that we recover failed invoices without operations manually calling customers. | **Given** a failed payment event, **When** flow runs, **Then** up to 3 gateway charges are performed. | High | `FR-001`, `FR-004`, `FR-005`, `FR-006` |
| **US-002** | As a Customer, I want email confirmation when my card is successfully retried, so that I know my subscription remains active. | **Given** a successful retry attempt, **When** payment succeeds, **Then** Dataverse updates to `Recovered` and an email is sent. | High | `FR-008`, `FR-010` |
| **US-003** | As an IT Support Lead, I want exhausted retries escalated on Teams, so that our team can instantly review credit card profile accounts. | **Given** all 3 retries fail, **When** loops terminate, **Then** Dataverse updates to `Failed` and a Teams incident is posted. | High | `FR-009`, `FR-010` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Inbound POST Webhook** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **Initial Dataverse Ledger**   | `BRD-003` | — | `FR-003`           | `US-001` |
| **Do Until Loop Config** | `BRD-002` | `PRD-002` | `FR-004`, `FR-005` | `US-001` |
| **Mock Gateway POST**    | `BRD-002` | — | `FR-006`, `FR-007` | `US-001` |
| **Ledger Success Paths** | `BRD-003`, `BRD-004` | — | `FR-008`, `FR-010` | `US-002` |
| **IT Teams Escalation**  | `BRD-005` | `PRD-003` | `FR-009`, `FR-010` | `US-003` |
| **OneDrive Crash Files** | `BRD-003` | — | `FR-011`           | — |

---

### 10. References
*   [Microsoft Power Automate Request Trigger Reference](https://learn.microsoft.com/en-us/connectors/request/)
*   [Do Until loops control statements in Power Automate](https://learn.microsoft.com/en-us/power-automate/apply-to-each#do-until-control)
*   [HTTP Connector base HTTP POST action rules](https://learn.microsoft.com/en-us/connectors/http/)
*   [Microsoft Teams Post message action parameters](https://learn.microsoft.com/en-us/connectors/teams/#post-message-in-a-chat-or-channel)
