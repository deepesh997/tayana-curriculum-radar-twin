# Lesson 3: Build a Bulk Data Migration Engine
## Concept Guide • Level 2 Topic 3: Build a Bulk Data Migration Engine

---

### Overview

Enterprise migrations require moving large volumes of transactional data (e.g. employee catalogs or client logs) from spreadsheet files into relational databases. Querying and validating database records row-by-row inside a loop creates an integration bottleneck, leading to API timeouts. **Scalable Data Migration** architectures pull validation keys in bulk, filter rows in memory, and load datasets in parallel.

This concept guide details bulk migration patterns, Excel pagination configurations, in-memory array operations, connection optimization, and loop concurrency.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Map** bulk data migration stages to enterprise ETL patterns.
2.  **Enable** pagination configurations in Excel Online connectors to read large tables.
3.  **Optimize** duplicate checking using in-memory array filtering (Select and Filter Array).
4.  **Configure** parallel write loops with concurrency controls set to `50`.
5.  **Design** migration JSON summary metrics reports.

---

### 1. In-Memory Array Filtering vs. Row-by-Row Lookups

A common bottleneck in database sync flows is performing a database read for every row in a loop (row-by-row lookup):

```
Row-by-Row Bottleneck (Bad Pattern):
[ Excel Rows (1,000 items) ] ---> [ Apply to each ]
                                         |
                                         +---> [ SharePoint Online query matching ID ]
                                         |     (1,000 DB round-trips = Slow/Locking)
                                         v
                                  [ Insert/Update ]
```

```
In-Memory Optimization (Scalable Pattern):
[ SharePoint Online: Get rows ] ---> [ Select Emails Array ] (1 SharePoint round-trip)
                                      |
                                      v
[ Excel Rows (1,000 items) ] ---> [ Filter Array ]
                                      |
                                      +---> Inserts: Excel items not in SharePoint array
                                      |     (Filtered in-memory = Instant)
                                      +---> Updates: Excel items in SharePoint array
                                      |
                                      v
                             [ Concurrent Loops ] (Fast writes)
```

By retrieving existing emails from SharePoint Online in a single step at the start, mapping them to a string array via **Select**, and running **Filter Array** in memory, the flow reduces database round-trips from thousands to one.

---

### 2. Excel Online Connector Pagination settings

By default, the Excel Online action **List rows present in a table** only returns the first 256 rows:
*   **Pagination Configuration:** Trainees navigate to action settings and toggle **Pagination** to **On**.
*   **Threshold:** Setting the threshold limit to `5000` tells the integration engine to retrieve up to 5,000 rows, allowing the pipeline to scale.

---

### 3. Parallel Writing Concurrency

SharePoint Online repositorys support multiple concurrent connection threads. To utilize this capacity:
*   **Concurrency Settings:** Trainees enable Concurrency Control in loop settings and slide the degree of parallelism to `50`. This initiates up to 50 concurrent SharePoint writes, increasing dataset migration throughput.

---

### 4. Migration Status Reporting

Migrations require tracking success rates. Power Automate registers loop execution metrics:
*   **Log Reports:** The flow logs run parameters to a OneDrive JSON file:
    *   `BatchRunTime`: Date and time of migration.
    *   `SuccessCount`: Sum of successfully inserted or updated rows.
    *   `TotalProcessed`: Total rows parsed from the source sheet.

---

### 5. Glossary of Bulk Migration Terms

| Term | Definition |
| :--- | :--- |
| **Bulk Loading** | Ingesting large volumes of records in a single batch rather than row-by-row. |
| **Excel Table** | A formatted grid in Excel containing headers and data columns, required by Power Automate. |
| **Select Action** | A data operation card that extracts specific properties from an array of objects into a flat array. |
| **Filter Array** | A data operation card that filters an array of items based on matching criteria. |
| **Pagination** | An integration setting that retrieves large datasets in consecutive pages to bypass connector caps. |

---

### 6. References
*   [Excel Online (Business) Connector details](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)
*   [SharePoint Online Get rows (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Data Operations: Select and Filter Array actions](https://learn.microsoft.com/en-us/power-automate/data-operations)
*   [Configure loop settings and pagination limits](https://learn.microsoft.com/en-us/power-automate/apply-to-each#concurrency-control)
