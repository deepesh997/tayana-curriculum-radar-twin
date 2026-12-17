# Lesson 6: Build a Multi-API Data Aggregation Workflow
## Concept Guide • Level 2 Topic 6: Build a Multi-API Data Aggregation Workflow

---

### Overview

Enterprise dashboards require real-time aggregation of customer profile records, support ticket systems, and task trackers to compile unified metrics. Querying these systems individually by hand causes delayed reporting. **Multi-API Data Aggregation** is the process of querying separate REST API services on-demand, parsing response payloads, filtering array properties, calculating analytics, and writing consolidated files and database rows.

This concept guide details multi-API topologies, JSON parsing, array operations, dynamic calculations, and storage options.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Map** data aggregation pipelines to multi-system cloud topologies.
2.  **Verify** JSON schemas to parse HTTP API response payloads.
3.  **Utilize** Filter Array and Select actions to manipulate arrays in memory.
4.  **Perform** dynamic math calculations within low-code expressions.
5.  **Output** consolidated JSON files and SharePoint Online repository log rows.

---

### 1. Multi-API Data Aggregation Topologies

Data aggregation workflows pull metrics from separate REST endpoints and consolidate them into a unified layout:

```mermaid
graph TD
    A["Instant Trigger: Input CustomerID"] --> B["HTTP GET: Profile API"]
    A --> C["HTTP GET: Activity API"]
    A --> D["HTTP GET: Tasks API"]
    B --> E["Parse JSON: Profile"]
    C --> F["Parse JSON: Activity"]
    D --> G["Parse JSON: Tasks"]
    F --> H["Select Action: Extract Ticket Titles"]
    G --> I["Filter Array: Count Completed Tasks"]
    E --> J["Compose Action: Compile Unified JSON Dataset"]
    H --> J
    I --> J
    J --> K["OneDrive: Save Consolidated JSON File"]
    J --> L["SharePoint Online: Insert Aggregate Log Row"]
```

---

### 2. Parse JSON Schema Mapping

Since HTTP connector cards output raw body string payloads, downstream actions require a **Parse JSON** card:
*   **JSON Schema:** A schema definition block specifying data types (string, integer, array, object) for every expected response parameter.
*   **Dynamic Tokens:** Once parsed, parameters are exposed as distinct dynamic content tokens (e.g. `Email`, `Company Name`), removing the need for text parsing formulas.

---

### 3. In-Memory Array Transformations (Select & Filter)

Workflows use data operation cards to structure JSON lists without loops:
*   **Filter Array (Isolating):** Filters tasks arrays to compile lists where completion keys match:
    `completed eq true`
*   **Select (Extracting):** Extracts specific fields (e.g. `title` keys from ticket responses) to build flat text arrays, reducing payload sizes.

---

### 4. Dynamic Mathematical Calculations

Trainees compile customer metrics using expression math functions:
*   **Total Tasks:** `length(body('Parse_Tasks'))`
*   **Completed Tasks:** `length(body('Filter_Completed_Tasks'))`
*   **Completion Rate:** Converts integers to floats to execute division and multiply:
    `mul(div(float(CompletedCount), float(TotalCount)), 100)`

---

### 5. Consolidated Output Routing

Once aggregated, datasets route to destinations:
*   **Unified JSON File:** Saved on OneDrive `/ConsolidatedData/customer_health_summary_{id}.json` to serve as a snapshot.
*   **SharePoint Online repository Entry:** Rows insert to table `Tbl_CustomerMetrics` to support enterprise reporting tools (like Power BI).

---

### 6. References
*   [HTTP Connector Reference Details](https://learn.microsoft.com/en-us/connectors/http/)
*   [SharePoint Online Insert row (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#insert-row-(v2))
*   [Data Operations: Parse JSON, Select, Filter actions](https://learn.microsoft.com/en-us/power-automate/data-operations)
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
