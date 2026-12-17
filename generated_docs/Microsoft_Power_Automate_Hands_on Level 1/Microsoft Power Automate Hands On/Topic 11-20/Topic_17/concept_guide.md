# Lesson 17: Retry Policies
## Concept Guide • Topic 17: Retry Policies

---

### Overview

When integrating cloud applications, connections can occasionally drop or experience high latency. These are **transient failures**—temporary issues that resolve themselves in seconds or minutes. 

To build production-grade workflows, developers must configure **Retry Policies** on connector cards to automatically resubmit failed actions in the background before reporting a crash.

---

### 1. Transient vs. Permanent Failures

Integrations distinguish between two classes of errors:

```mermaid
graph TD
    A[API Execution Failures] --> B[Transient Failures]
    A --> C[Permanent Failures]
    B -->|Bypassed by Retries| D["Temporary drops, status code 408 (Timeout), 429 (Rate Limits), 5xx (Server error)"]
    C -->|Fails Immediately| E["Authentication failed, missing endpoint, status code 400 (Syntax error), 401/403 (Invalid Key)"]
```

* **Transient Failures:** Can be resolved by retrying the request after a short delay.
* **Permanent Failures:** Retrying will never succeed because the parameters themselves are invalid. The workflow bypasses retry settings and fails immediately.

---

### 2. Retry Policy Mechanics

Power Automate offers four retry strategies:
1. **None:** Bypasses retry attempts. The action fails immediately on the first error.
2. **Default:** Uses the connector's built-in parameters. Typically, it retries 4 times using exponential backoff, capping wait times at 30 seconds.
3. **Fixed Interval:** Repeats the request a set number of times, waiting for a constant, fixed duration between attempts.
   * *Example:* Retry 4 times, waiting exactly 15 seconds between each try.
4. **Exponential Interval:** Repeats the request, increasing the wait time exponentially between attempts. This gives overloaded target servers time to recover and clear queues.
   * *Example:* Attempt 1 (waits 10s), Attempt 2 (waits 30s), Attempt 3 (waits 90s).

---

### 3. Settings Parameters

When defining custom retry policies, developers configure:
* **Count:** The maximum number of retry attempts allowed (typically between 1 and 9).
* **Minimum Interval:** The starting wait duration for exponential backoffs, written in ISO 8601 duration format (e.g. `PT10S` for 10 seconds).
* **Maximum Interval:** The upper boundary limit for exponential backoffs, preventing wait times from compounding infinitely (e.g. `PT1M` for 1 minute).
 Richmond, USA
