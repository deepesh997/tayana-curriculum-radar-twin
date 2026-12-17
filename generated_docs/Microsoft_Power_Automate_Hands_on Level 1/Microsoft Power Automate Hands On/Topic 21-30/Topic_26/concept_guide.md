# Lesson 26: Trigger Conditions
## Concept Guide • Topic 26: Trigger Conditions

---

### Overview

Automations trigger when events occur (such as a new file arriving in OneDrive or a row modified in a database). Under default settings, the Power Platform initiates a new flow execution for *every single event*. If 90% of files uploaded are irrelevant to your pipeline, the flow still triggers, allocating memory and consuming your tenant's daily run quotas.

To build production-grade workflows, developers use **Trigger Conditions** to pre-filter events at the platform gateway level.

---

### 1. Gateway-Level Event Interception

A **Trigger Condition** is a pre-filtering rule configured directly on the trigger settings.

```mermaid
graph TD
    A[Event: File Created in OneDrive] --> B["Power Automate Gateway (Evaluates Trigger Condition)"]
    B -->|Expression equals False| C[Flow ignores event, 0 runs logged, 0 quota consumed]
    B -->|Expression equals True| D[Engine launches execution, runs flow card logic]
```

* **Standard Flow (No Conditions):** If 1,000 files arrive, 1,000 runs execute, consuming 1,000 runs of execution quota.
* **Flow with Trigger Conditions:** The filter evaluates the payload before triggering a run. Only matching files execute, conserving organizational quotas.

---

### 2. Formulating WDL Expressions for Conditions

Trigger conditions are written in **Workflow Definition Language (WDL)**. Unlike expressions written in the designer canvas, trigger conditions require:
1. **Leading `@` character:** The entire expression must start with a `@`.
2. **Boolean output:** The expression must evaluate to a binary `true` or `false`.

#### Common Filters
* **Check File Extension:**
  `@endsWith(triggerOutputs()?['body/Name'], '.csv')`
* **Check File Prefix:**
  `@startsWith(triggerOutputs()?['body/Name'], 'urgent_')`
* **Check Value Threshold:**
  `@greater(triggerOutputs()?['body/Size'], 1048576)` *(Filters files greater than 1MB)*.

---

### 3. Combining Logic (AND / OR Gates)

You can add multiple conditions to a single trigger settings card:
* **AND Behavior:** Add multiple rows of conditions. Every condition must evaluate to `true` for the flow to run.
* **OR Behavior:** Use the logical `or()` function inside a single condition line.
  * *Example (CSV OR Text files):*
    `@or(endsWith(triggerOutputs()?['body/Name'], '.csv'), endsWith(triggerOutputs()?['body/Name'], '.txt'))`
 Richmond, USA
