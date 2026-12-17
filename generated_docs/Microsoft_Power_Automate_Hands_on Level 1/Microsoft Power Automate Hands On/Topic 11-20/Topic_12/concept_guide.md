# Lesson 12: Debugging & Monitoring
## Concept Guide • Topic 12: Debugging & Monitoring

---

### Overview

When workflows fail in production, developers must diagnose and resolve the issue quickly. In Power Automate, this troubleshooting process is performed via the **Run History** dashboard and the visual execution trace. 

This concept guide details how to inspect raw JSON payloads, identify runtime errors, and resubmit transactions.

---

### 1. The Run History Dashboard

Every time a cloud flow is triggered, the Power Platform engine logs the execution. The **Run History** dashboard stores these logs for **28 days** and displays:
* **Start Time:** The timestamp when the trigger executed.
* **Status:** `Succeeded` (all cards completed successfully or errors were caught), `Failed` (at least one action threw an unhandled exception), or `Running` (flow is in-progress).
* **Duration:** The total execution time of the workflow run.

---

### 2. The Visual Execution Trace

Clicking on any run in the history list opens the **Execution Trace Viewer**. The viewer renders the flow tree, indicating the state of each card:

```mermaid
graph LR
    A[Trigger Card] -->|Green Check| B[Action Card 1]
    B -->|Green Check| C[Action Card 2]
    C -->|Red Cross| D[Failed Action]
    D -.->|Gray Arrow| E[Skipped Actions]
```

* **Green Checkmark (Succeeded):** The action completed successfully (returning HTTP status 2xx).
* **Red Cross (Failed):** The action threw an error (returning HTTP status 4xx/5xx or a runtime exception).
* **Gray Arrow (Skipped):** The action was bypassed (e.g., inside an unexecuted branch of a condition).

---

### 3. Auditing JSON Payloads (Inputs / Outputs)

Every card in the execution trace acts as an API inspector. Click on any card to view:
1. **Inputs:** The data sent to the connector API (e.g., folder paths, emails, filenames). Click **Show raw inputs** to inspect the structured JSON request.
2. **Outputs:** The data returned by the API. Click **Show raw outputs** to inspect response headers, body parameters, and HTTP status codes.
3. **Error Block:** If the card failed, this block displays the API status code (e.g., `404 Not Found`, `400 Bad Request`) and the detailed error message string.

---

### 4. The Resubmit Tool

When a transaction fails due to external issues (such as a database lockout, network drop, or full storage disk), you do not need to request the client to re-enter data or resubmit the original form.

* **What it does:** The **Resubmit** button re-runs the workflow using the **exact same trigger payload** (headers, inputs, attachments) as the original run.
* **Benefit:** Allows you to test fixes instantly and process failed transactions in bulk once target systems are restored.
* **Warning:** Resubmission is a new execution instance, meaning it will create a new entry in the run history dashboard.
