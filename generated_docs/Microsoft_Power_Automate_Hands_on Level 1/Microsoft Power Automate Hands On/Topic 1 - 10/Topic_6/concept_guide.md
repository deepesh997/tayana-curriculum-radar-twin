# Lesson 6: Conditions & Branching
## Concept Guide • Topic 6: Conditions & Branching

---

### Overview

Workflows must react intelligently to dynamic parameters. In Power Automate, logical decisions are made using **Conditions** and **Switch** blocks. Choosing the correct branching control is essential for maintaining clean, readable, and highly performing integrations.

---

### 1. Condition (If/Else) vs. Switch Blocks

Power Automate offers two primary logical control structures:

```mermaid
graph TD
    A[Logical Controls] --> B["Condition (If / Else)"]
    A --> C["Switch"]
    B -->|Binary Decision| D[Evaluates a boolean rule to Yes or No]
    C -->|Multi-Path Decision| E[Compares a key against up to 25 exact cases]
```

#### The Condition Card
* **Mechanic:** Evaluates a logical expression (such as equals, greater than, or contains) and returns a binary `true` or `false`.
* **Execution:** Directs execution down a **Yes** path (true) or a **No** path (false).
* **Use Case:** Best when checking thresholds (e.g. `Amount > 500`) or comparing multiple logical gates (AND/OR groups).

#### The Switch Card
* **Mechanic:** Evaluates a single input value (key) against a list of exact matching cases. You can define up to 25 cases.
* **Execution:** Directs execution to the case container that matches the value exactly. If no match is found, it runs the **Default** case container.
* **Use Case:** Best when routing based on category strings (e.g. `Status` equals `Approved`, `Pending`, `Rejected`, or `OnHold`).
* **Benefit:** Prevents "pyramid nesting" (nesting multiple If/Else cards inside each other), which is hard to read and slows down designer rendering.

---

### 2. Nesting Conditions (Multi-Tier Logic)

When a decision depends on multiple layers of inputs, you can nest cards inside each other.
* For example, first route by department using a **Switch** card. Inside the `Billing` department container, add a secondary **Condition** card to check if the transaction amount exceeds a high-risk limit.
* **Production Rule:** Avoid nesting logic deeper than 2 or 3 levels. If your business rules are extremely complex, consider using a lookup table (e.g. checking values in Excel/database) or split the logic into child flows.

---

### 3. Complex Logical Operators (AND / OR Groups)

The Condition card allows you to group multiple rules:

```text
+---------------------------------------+
|  AND (All rules must match)           |
|  - File Extension equals 'csv'        |
|  + OR (At least one must match)       |
|    - Subject contains 'Urgent'        |
|    - Priority equals 'High'           |
+---------------------------------------+
```

* **AND Groups:** Evaluates to `true` only if **every** row inside the group is true.
* **OR Groups:** Evaluates to `true` if **at least one** row inside the group is true.
* You can nest OR groups inside AND groups (and vice versa) to build complex logical validation gates.

---

### 4. Common Pitfalls in Branching

1. **Case-Sensitivity in Switch Blocks:** Case matching is exact. If you define a case for `Billing`, and the incoming value is `billing` (lowercase b), the switch will bypass it and execute the Default branch. To prevent this, wrap your switch key in a lowercase expression: `toLower(triggerBody()?['Department'])` and define cases in all lowercase.
2. **Empty / Null values:** If a Condition card evaluates a null or missing property using numeric operators (like "is greater than"), the flow will throw a runtime error and crash. Always use `coalesce()` or check `empty()` before running comparison checks.
