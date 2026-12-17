> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PriceIntelligencePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Real-Time Price & Competitor Intelligence Platform

This guide covers the core architectural theory, integration mechanics, and design patterns utilized in building an enterprise-grade **Price & Competitor Intelligence Platform**.

---

### 1. Core Architecture Theory

Competitor Pricing Auditing is a standard pattern in retail and subscription pricing systems. To maintain market competitiveness, organizations run scheduled automated price check routines:

1.  **Orchestration Engine:** Runs checks at scheduled intervals (Recurrence trigger).
2.  **Catalog Ingest Layer:** Pulls active products from system database catalogs.
3.  **Metrics Collector:** Queries competitor pricing APIs dynamically.
4.  **Deviation Calculator:** Computes pricing differences and percentage margins in-memory.
5.  **Alerting & Invoicing:** Toggles billing status codes and fires alert notifications.

Automating these steps ensures that competitor price adjustments are detected early, price history is preserved for sales auditing, and analysts receive warnings to adjust active pricing campaigns.

---

### 2. Visual Architecture Diagram

The flowchart below demonstrates the scheduled trigger, OData queries, parallel checks, and alert routing:

```mermaid
graph TD
    A["Recurrence Clock: HourlyPricingScheduler"] --> B["FetchProductCatalog (Microsoft Dataverse Get rows)"]
    B -->|Query active products| C["Apply to each: ProcessProducts Loop"]
    
    %% Loop Steps
    C -->|Concurrency = 15| D["QueryCompetitorAPI (HTTP GET)"]
    D --> E["ParseCompetitorResponse (Parse JSON)"]
    E --> F["ExtractCompetitorPrice (Compose: Cast float)"]
    F --> G["CalculatePriceDifference (Compose: subtraction)"]
    G --> H["CalculateDeviationPercentage (Compose: division)"]
    H --> I{"CheckPriceDeviation: Diff > 0?"}
    
    %% Deviation Detected Path
    I -->|Yes| J["LogCompetitorPriceHistory (Microsoft Dataverse Insert)"]
    J --> K["RegisterPriceOverageAudit (Dataverse: ActionRequired)"]
    K --> L["SendPriceDeviationEmail (Outlook email alert)"]
    L --> C
    
    %% Normal Path
    I -->|No| M["LogNormalPriceHistory (Microsoft Dataverse Insert)"]
    M --> C
    
    %% Exception Handling
    B -.->|Failure/Timeout| N["Catch_Exception_Scope"]
    C -.->|Failure/Timeout| N
    N --> O["LogPipelineException (OneDrive file)"]
```

---

### 3. Connector & API Mechanics

*   **Scheduled Recurrence Trigger:** Unlike webhook triggers that execute dynamically on event POST calls, scheduled recurrence triggers act as time-based clocks, running flows at customizable intervals (e.g., hourly or daily).
*   **OData Dataverse OData queries:** Rather than pulling all historical accounts, the query is filtered: `BillingStatus ne 'Suspended'`. Only active subscriptions are loaded, saving database overhead.
*   **Dynamic Data Casting:** API outputs return strings or generic values. To run math comparisons, values must be cast inside expressions. The formula `float(body('ParseCompetitorResponse')?['body'])` converts string representations into true decimals to prevent flow runtime errors.

---

### 4. Design Patterns & Best Practices

*   **Degree of Parallelism (Concurrency Control):** By default, Apply to Each loops execute sequentially. For thousands of records, this leads to timeouts.
    *   *Best Practice:* Enable Concurrency Control and set the Parallelism Limit to `15` or higher. This queries up to 15 competitor endpoints simultaneously, decreasing overall run durations.
*   **Pagination Threshold Constraints:** Out-of-the-box, the Dataverse connector retrieves a maximum of 100 rows.
    *   *Best Practice:* Enable **Pagination** inside action settings and configure the threshold to `5000` rows.
*   **Dataverse Compliance Ledger:** Logging warnings to Dataverse tables tracks history, allowing finance teams to audit pricing change periods.

---

### 5. Pitfalls & Performance Gaps

*   **Throttling & 429 Status Codes:** High concurrency can flood target APIs, triggering rate-limiting errors.
    *   *Mitigation:* Introduce a Delay step inside the loop, or reduce the concurrency limit to safely match API rate restrictions.
*   **DLP Policies Constraints:** Ensure that the Recurrence trigger, Dataverse, HTTP, and Dataverse connectors reside in allowed data groups inside the Power Platform Admin center.



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 9: Real-Time Price & Competitor Intelligence Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **ExtractCompetitorPrice (Compose)** | `Inputs` | `float(first(body('ParseCompetitorResponse'))?['price'])` | Converts competitor price from API response payload string/number to a floating point number. |
| **CalculatePriceDifference (Compose)** | `Inputs` | `sub(float(items('ProcessProducts')?['crd6a_ourprice']), outputs('ExtractCompetitorPrice'))` | Calculates price variance: (OurPrice - CompetitorPrice). Positive values indicate competitor is cheaper. |
| **CalculateDeviationPercentage (Compose)** | `Inputs` | `mul(div(outputs('CalculatePriceDifference'), float(items('ProcessProducts')?['crd6a_ourprice'])), 100)` | Calculates variance percentage: ((PriceDifference / OurPrice) * 100). |
| **CheckPriceDeviation (Condition)** | `Condition Expression` | `greater(outputs('CalculateDeviationPercentage'), 10.0)` | Triggers alert condition if competitor undercuts company price by more than 10.0%. |
| **LogCompetitorPriceHistory (Dataverse)** | `crd6a_auditid` | `concat('AUD-', guid())` | Generates unique audit identifier for historical price tracking in Dataverse. |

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
