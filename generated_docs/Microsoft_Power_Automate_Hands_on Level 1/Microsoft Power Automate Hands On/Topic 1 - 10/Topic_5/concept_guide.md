# Lesson 5: Expressions & Functions
## Concept Guide • Topic 5: Expressions & Functions

---

### Overview

When building production workflows, you will frequently need to clean strings, evaluate conditional parameters, compute dates, and ensure the flow does not fail when optional values return null. In Microsoft Power Automate, these tasks are performed by the **Expression Engine**. Power Automate expressions are based on Logic Apps Workflow Definition Language (WDL).

This concept guide details the syntax and use cases for the 14 essential functions.

---

### 1. Data Type Validation & Safety Guards

```mermaid
graph TD
    A[Safety Functions] --> B["empty(value)"]
    A --> C["coalesce(val1, val2, ...)"]
    A --> D["length(collection)"]
    B -->|Returns Boolean| E[Checks if string/array is null or blank]
    C -->|Returns First Non-Null| F[Injects fallback default value]
    D -->|Returns Integer| G[Counts characters or array items]
```

* **`empty(value)`:** Evaluates if a string, array, or object is empty or null. In production, this is used before parsing data to prevent index out of bounds failures.
  * Example: `empty('')` returns `true`.
* **`coalesce(value1, value2, ...)`:** Evaluates the parameters in order and returns the first non-null, non-empty value. This is a critical fallback guard for optional form inputs or database fields.
  * Example: `coalesce(triggerOutputs()?['body/Nickname'], triggerOutputs()?['body/Name'], 'Guest')`
* **`length(collection)`:** Returns the number of items in an array or the number of characters in a string.
  * Example: `length('hello')` returns `5`.

---

### 2. String Manipulation Functions

* **`concat(string1, string2, ...)`:** Joins multiple text items together.
  * Example: `concat('File_', '2026', '.txt')` returns `File_2026.txt`.
* **`replace(text, oldText, newText)`:** Scans a text block and replaces all instances of a target word/character with a new value.
  * Example: `replace('sales;data', ';', ',')` returns `sales,data`.
* **`split(text, delimiter)`:** Splits a single string into an array of sub-strings based on a delimiter character.
  * Example: `split('A,B,C', ',')` returns `['A', 'B', 'C']`.
* **`join(array, delimiter)`:** Takes an array of strings and merges them into a single string separated by the delimiter.
  * Example: `join(['A', 'B', 'C'], ' - ')` returns `A - B - C`.

---

### 3. Date & Time Arithmetic

* **`formatDateTime(timestamp, format)`:** Formats a raw ISO 8601 UTC time string into a standard readable date.
  * Example: `formatDateTime(utcNow(), 'yyyy-MM-dd')` returns `2026-08-21`.
* **`addDays(timestamp, days, format)`:** Adds or subtracts days from a starting timestamp. This is used in production to calculate Task Due Dates or SLA warning deadlines.
  * Example: `addDays('2026-08-21T06:00:00Z', 3, 'yyyy-MM-dd')` returns `2026-08-24`.

---

### 4. Logical & Boolean Decision-Making

* **`equals(value1, value2)`:** Compares two parameters and returns `true` if they are identical.
  * Example: `equals(1, 1)` returns `true`.
* **`contains(collection, value)`:** Checks if a string contains a sub-string, or if an array contains a target item.
  * Example: `contains('urgent_report.txt', 'urgent')` returns `true`.
* **`and(cond1, cond2)`:** Evaluates multiple conditions. Returns `true` only if **all** conditions are true.
  * Example: `and(equals(1,1), contains('abc', 'a'))` returns `true`.
* **`or(cond1, cond2)`:** Evaluates multiple conditions. Returns `true` if **at least one** condition is true.
  * Example: `or(equals(1,2), contains('abc', 'a'))` returns `true`.
* **`if(expression, valueIfTrue, valueIfFalse)`:** A inline conditional gate. If the expression evaluates to true, it returns the first parameter; otherwise, it returns the second parameter.
  * Example: `if(equals(2, 2), 'Yes', 'No')` returns `Yes`.
