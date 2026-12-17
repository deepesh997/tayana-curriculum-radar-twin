# Lesson 18: Timeouts
## Concept Guide • Topic 18: Timeouts

---

### Overview

When integrating business applications, workflows can stall. A database connection might hang due to a table lock, or a legacy ERP system might freeze. Without intervention, standard Power Automate actions wait for up to 120 seconds before failing, and some cards (like Approvals) wait for up to 30 days.

To enforce strict Service Level Agreements (SLAs), developers configure **Timeouts**. This concept guide details timeout configuration, ISO 8601 formatting, and exception routing rules.

---

### 1. The Purpose of Action-Level Timeouts

An **Action-Level Timeout** defines the maximum duration an action card is allowed to run before the workflow engine terminates it.

```mermaid
graph TD
    A[Action Triggered] --> B{Duration <= Limit?}
    B -->|Yes| C[Action Succeeds]
    B -->|No| D[Engine Terminates Action]
    D --> E[Status set to TimedOut]
    E --> F[Execution diverts to has timed out branch]
```

* **Preventing hung runs:** Limits resources held by stuck connections.
* **SLA Compliance:** Ensures a customer-facing portal receives a fallback message in seconds rather than loading indefinitely.
* **Error Containment:** Allows the flow to recover and alert support before a failure compounds.

---

### 2. ISO 8601 Duration Syntax

Power Automate configures timeouts using the standard **ISO 8601 Duration** format. These strings start with the letter `P` (Period), followed by time indicators:

```text
P [Period] T [Time] -> [Quantity] [Unit]
Examples:
- PT30S (Period of Time: 30 Seconds)
- PT5M  (Period of Time: 5 Minutes)
- PT2H  (Period of Time: 2 Hours)
- P1D   (Period of 1 Day - Note: no T is needed for days)
```

#### Common Examples
* `PT10S` = 10 Seconds
* `PT120S` = 120 Seconds
* `PT15M` = 15 Minutes
* `PT1H` = 1 Hour

If a developer enters an invalid syntax (e.g. typing `10s` or `10 seconds`), the designer validation engine blocks saving.

---

### 3. Timeout Exception Routing (Run After)

When an action times out, the engine marks its state as `TimedOut` and stops execution of the main thread. To handle this exception cleanly, you must build a fallback path using **Configure Run After**:

* **Standard Default:** Downstream actions run only if the previous card `is successful`.
* **Timeout Override:** To build a timeout recovery branch, click the downstream card's settings -> **Configure Run After** -> check **has timed out** (and uncheck is successful).
* This ensures that if the primary API call freezes, the flow bypasses standard processing steps and executes the fallback path (e.g., logging an error or alerting operations teams).
 Richmond, USA
