> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PaymentRecoveryPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 8: Real-Time Payment Failure & Recovery System

This guide covers the core architectural theory, integration mechanics, and design patterns utilized in building an enterprise-grade **Real-Time Payment Failure & Recovery System**.

---

### 1. Core Architecture Theory

Automatic Transaction Recovery is a critical pattern in financial engineering. Credit card processing errors are frequently transient (e.g., bank connection dropouts, gateway API latency). Rather than failing immediately, systems utilize automated retry loops:

1.  **Detection Layer:** Ingests transaction failure notifications immediately.
2.  **Retry Orchestrator:** Runs iterative charge calls with delay offsets.
3.  **Compensating Actions:** Toggles transaction status states in ledger databases.
4.  **Escalation Layer:** Flags critical/permanent failure states to operational channels (e.g., MS Teams).

Executing retry attempts inside automated cloud loops reduces manual staff interventions, protects customer subscription retention rates, and keeps databases synchronized.

---

### 2. Visual Architecture Diagram

The flowchart below illustrates the execution iteration loop and post-loop check branches:

```mermaid
graph TD
    A["Gateway Failure Webhook"] -->|HTTP POST JSON| B("ReceivePaymentFailureWebhook")
    B --> C["ParseFailurePayload"]
    C --> D["LogInitialFailure (Microsoft Dataverse: PendingRetry)"]
    D --> E["Initialize Variables (RetryCounter = 0, Resolved = false)"]
    E --> F{"Loop: RetryTransactionLoop"}
    
    %% Inside Loop
    F -->|resolved = false AND counter < 3| G["RetryPaymentCharge (HTTP POST)"]
    G --> H{"Is Status 201?"}
    H -->|Yes| I["Set Resolved = true"]
    I --> J["MarkTransactionRecovered (Dataverse: Recovered)"]
    J --> K["RegisterSuccessRecoveryAudit (Dataverse)"]
    K --> L["SendRecoverySuccessEmail (Outlook)"]
    L --> F
    
    H -->|No| M["Increment RetryCounter by 1"]
    M --> N["IncrementRetryLedger (Dataverse: Update RetryCount)"]
    N --> O["WaitBeforeNextRetry (Delay 15s)"]
    O --> F
    
    %% Post-Loop Branch
    F -->|resolved = true OR counter == 3| P{"Is Resolved == false?"}
    P -->|No| Q["Terminated Flow (Success)"]
    P -->|Yes| R["MarkTransactionFailed (Dataverse: Failed)"]
    R --> S["RegisterFailedRecoveryAudit (Dataverse: Escalated)"]
    S --> T["PostEscalationToTeams (Teams Channel alert)"]
    T --> U["SendServiceSuspendedEmail (Outlook)"]
    U --> V["Terminated Flow (Failed)"]
```

---

### 3. Connector & API Mechanics

*   **Webhook Failure Ingestion:** Webhooks push failure events immediately when they happen. The HTTP POST webhook body contains parameters like `TransactionID` and `CustomerEmail`, allowing the flow to run instantly.
*   **The Do Until Loop Block:** A standard loop (`Apply to each`) iterates over arrays. The `Do until` block, however, checks logical evaluation equations at the end of each pass. The condition `@or(equals(variables('RetryCounter'), 3), equals(variables('IsPaymentResolved'), true))` ensures that the loop exits early upon success, or terminates after exactly 3 runs.
*   **REST API Integration (POST Charge):** Inside the loop, the HTTP card POSTs a charge command to the payment gateway database. The status header return `201` maps to successfully processed charges, whereas `400` or `500` outputs trigger the retry wait delays.

---

### 4. Design Patterns & Best Practices

*   **Loop Concurrency Limits:** It is critical to adjust Do Until loop count limits from their default values (which is 60) down to `3`. If left unchanged, an infinite loop could run 60 times, locking resources and generating large API usage bills.
*   **Structured Incident Posting:** When transactions fail completely, posting cards to MS Teams channels aggregates alert metadata (Transaction ID, Amount, Reason) to let engineers review the account context in their primary chat tools without opening database tables.
*   **OneDrive Try-Catch Log Scopes:** Scope boundaries encapsulate loop checks. If database queries time out or connections drop, the compiler skips to the `Catch_Exception_Scope` to write failure details to `/PowerAutomateWork/Payments/SyncLogs/recovery_failures.txt`.

---

### 5. Pitfalls & Performance Gaps

*   **DLP Policies Constraints:** Office 365 Outlook, Dataverse, and HTTP connectors must reside in the same Data Loss Prevention (DLP) environment group. If partitioned, standard connectors cannot share parameters with HTTP premium connectors.
*   **API Rate Limit Throttling:** Rapid, automated retries without wait steps can trigger API gateway bans.
    *   *Best Practice:* Always include a **Delay** action inside the retry loop to implement backoff pause periods.



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 8: Real-Time Payment Failure & Recovery System** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **InitializeRetryCounter (Initialize variable)** | `Value` | `0` | Initializes integer retry counter variable 'RetryCount' to 0. |
| **InitializeResolvedFlag (Initialize variable)** | `Value` | `false` | Initializes boolean flag 'IsPaymentResolved' to false. |
| **RetryTransactionLoop (Until)** | `Condition Expression` | `or(equals(variables('IsPaymentResolved'), true), greaterOrEquals(variables('RetryCount'), 3))` | Loops Until payment charge succeeds OR retry counter reaches 3 maximum retry attempts. |
| **IncrementRetryCount (Set variable)** | `Value` | `add(variables('RetryCount'), 1)` | Increments the retry attempt variable by 1 on each loop iteration. |
| **EvaluateFinalLoopStatus (Condition)** | `Condition Expression` | `equals(variables('IsPaymentResolved'), false)` | Validates if all retries were exhausted without success, triggering account suspension. |

#### 💡 How to Enter Expressions in Power Automate Maker Portal
1. Click on the action input field or parameter where the expression is required.
2. In the dynamic content popup menu that appears on the right side, switch from **Dynamic content** to the **Expression** tab (`fx`).
3. Type or paste the exact formula string shown in the table above **WITHOUT** typing an `@` sign at the beginning (Power Automate automatically handles the `@` prefix).
4. Click **OK** or **Add** to insert the pink expression token into the input parameter.
5. For text fields combining plain text and expressions (e.g. email bodies or subject lines), type your text directly in the box and insert dynamic tokens inline using the syntax `@Ellipsis`.

#### ⚠️ Critical Expression Gotchas & Rules
* **OData Filter String Literals:** In Dataverse `$filter` expressions, string comparisons **must be enclosed in single quotes** (e.g. `crd6a_category eq '@Ellipsis'`). Numeric comparisons (such as status codes or integer counts) must **never** be quoted (e.g. `crd6a_ticketstatus eq 878550000`).
* **Lowercased Schema Names:** Always use the lowercase schema name (e.g. `crd6a_category`), never user-facing display names (`Category`).
* **Safe Navigation Operator (`?`):** Always include `?` before indexing JSON keys (e.g. `body('ParseJSON')?['Field']`) to prevent flow crashes when an optional property is null.
* **Timestamp Comparisons:** For date calculations, convert date strings to integer ticks using `ticks(timestamp_string)`. One tick equals 100 nanoseconds (10,000,000 ticks = 1 second; 36,000,000,000 ticks = 1 hour).
