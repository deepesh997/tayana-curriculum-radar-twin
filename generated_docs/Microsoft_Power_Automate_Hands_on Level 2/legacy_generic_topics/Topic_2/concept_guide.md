# Lesson 2: Build an Intelligent Data Validation Pipeline
## Concept Guide • Level 2 Topic 2: Build an Intelligent Data Validation Pipeline

---

### Overview

In enterprise application architectures, incoming data from third-party partners often arrives in non-standardized formats (e.g. erratic letter capitalization, varying phone structures, or containing duplicate entries). **Intelligent Data Validation** is the process of intercepting raw data streams, parsing text inputs, standardizing layouts, validating values, checking for duplicate keys, and writing clean outputs.

This concept guide details ETL structures, CSV text parsing, string standardizations, data type casting, duplicate check matching, and parallel concurrency.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Map** data validation pipelines to standard ETL (Extract, Transform, Load) patterns.
2.  **Parse** CSV text files utilizing carriage return string splits.
3.  **Format** names to Title Case and telephone numbers to E.164 templates using low-code expressions.
4.  **Cast** data types to perform range checks.
5.  **Detect** duplicate entries by querying SharePoint Online ledgers.
6.  **Increase** pipeline throughput using concurrency controls.

---

### 1. Enterprise Validation Pipelines (ETL)

Data validation pipelines follow a standard ETL architecture:

```
[ EXTRACT ]   --> Trigger: New CSV file uploaded to OneDrive
                     |
                     v
[ TRANSFORM ] --> Parse rows, format text to Title Case,
                  format phone to E.164, check email syntax,
                  and lookup duplicates in database
                     |
                     v
[ LOAD ]      --> Insert new rows or update duplicates (SharePoint)
```

By validating fields *before* writing to tables, databases remain clean, structured, and free of corrupt records.

---

### 2. Parsing CSV Strings in Power Automate

CSV files are raw text strings. Power Automate parses CSV sheets without premium tools:
*   **Carriage Return Split:** The file content is split into an array of rows using the expression:
    `split(outputs('Get_file_content')?['body'], decodeUriComponent('%0A'))`
*   **Row Parsing:** The flow loops through each row and splits the columns by comma:
    `split(item(), ',')`
*   *Note: Trainees learn to use indexing (e.g., `rowArray[0]` for ID, `rowArray[1]` for Name) to map CSV fields.*

---

### 3. String Casing and Phone Standardization Formulas

*   **Title Case (Capitalization):** Convert text like `mICHAEL` to `Michael`:
    `concat(toUpper(substring(variables('VarName'), 0, 1)), toLower(substring(variables('VarName'), 1)))`
*   **E.164 Phone Format:** Clean symbols (spaces, dashes) and structure numbers to standard templates (`+1-XXX-XXX-XXXX`):
    `concat('+1-', substring(variables('CleanPhone'), 0, 3), '-', substring(variables('CleanPhone'), 3, 3), '-', substring(variables('CleanPhone'), 6, 4))`

---

### 4. Data Type Casting

Form responses and CSV cells are read by the engine as strings. To run numerical logic checks, values must be explicitly cast:
*   **Casting Formula:** `float(variables('VarRevenueString'))`
*   **Logical Gate:** Once cast, the flow evaluates boundary checks: `float(Revenue) >= 1000`.

---

### 5. Loop Concurrency Performance Controls

Processing rows one-by-one is slow. To speed up the pipeline:
*   **Concurrency Control:** By enabling Concurrency Control in the loop settings and sliding the degree to `20`, the engine processes up to `20` records in parallel, reducing execution times by up to 90%.

```
Sequential Loop: Row 1 ---> Row 2 ---> Row 3 (Slow)

Concurrent Loop: Row 1 \
                 Row 2 --- [ Process 20 rows in parallel ] ---> (Fast)
                 Row 3 /
```

---

### 6. References
*   [OneDrive When a file is created Connector Reference](https://learn.microsoft.com/en-us/connectors/onedriveforbus/#when-a-file-is-created)
*   [Data Operations: Select and Filter Array actions](https://learn.microsoft.com/en-us/power-automate/data-operations)
*   [SharePoint Online Insert row (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#insert-row-(v2))
*   [How to manage loop concurrency in Power Automate](https://learn.microsoft.com/en-us/power-automate/apply-to-each#concurrency-control)
