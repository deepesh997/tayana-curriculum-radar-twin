# Lesson 16: Concurrency Control
## Concept Guide • Topic 16: Concurrency Control

---

### Overview

By default, loops (`Apply to each`) in Power Automate execute sequentially: the engine processes the first item in the array, waits for all nested actions to finish, and then processes the next. While simple, this serial execution can become a major performance bottleneck for large datasets.

To improve execution speeds, developers configure **Concurrency Control**. This concept guide details parallel processing, tuning parameters, and thread-safety rules to prevent race conditions.

---

### 1. Sequential vs. Parallel Loop Execution

```text
Sequential Execution (Concurrency Off):
Iteration 1 |---> Iteration 2 |---> Iteration 3 |---> Iteration 4 (Total: 8s)

Parallel Execution (Concurrency On):
Iteration 1 |
Iteration 2 |===> (Executed simultaneously, Total: 2s)
Iteration 3 |
Iteration 4 |
```

* **Sequential Execution:** Minimizes resource utilization and API consumption on target servers. However, it is slow under large array processing conditions.
* **Parallel Execution:** Executes multiple array iterations simultaneously on different threads. This significantly reduces total flow duration but increases peak load on target API connections.

---

### 2. Tuning Concurrency Parameters

Developers customize two settings inside the settings panel of the `Apply to each` card:
1. **Concurrency Control Toggle:** Toggles parallel processing. If turned off, the loop runs sequentially.
2. **Degree of Parallelism:** Defines the maximum number of concurrent threads.
   * Standard accounts support a maximum degree of **50** concurrent iterations.
   * *Tuning rule:* If the actions inside the loop call external servers that throttle requests (e.g. database servers or SharePoint sites), set the degree of parallelism to a conservative value (e.g. 5 or 10) to avoid receiving `HTTP 429 Too Many Requests` limit blocks.

---

### 3. Understanding and Preventing Race Conditions

A **Race Condition** is a runtime bug that occurs when two or more concurrent threads attempt to read and write to the same shared memory resource at the exact same time.

#### The Variable Race Condition
In Power Automate, **global variables are not thread-safe**. 
* If you initialize a variable at the root level and increment or append to it inside a concurrent loop, multiple threads will override each other's updates.
* *Example:* If Thread A reads `Counter = 5`, and Thread B reads `Counter = 5` simultaneously, both add `1` and save `Counter = 6`. Instead of incrementing twice to `7`, the counter registers `6` because B overwrote A.

#### Thread-Safety Rules
1. **Never write to variables inside concurrent loops.** If you must collect outputs, run the loop sequentially, or use data operations (like `Select` or `Filter Array`) which process collections in-memory without using variables.
2. **Ensure unique file generation paths.** If multiple parallel threads write files to the same directory, append unique ID tokens (e.g., `item()?['ID']`) and random `guid()` keys to prevent naming collisions.
 Richmond, USA
