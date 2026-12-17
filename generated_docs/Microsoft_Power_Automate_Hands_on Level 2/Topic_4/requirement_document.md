# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 4: Real-Time Fraud & Transaction Monitoring Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/FraudMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time Fraud & Transaction Monitoring Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a high-security **Real-Time Fraud & Transaction Monitoring Platform** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by credit card transaction events (HTTP Request trigger) that queries customer risk profiles from an operational Microsoft Dataverse environment, validates risk criteria in-memory (evaluates country codes mismatch, checks transaction amount thresholds, and audits customer risk scores), declines suspicious charges, logs outcomes to Dataverse ledger tables, updates Dataverse audits, emails card-blocking warnings to customers, and escalates high-risk fraud alerts to operations channels in Microsoft Teams.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/Fraud/SyncLogs/` to log error metrics.
    *   Triggering the flow dynamically using an HTTP POST webhook containing transaction payloads.
    *   Implementing JSON payload validation using the **Parse JSON** card.
    *   Provisioning two Microsoft Dataverse tables: `crd6a_fraudriskprofile` (risk parameters) and `crd6a_transactionledger` (charge histories).
    *   Re-querying Microsoft Dataverse risk profile tables using OData filters on `CardNumber`.
    *   Evaluating risk conditions in-memory using logic checks (Location mismatch check, transaction limit check, and ProfileRiskScore audit check).
    *   Branching logic paths (Condition cards) to approve or decline transactions.
    *   Writing entries to `crd6a_transactionledger` with final status codes (`Approved` or `Declined`).
    *   Creating audit rows in Microsoft Dataverse `crd6a_fraudalertlog` to track fraud alerts.
    *   Sending card-suspension alerts to customers via standard Outlook email connectors.
    *   Posting critical alert messages containing customer context to Microsoft Teams operations channels.
    *   Integrating Try/Catch scopes to log run exceptions.
*   **Out of Scope:**
    *   Integrating physical hardware HSM (Hardware Security Module) decryption gateways.
    *   Implementing active bank clearing settlement networks.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize HTTP, Dataverse, and Microsoft Dataverse connectors), OneDrive, and Teams.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Real-Time Fraud Assessment | Inbound transactions must be audited against risk profiles instantly to block fraud before settlement. | High |
| **BRD-002** | Multi-Factor Risk Analysis | The system must calculate location mismatches, transaction limits, and risk profiles in-memory. | High |
| **BRD-003** | Permanent Audit Logs | All approved and declined charges, along with triggered rules, must log to a CRM compliance registry. | High |
| **BRD-004** | Direct Card Block Notice | Customers must receive instant email notifications if their credit card is blocked due to suspicious activity. | High |
| **BRD-005** | High-Priority Ops Escalation | Flagged fraud attempts must alert operations channels on MS Teams to start security reviews. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Ingest Webhook Endpoint | Accepts transaction JSON payloads instantly from payment terminals. | High |
| **PRD-002** | In-Memory Rule Evaluator | Runs logical check gates comparing countries and limits without coding. | High |
| **PRD-003** | Operations Channel Alerter | Automatically flags security channels with complete transaction metadata. | High |
| **PRD-004** | Solution Packaging | Groups configurations to support safe promotion across development and prod. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Webhook Trigger | The flow shall expose a POST endpoint to receive credit card transactions. | High |
| **FR-002** | Schema Parsing | The flow shall parse variables: `TransactionID`, `CardNumber`, `Amount`, `CountryCode`. | High |
| **FR-003** | Dataverse Profile Fetch | The flow shall query Dataverse table `crd6a_fraudriskprofile` OData filter on `CardNumber`. | High |
| **FR-004** | Location Match Check | The flow shall verify if transaction `CountryCode` matches profile `CountryCode`. | High |
| **FR-005** | Limit Check | The flow shall verify if transaction `Amount` is within profile `DailyAmountLimit` limits. | High |
| **FR-006** | Decline Branch | If location mismatch, limit breach, or risk score > 80, Dataverse status set to `Declined` and alert sent. | High |
| **FR-007** | Approve Branch | If all checks pass, write to Dataverse transaction ledger with status `Approved`. | High |
| **FR-008** | Customer Warning Email | If declined, the flow shall email a card-blocked warning notification to the customer. | High |
| **FR-009** | Teams Post | If declined, the flow shall post a card alert incident to MS Teams operations. | High |
| **FR-010** | Dataverse Audit | The flow shall log all outcomes (`Approved`, `Declined`) to Dataverse. | High |
| **FR-011** | Try-Catch Log | If errors occur, the flow shall write diagnostics to `/PowerAutomateWork/Fraud/SyncLogs/fraud_failures.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Webhook ingestion, multi-factor check, and database logging must run under 3 seconds. | Run history audit |
| **NFR-002** | Security | Customer credentials and database details must be parameterized inside solution environments. | Settings review |
| **NFR-003** | Accuracy | Fraud rules must validate exact string comparisons for location values to prevent false blocks. | Testing verification |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Risk Profile & Transaction Ledger Schemas):**
    *   **Table 1: Fraud Risk Profile (`crd6a_fraudriskprofile`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **CardNumber** | `crd6a_cardnumber` | Single Line of Text | Primary card identifier |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Cardholder email |
| **RiskScore** | `crd6a_riskscore` | Whole Number | Risk score (0 - 100) |
| **CountryCode** | `crd6a_countrycode` | Single Line of Text | Registered home country |
| **DailyAmountLimit** | `crd6a_dailyamountlimit` | Currency / Decimal | Daily spend cap |

    *   **Table 2: Transaction Ledger (`crd6a_transactionledger`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **TransactionID** | `crd6a_transactionid` | Single Line of Text | Transaction code |
| **CardNumber** | `crd6a_cardnumber` | Single Line of Text | Card reference |
| **Amount** | `crd6a_amount` | Currency / Decimal | Transaction amount |
| **CountryCode** | `crd6a_countrycode` | Single Line of Text | Inbound transaction country |
| **TransactionStatus** | `crd6a_transactionstatus` | Choice | `Approved`, `Flagged`, `Blocked` |
| **FlaggedReason** | `crd6a_flaggedreason` | Single Line of Text | Rule failure trigger |
| **Timestamp** | `crd6a_timestamp` | Date and Time | Processing time |

    *   **Risk Profile Seed Data:**

| CardNumber | CustomerEmail | RiskScore | CountryCode | DailyAmountLimit |
| :--- | :--- | :--- | :--- | :--- |
| `CARD-1111-2222` | alex@company.com | 15 | US | $5,000.00 |
| `CARD-3333-4444` | sam@global.org | 85 | CA | $1,000.00 |
| `CARD-5555-6666` | jordan@fintech.io | 40 | GB | $3,000.00 |

*   **TR-002 (Dataverse Schema - `crd6a_fraudalertlog`):**
    *   Entity System Name: `crd6a_fraudalertlog`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_transactionid` (text), `crd6a_riskfactorscore` (Whole Number), `crd6a_triggeredrules` (text), `crd6a_auditstatus` (Choice: `Approved`, `Declined`, `Error`).

*   **TR-003 (Inbound Transaction JSON Schema):**
    ```json
    {
        "type": "object",
        "properties": {
            "TransactionID": { "type": "string" },
            "CardNumber": { "type": "string" },
            "Amount": { "type": "number" },
            "CountryCode": { "type": "string" }
        },
        "required": ["TransactionID", "CardNumber", "Amount", "CountryCode"]
    }
    ```

*   **TR-004 (OData Dataverse Filter Query):**
    *   Filter query: `CardNumber eq '@{body('ParseTransactionJSON')?['CardNumber']}'`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Risk Manager, I want credit card payments audited against customer countries in-memory, so that foreign transactions are flagged immediately. | **Given** an inbound transaction, **When** CountryCode does not match profile, **Then** transaction is declined. | High | `FR-001`, `FR-003`, `FR-004`, `FR-006` |
| **US-002** | As a Customer, I want an instant email alert when my card is declined due to fraud checks, so that I can call the bank immediately. | **Given** a declined transaction, **When** status updates in Dataverse, **Then** a warning email is sent to my account. | High | `FR-006`, `FR-008` |
| **US-003** | As a Security Analyst, I want fraud alerts posted to MS Teams, so that our team can instantly review high-risk cards. | **Given** a blocked transaction event, **When** processed, **Then** a Teams channel alert is posted containing the risk details. | High | `FR-009`, `FR-010` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Webhook POST Endpoint** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **Dataverse Profile Lookup**   | `BRD-001` | — | `FR-003`           | `US-001` |
| **Location & Limit Math** | `BRD-002` | `PRD-002` | `FR-004`, `FR-005` | `US-001` |
| **Approved Ledger Path** | `BRD-003` | — | `FR-007`           | `US-001` |
| **Declined / Block Path** | `BRD-003` | — | `FR-006`, `FR-010` | `US-001`, `US-002` |
| **Outlook Block Notification**| `BRD-004` | — | `FR-008`       | `US-002` |
| **Teams Ops Channel post**| `BRD-005` | `PRD-003` | `FR-009`           | `US-003` |
| **OneDrive Crash Files** | `BRD-001` | — | `FR-011`           | — |

---

### 10. References
*   [Microsoft Power Automate Request Trigger connector reference](https://learn.microsoft.com/en-us/connectors/request/)
*   [Microsoft Dataverse Get rows (V2) OData syntax configurations](https://learn.microsoft.com/en-us/connectors/dataverse/#get-rows-(v2))
*   [Microsoft Teams Post message action rules](https://learn.microsoft.com/en-us/connectors/teams/#post-message-in-a-chat-or-channel)
*   [Data Operations: Parse JSON action specifications](https://learn.microsoft.com/en-us/power-automate/data-operations)
