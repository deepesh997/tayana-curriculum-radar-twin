# Lesson 11: Error Handling
## Concept Guide • Topic 11: Error Handling

---

### Overview

In production-grade systems integrations, errors are inevitable. A database server might temporarily go offline, a file might be locked by another user, or an API request might time out. 

To build resilient workflows, developers must design active **Error Handling** models. This concept guide explains the try-catch-finally pattern using scopes, retry policies, and action timeout boundaries.

---

### 1. The Try/Catch/Finally Scope Architecture

Power Automate allows developers to group multiple related actions together using the **Scope** container. Scopes have no logic of their own; they act as parent folders. By nesting scopes and configuring their execution dependencies, you can build a standard try-catch-finally block structure:

```mermaid
graph TD
    A[Start Flow] --> B["Try Scope (Primary Logic)"]
    B -->|Success| C["Catch Scope (Skipped)"]
    B -->|Failure / Timeout| D["Catch Scope (Runs)"]
    C --> E["Finally Scope (Always Runs)"]
    D --> E
    E --> F[Purge Temp Files / Finish]
```

* **Try Scope (`Try_Scope`):** Contains the main business logic (e.g. reading files, parsing rows, writing to database).
* **Catch Scope (`Catch_Scope`):** Contains error-recovery actions (e.g., writing error files to OneDrive, sending alerts, rolling back database states). You configure this scope to execute ONLY if the preceding `Try_Scope` **has failed** or **has timed out**.
* **Finally Scope (`Finally_Scope`):** Contains cleanup actions (e.g. deleting temp variables, clearing local tables). You configure this scope to execute **regardless of what occurred before** (if `Catch_Scope` was successful OR skipped).

---

### 2. Configure Run After Settings

Every action in Power Automate runs only if the preceding action is successful. You can override this behavior by clicking the card's ellipsis (`...`) -> **Configure Run After**.

You must check the boxes representing the required states:
* **is successful:** Executed under normal circumstances.
* **has failed:** Executed if the prior card throws an error (e.g. HTTP 400/500 codes, resource locked).
* **is skipped:** Executed if the prior card was bypassed (e.g. inside an inactive If/Else branch).
* **has timed out:** Executed if the prior card failed to respond within its defined timeout limit.

---

### 3. Connector Retry Policies

When an action card encounters a transient connection error (such as a temporary network drop or server overload, returning status code 408, 429, or 5xx), the connector engine does not immediately crash. It attempts to repeat the call based on its **Retry Policy**.

Trainees configure three options in action settings:
1. **None:** The action fails immediately on the first error.
2. **Default:** The connector uses its built-in rules (typically retrying 4 times using exponential backoff).
3. **Fixed Interval:** The action repeats the call a set number of times, waiting for a fixed interval between attempts (e.g., retry 4 times, waiting 10 seconds each time).
4. **Exponential Interval:** The action repeats the call, increasing the wait time exponentially between attempts (e.g., retry 3 times: first wait is 10 seconds, second wait is 30 seconds, third wait is 90 seconds). This gives the target server time to clear lockouts.

---

### 4. Action Timeouts

By default, standard actions have a timeout limit of **120 seconds** (2 minutes), while some long-running actions (like HTTP or Approvals) can wait for up to 30 days.

* **Why configure timeouts:** In production, if an API call to a legacy CRM freezes, you do not want the flow to hang for days. You must define a strict **Timeout** limit in settings.
* **Format:** Timeouts are written in ISO 8601 duration format:
  * `PT2M` (Period of Time: 2 Minutes)
  * `PT30S` (Period of Time: 30 Seconds)
  * `PT1H` (Period of Time: 1 Hour)
* If the action does not finish in the allocated duration, it triggers a `Timeout` exception, allowing the Catch scope to execute.
 Richmond, USA
