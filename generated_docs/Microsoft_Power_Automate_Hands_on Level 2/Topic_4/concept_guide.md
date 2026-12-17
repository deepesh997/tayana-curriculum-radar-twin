> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/FraudMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 4: Real-Time Fraud & Transaction Monitoring Platform

This guide covers the core architectural theory, integration mechanics, and design patterns utilized in building an enterprise-grade **Real-Time Fraud & Transaction Monitoring Platform**.

---

### 1. Core Architecture Theory

Fraud Prevention Engines require real-time processing and dynamic rule evaluations. When a customer charges a card, the transaction must pass logical risk checks:

1.  **Ingestion:** Receives transaction details instantly from card terminals (HTTP Webhook trigger).
2.  **Lookup:** Queries core ledgers to check active customer risk parameters.
3.  **Risk Auditor:** Computes multi-factor risk policies (Location, Limits, Risk score thresholds) in-memory.
4.  **Transaction Router:** Branches writes based on approved or declined outcomes.
5.  **Incident Dispatcher:** Alerts fraud operations teams of suspicious blocks via MS Teams.

Performing these audits in-memory decreases transaction processing latency, prevents customer service dropouts, and logs audit events to CRM ledgers automatically.

---

### 2. Visual Architecture Diagram

The flowchart below demonstrates the webhook ingestion, OData queries, logical checks, and output routing:

```mermaid
graph TD
    A["Merchant Transaction Hook"] -->|HTTP POST JSON| B("ReceiveTransactionWebhook")
    B --> C["ParseTransactionJSON"]
    C --> D["QueryRiskProfile (Microsoft Dataverse Get rows)"]
    D --> E["GetProfileRow (Compose: select first)"]
    E --> F["Evaluate Risk Checks in Compose Cards"]
    
    %% Risk Checks
    F --> G["EvaluateLocationMismatch (Compose)"]
    F --> H["EvaluateLimitBreach (Compose)"]
    F --> I["EvaluateRiskScore (Compose)"]
    
    G --> J{"CheckFraudRiskRules: Mismatch OR Limit OR HighRisk?"}
    H --> J
    I --> J
    
    %% Approved Path
    J -->|No| K["LogApprovedTransaction (Dataverse Ledger: Approved)"]
    K --> L["RegisterApprovedAudit (Dataverse)"]
    L --> M["Terminate Flow (Success)"]
    
    %% Declined Path
    J -->|Yes| N["LogDeclinedTransaction (Dataverse Ledger: Declined)"]
    N --> O["RegisterFraudAudit (Dataverse: Declined)"]
    O --> P["SendCardBlockedEmail (Outlook alert to Cardholder)"]
    P --> Q["PostFraudAlertToOpsTeams (Teams Channel alert)"]
    
    %% Exception Handling
    B -.->|Failure/Timeout| R["Catch_Exception_Scope"]
    R --> S["LogPipelineException (OneDrive file)"]
    S --> T["RegisterSystemErrorAudit (Dataverse: Error)"]
```

---

### 3. Connector & API Mechanics

*   **Webhook Ingestion Endpoint:** Webhook POST triggers allow payment terminals to push details. The payload carries card data, amounts, and location identifiers.
*   **OData Profile Filtering:** To keep transactions under 3 seconds, the flow uses OData filtering (`CardNumber eq '<Card>'`) to target only the active card's risk row.
*   **Multi-Factor Logical Ors:** Comparing multiple separate fields (CountryCode, Amount, RiskScore) is executed inside Compose cards using Logic App functions. The nested expression `or(or(LocationMismatch, LimitBreach), HighRisk)` acts as a gate; if any check is true, the flow branches to the decline steps.

---

### 4. Design Patterns & Best Practices

*   **In-Memory Evaluations:** Validating location strings and comparing integer thresholds in-memory prevents redundant database read/write calls, reducing run times.
*   **Structured Incident Posting:** When cards are blocked, Teams alerts detail the CardNumber, Amount, and specific triggered rule (e.g. Location Mismatch), helping operations review files.
*   **Centralized Compliance Registries:** Logging outcomes to Dataverse provides compliance histories.

---

### 5. Pitfalls & Performance Gaps

*   **Type Casting Failures:** OData results return numbers as strings.
    *   *Best Practice:* Wrap profile values in integer casts like `int()` before comparing numbers to prevent flow runtime errors.
*   **DLP Policies Constraints:** Ensure that the webhook trigger, Microsoft Dataverse, Dataverse, MS Teams, and Outlook connectors reside in matching DLP environment groups.



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 4: Real-Time Fraud & Transaction Monitoring Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **GetProfileRow (Compose)** | `Inputs` | `first(outputs('QueryRiskProfile')?['body/value'])` | Extracts customer fraud risk profile record from Dataverse list rows query. |
| **EvaluateLocationMismatch (Compose)** | `Inputs` | `not(equals(outputs('GetProfileRow')?['crd6a_countrycode'], body('ParseTransactionJSON')?['CountryCode']))` | Returns true if transaction origin country does not match cardholder registered country. |
| **EvaluateLimitBreach (Compose)** | `Inputs` | `greater(float(body('ParseTransactionJSON')?['Amount']), float(outputs('GetProfileRow')?['crd6a_dailyamountlimit']))` | Returns true if charge amount exceeds the cardholder's daily allowable spend limit. |
| **EvaluateRiskScore (Compose)** | `Inputs` | `greater(int(outputs('GetProfileRow')?['crd6a_riskscore']), 75)` | Returns true if customer baseline risk profile score exceeds high-risk threshold (75/100). |
| **CheckFraudRiskRules (Condition)** | `Condition Expression` | `or(or(outputs('EvaluateLocationMismatch'), outputs('EvaluateLimitBreach')), outputs('EvaluateRiskScore'))` | Composite boolean expression triggering transaction decline if ANY risk criteria is met. |
| **LogDeclinedTransaction (Dataverse)** | `crd6a_flaggedreason` | `concat('Fraud Rule Triggered. GeoMismatch: ', outputs('EvaluateLocationMismatch'), ', LimitBreach: ', outputs('EvaluateLimitBreach'), ', HighRiskScore: ', outputs('EvaluateRiskScore'))` | Assembles audit trail explanation string detailing which exact risk rules failed. |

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
