# Lesson 8: Variables & Data Handling
## Concept Guide • Topic 8: Variables & Data Handling

---

### Overview

When executing automated tasks, workflows must maintain states—such as counting records, building text reports, or collecting lists of processed keys. In Microsoft Power Automate, this state management is handled using **Variables**. Understanding the lifecycle of variables and their underlying data types is key to building production-grade workflows.

---

### 1. The Variable Lifecycle

Unlike other actions that can be added anywhere in the workflow tree, variables have a strict lifecycle in Power Automate:

```mermaid
sequenceDiagram
    participant Flow as Flow Root
    participant Loop as Loop Container
    participant Var as Variable Engine
    
    Flow->>Var: Initialize Variable (Declare Type & Initial Value)
    Note over Flow, Var: Must occur at root level (no parent loops/conditions)
    
    Loop->>Var: Set/Increment/Append Variable
    Note over Loop, Var: Modifies the stored state in-memory during run
```

1. **Initialize Variable:** Declares the variable name, allocates memory, defines its data type, and sets its starting value. This **must** occur at the root level of the flow (it cannot reside inside loops, conditions, or scopes).
2. **Modify Variable:** Once initialized, you can alter the variable's value anywhere inside loops or conditions using actions:
   * **Set Variable:** Replaces the current value with a new value.
   * **Increment Variable:** Adds a numeric value to an integer or float.
   * **Decrement Variable:** Subtracts a numeric value from an integer or float.
   * **Append to String Variable:** Concatenates new characters to the end of a string.
   * **Append to Array Variable:** Adds a new item to the end of an array.

---

### 2. Variable Data Types

Power Automate supports six data types for variables:

| Data Type | Description | Example Usage |
| :--- | :--- | :--- |
| **String** | Text characters. | Storing a dynamic file path or compiling log paragraphs. |
| **Integer** | Whole numbers (positive or negative). | Counting loops, items, or rows. |
| **Float** | Fractional numbers/decimals. | Calculating pricing sums or tax rates. |
| **Boolean** | Binary state (`true` or `false`). | Flags to track if a validation step succeeded. |
| **Array** | An ordered list of elements. | Storing a list of email addresses or processed IDs. |
| **Object** | A JSON structured payload. | Storing a complex profile profile containing nested properties. |

---

### 3. Production Rules for Variables

* **Initialize at Root:** Power Automate uses compile-time validation. If you attempt to add an `Initialize variable` action inside an `Apply to each` or `Condition` block, the flow editor will throw an error and prevent saving.
* **Variable Throttling:** Variables are stored in-memory. Modifying variables inside extremely large loops (e.g., thousands of iterations) can slow down flow execution. For massive datasets, consider utilizing **Data Operations** (like Filter Array or Select) which process arrays in-memory without using variables.
* **Concurrency Restrictions:** If you enable **Concurrency Control** (parallel loops) on an `Apply to each` card, you should not modify variables inside that loop. Since multiple threads run simultaneously, they will read and write to the same variable at the same time, leading to race conditions (corrupted numbers and lost records).
