# Lesson 9: Data Operations
## Concept Guide • Topic 9: Data Operations

---

### Overview

Processing data arrays is a common requirement in business automation. In Power Automate, developers often use loops (`Apply to each`) to modify and filter lists. However, running actions inside loops requires API connection calls, which are slow and subject to throttling.

To build production-grade workflows, developers use **Data Operations**. These built-in actions manipulate, filter, and format data arrays **entirely in-memory**, executing in milliseconds.

---

### 1. In-Memory Data Pipeline

Data Operations are built-in actions that perform operations on JSON arrays. They run locally inside the Power Platform server environment without making external API calls.

```mermaid
graph LR
    A["Raw JSON Array"] -->|Parse JSON| B[Valid Object Array]
    B -->|Filter Array| C[Filtered Array]
    C -->|Select| D[Mapped Array]
    D -->|Create HTML/CSV| E[Formatted Table/Text]
```

1. **Parse JSON:** Analyzes a raw JSON string, checks it against a schema, and converts it into a structured object array. This exposes individual keys (e.g. `Price`, `ItemName`) in the dynamic content window for later actions.
2. **Filter Array:** Scans an array of items and returns a new array containing only the elements that satisfy a logical rule (e.g. price > 100).
3. **Select:** Iterates over an array to reshape the elements. It allows you to rename keys, extract specific columns, and discard unnecessary fields.
4. **Create HTML Table / Create CSV Table:** Automatically serializes a JSON array of objects into structured tables suitable for emails or flat-file exports.

---

### 2. Parse JSON & Schema Validation

The `Parse JSON` action requires a **JSON Schema**. The schema is a contract written in JSON that defines what data types are required for each key.
* **Why it's important:** If the incoming payload does not match the schema (e.g., a field marked as `integer` receives a text `string`), the action fails immediately. This provides compile-time validation for incoming webhook streams.
* **Generating schemas:** Rather than writing schemas by hand, developers click **Use sample payload to generate schema** and paste a sample JSON object. The engine automatically outputs the validation schema.

---

### 3. Loop Avoidance (The Power of Data Operations)

Trainees must understand the performance impact of loops vs. data operations:

| Metric | Processing via Loops | Processing via Data Operations |
| :--- | :--- | :--- |
| **Mechanic** | Iterates over rows, running actions sequentially. | Processes the entire array at once in server RAM. |
| **Speed (1,000 items)**| Slow (Several minutes due to loop overhead). | Fast (Under 1 second). |
| **API Cost** | High (Counts as 1,000 action executions). | Low (Counts as 1 action execution). |
| **Variables Needed** | Yes (Requires array variables and appends). | No (Creates outputs directly). |

By replacing loops with `Filter Array` and `Select` actions, you can drastically reduce flow execution times and stay within Power Platform API limits.
 Richmond, USA
