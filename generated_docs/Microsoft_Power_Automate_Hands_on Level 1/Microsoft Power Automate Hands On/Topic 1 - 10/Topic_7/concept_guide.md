# Lesson 7: Loops & Iteration
## Concept Guide • Topic 7: Loops & Iteration

---

### Overview

When workflows process multiple records or poll external APIs for status updates, they must repeat actions. In Microsoft Power Automate, this is done using **Loops**. To build production-grade workflows, developers must master two looping structures: `Apply to each` (for arrays) and `Do Until` (for conditional polling).

Additionally, developers must understand how to tune loops using **Concurrency Control** and safety limits.

---

### 1. Loop Structures

Power Automate divides iteration into two primary actions:

```mermaid
graph TD
    A[Loops] --> B["Apply to each"]
    A --> C["Do Until"]
    B -->|Array-Driven| D[Loops through a list of items sequentially or in parallel]
    C -->|Condition-Driven| E[Repeats actions until a boolean rule evaluates to true]
```

* **Apply to each:** Takes an array of items (e.g. files from OneDrive or rows from Excel) and runs a set of actions for each item in the collection.
* **Do Until:** Executes actions repeatedly until a specified condition evaluates to `true`. This is commonly used in production to poll external services, such as checking if an email response has arrived or if an approval task is finished.

---

### 2. Concurrency Control (Parallel Processing)

By default, an `Apply to each` loop executes sequentially: it processes the first item, waits for all actions inside the loop to complete, then processes the second item.

#### The Problem: Latency
If you have 100 files and each file takes 3 seconds to process, a sequential loop will take 300 seconds (5 minutes) to run.

#### The Solution: Concurrency
You can enable **Concurrency Control** inside the settings panel of the `Apply to each` card. This tells Power Automate to run iterations in parallel (simultaneously).
* You can configure a **Degree of Parallelism** up to `50`.
* With concurrency set to 10, the 100 files in the example above are processed in parallel blocks, reducing total execution time from 5 minutes to 30 seconds.
* **Production Warning:** Only enable concurrency if actions inside the loop are independent. If the loop updates the same spreadsheet cell or appends to a shared variable, running in parallel will cause race conditions and data corruption.

---

### 3. Do Until Loop Limits & Safety Boundaries

A common bug in automation is an infinite loop. If a `Do Until` loop is waiting for a status file to change to `Completed`, and that file is never updated, the flow will run indefinitely. This consumes your organization's Power Platform API limits and locks resources.

To prevent this, every `Do Until` card has **Limits** built into its settings. You must configure two boundaries:
1. **Count (Iteration Limit):** The maximum number of times the loop will repeat before stopping, regardless of the exit condition. (Default is 60).
2. **Timeout:** The maximum duration the loop is allowed to run before terminating. Written in ISO 8601 duration format (e.g., `PT1H` for 1 hour, or `PT5M` for 5 minutes). (Default is 1 hour).

At runtime, the loop terminates the instant **either** of these boundaries is reached, ensuring the workflow exits cleanly and reports an error or fallback response.
