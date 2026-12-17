> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/SaaSUsageMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Real-Time SaaS Subscription & Usage Monitoring Platform

This guide covers the core architectural theory, integration mechanics, and design patterns utilized in building an enterprise-grade **SaaS Subscription & Usage Monitoring Platform**.

---

### 1. Core Architecture Theory

Resource Consumption Monitoring is a staple pattern in modern cloud applications. For SaaS organizations operating on tier-based plans (e.g., Developer, Startup, Enterprise), usage metrics must be collected and monitored regularly:

1.  **Orchestration Engine:** Runs checks at scheduled intervals (Recurrence trigger).
2.  **Bulk Query Layer:** Pulls active subscriptions from system database ledgers.
3.  **Metrics Collector:** Ingests live usage statistics via APIs.
4.  **Overage Evaluator:** Compares usage values against database constraints in-memory.
5.  **Alerting & Invoicing:** Toggles billing status codes and fires alert notifications.

Automating these steps ensures that system resource abuse is detected early, overage charges are captured instantly, and clients receive warnings before service suspensions.

---

### 2. Visual Architecture Diagram

The flowchart below demonstrates the scheduled check lifecycle and overage update branches:

```mermaid
graph TD
    A["Recurrence Clock: DailyUsageScheduler"] --> B["FetchActiveSubscriptions (Microsoft Dataverse)"]
    B -->|Query all non-suspended| C["Apply to each: ProcessSubscriptionUsage Loop"]
    
    %% Loop Steps
    C -->|Concurrency = 20| D["QueryUsageMetricsAPI (HTTP GET)"]
    D --> E["ParseAPIUsageResponse (Parse JSON)"]
    E --> F["ExtractCurrentUsage (Compose: Cast int)"]
    F --> G{"EvaluateUsageOverage: usage > limit?"}
    
    %% Overage Path
    G -->|Yes| H["MarkOverageStatus (Microsoft Dataverse: Overage)"]
    H --> I["RegisterOverageAudit (Dataverse)"]
    I --> J["SendOverageAlertEmail (Outlook)"]
    J --> C
    
    %% Normal Path
    G -->|No| K["UpdateCurrentUsageNormal (Microsoft Dataverse: Normal)"]
    K --> C
    
    %% Exception Handling
    B -.->|Failure/Timeout| L["Catch_Exception_Scope"]
    C -.->|Failure/Timeout| L
    L --> M["LogPipelineException (OneDrive file)"]
```

---

### 3. Connector & API Mechanics

*   **Scheduled Recurrence Trigger:** Unlike webhook triggers that execute dynamically on event POST calls, scheduled recurrence triggers act as time-based clocks, running flows at customizable intervals (e.g., daily at 09:00 UTC).
*   **OData Filter Optimization:** Rather than pulling all historical accounts, the query is filtered: `BillingStatus ne 'Suspended'`. Only active subscriptions are loaded, saving database overhead.
*   **Dynamic Data Casting:** API outputs return strings or generic values. To run math comparisons, values must be cast inside expressions. The formula `int(body('ParseAPIUsageResponse')?['id'])` converts string representations into true integers to prevent logic compilation faults.

---

### 4. Design Patterns & Best Practices

*   **Degree of Parallelism (Concurrency Control):** By default, Apply to Each loops execute sequentially (one row at a time). For thousands of records, this leads to timeouts.
    *   *Best Practice:* Enable Concurrency Control and set the Parallelism Limit to `20` or higher. This queries up to 20 endpoints simultaneously, decreasing overall run durations.
*   **Pagination Threshold Constraints:** Out-of-the-box, the Dataverse connector retrieves a maximum of 100 rows.
    *   *Best Practice:* Enable **Pagination** inside action settings and configure the threshold to `5000` rows.
*   **Dataverse Compliance Ledger:** Logging warnings to Dataverse tables tracks history, allowing finance teams to audit overage periods.

---

### 5. Pitfalls & Performance Gaps

*   **Throttling & 429 Status Codes:** High concurrency can flood target APIs, triggering rate-limiting errors.
    *   *Mitigation:* Introduce a Delay step inside the loop, or reduce the concurrency limit to safely match API rate restrictions.
*   **DLP Policies Constraints:** Ensure that the Recurrence trigger, Dataverse, HTTP, and Dataverse connectors reside in allowed data groups inside the Power Platform Admin center.



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 10: Real-Time SaaS Subscription & Usage Monitoring Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **ExtractCurrentUsage (Compose)** | `Inputs` | `mul(int(body('ParseAPIUsageResponse')?['usageUnits']), 1)` | Extracts integer usage units consumed from customer API response. |
| **EvaluateUsageOverage (Condition)** | `Condition Expression` | `greater(outputs('ExtractCurrentUsage'), int(items('ProcessSubscriptionUsage')?['crd6a_usagelimit']))` | Evaluates if metered consumption has exceeded the customer's allocated plan quota. |
| **RegisterOverageAudit (Dataverse)** | `crd6a_overageamount` | `sub(outputs('ExtractCurrentUsage'), int(items('ProcessSubscriptionUsage')?['crd6a_usagelimit']))` | Calculates billable overage units: (CurrentUsage - UsageLimit). |
| **RegisterOverageAudit (Dataverse)** | `crd6a_warningsentdate` | `utcNow()` | Records exact timestamp when quota overage warning was dispatched. |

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
