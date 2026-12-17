> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/CloudCostMonitoringPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 2: Real-Time Cloud Cost & Resource Monitoring Platform

This guide covers the core architectural theory, integration mechanics, and design patterns utilized in building an enterprise-grade **Cloud Cost & Resource Monitoring Platform**.

---

### 1. Core Architecture Theory

FinOps Cloud Cost Optimization is a core practice in cloud governance operations. To manage costs and identify runaway cloud services, organizations run daily cost scans:

1.  **Scheduled Check:** Starts execution daily (Recurrence trigger).
2.  **Telemetry Collector:** Pulls usage metrics from cloud provider portals (HTTP REST API).
3.  **Baseline Query:** Fetches rolling 7-day average baseline costs from operational databases.
4.  **Anomaly Auditor:** Computes consumption cost and evaluates cost deviations in-memory.
5.  **Alerting & Invoicing:** Logs daily ledgers, writes audit compliance trails, and alerts FinOps leads.

Automating these steps ensures that cost deviations are detected early, cloud budgets are enforced programmatically, and engineering teams receive immediate notifications to review VM allocations.

---

### 2. Visual Architecture Diagram

The flowchart below demonstrates the scheduled trigger, database reads, API lookups, overage branching, and email alerts:

```mermaid
graph TD
    A["Recurrence Clock: DailyFinOpsScheduler"] --> B["FetchCloudUsageMetrics (HTTP GET)"]
    B --> C["ParseCloudMetrics (Parse JSON)"]
    C --> D["FetchRollingAverage (Dataverse view Get rows)"]
    D --> E["GetRollingAverageRow (Compose: select first)"]
    E --> F["CalculateCurrentDayCost (Compose: VM math formula)"]
    F --> G["CalculateCostDeviation (Compose: Percentage deviation)"]
    G --> H{"EvaluateFinOpsThresholds: Cost > $500 OR Deviation > 150%?"}
    
    %% Overage / Anomaly Path
    H -->|Yes| I["LogDailyCostAnomaly (Microsoft Dataverse Insert: AnomalyFlag=1)"]
    I --> J["RegisterFinOpsAnomalyAudit (Dataverse: ActionRequired)"]
    J --> K["SendFinOpsAlertEmail (Outlook email alert)"]
    K --> L["PostAnomalyToFinOpsTeams (Teams Channel alert)"]
    L --> M["Terminate Flow"]
    
    %% Normal Path
    H -->|No| N["LogDailyCostNormal (Microsoft Dataverse Insert: AnomalyFlag=0)"]
    N --> O["RegisterFinOpsNormalAudit (Dataverse: Normal)"]
    O --> M
    
    %% Exception Handling
    B -.->|Failure/Timeout| P["Catch_Exception_Scope"]
    D -.->|Failure/Timeout| P
    P --> Q["LogPipelineException (OneDrive file)"]
```

---

### 3. Connector & API Mechanics

*   **Daily Recurrence Trigger:** Daily timers automate scheduled tasks. Running scans at off-peak hours (e.g. 01:00 UTC) avoids peak load database queries.
*   **Database View Integration:** The flow retrieves a pre-computed baseline from a Dataverse view (`Vw_SevenDayCostAverage`). This moves computation workload to Microsoft Dataverse, keeping the flow logic simple and fast.
*   **In-Memory Math Expressions:** Using Compose cards with float math functions (`add()`, `mul()`, `div()`, `sub()`) computes costs and deviation percentages dynamically without database read/write roundtrips.

---

### 4. Design Patterns & Best Practices

*   **Logical OR Condition Gates:** Consolidating budget limit alerts (flat amount) and anomaly spikes (percentage growth) inside a single OR statement (`or(budgetBreach, anomalySpike)`) creates a comprehensive alert gate.
*   **Structured Teams Warnings:** Posting markdown notification cards containing complete metadata (Daily Cost, Baseline, Deviation %) aggregates alerts, reducing response times.
*   **Centralized Compliance Registries:** Dataverse ledgers enable management to track cost spikes for monthly reports.

---

### 5. Pitfalls & Performance Gaps

*   **Data Types Mismatch:** API outputs return values as strings.
    *   *Mitigation:* Use explicit casting expressions like `float()` or `int()` before executing arithmetic calculations.
*   **Zero Baseline Division Errors:** If a cloud service is newly deployed, the rolling average is 0, causing division-by-zero crashes.
    *   *Mitigation:* Use Dataverse `COALESCE` statements to return default baselines (e.g. $100) on NULL outcomes.
*   **DLP Policies Constraints:** Ensure that the webhook request trigger, Dataverse, Dataverse, MS Teams, and Outlook connectors reside in identical data policies groups.



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 2: Real-Time Cloud Cost & Resource Monitoring Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **GetRollingAverageRow (Compose)** | `Inputs` | `first(outputs('FetchRollingAverage')?['body/value'])` | Extracts the most recent 7-day baseline spend row from the Dataverse list query. |
| **CalculateCurrentDayCost (Compose)** | `Inputs` | `add(add(mul(float(body('ParseCloudMetrics')?['virtualMachineCount']), 25.5), mul(float(body('ParseCloudMetrics')?['storageGigabytes']), 0.02)), mul(float(body('ParseCloudMetrics')?['networkEgressGB']), 0.08))` | Calculates total daily spend using rate multipliers ($25.50/VM, $0.02/GB storage, $0.08/GB egress). |
| **CalculateCostDeviation (Compose)** | `Inputs` | `sub(outputs('CalculateCurrentDayCost'), float(outputs('GetRollingAverageRow')?['crd6a_totalcostdecimal']))` | Computes absolute dollar variance between current day spend and the historical baseline average. |
| **EvaluateFinOpsThresholds (Condition)** | `Condition Expression` | `or(greater(outputs('CalculateCurrentDayCost'), 500.0), greater(outputs('CalculateCostDeviation'), 150.0))` | Triggers alert condition if current cost exceeds $500 OR deviation exceeds $150 threshold. |
| **RegisterFinOpsAnomalyAudit (Dataverse)** | `crd6a_deviationpercent` | `div(mul(outputs('CalculateCostDeviation'), 100), float(outputs('GetRollingAverageRow')?['crd6a_totalcostdecimal']))` | Calculates percentage cost deviation: ((CostDeviation * 100) / BaselineAmount). |
| **LogDailyCostAnomaly (Dataverse)** | `crd6a_name` | `concat('DailyCost-', utcNow('yyyy-MM-dd'))` | Generates ISO-date formatted ledger title for Dataverse daily spend logging. |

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
