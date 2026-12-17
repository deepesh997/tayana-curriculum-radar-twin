# Lesson 2: Triggers
## Concept Guide • Topic 2: Triggers

---

### Overview

Workflows are execution containers that must be kicked off by an external event. In Microsoft Power Automate, this starting event is called a **Trigger**. Understanding the mechanics of triggers is the first line of defense in building cost-effective, high-performance, and resilient integrations.

This concept guide details trigger architecture, polling vs. webhook push events, dynamic parameter ingestion, trigger conditions for pre-execution filtering, and common failure states.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Differentiate** between Automated, Instant, and Scheduled trigger execution types.
2. **Explain** the difference between a polling trigger and a webhook (push) trigger.
3. **Configure** complex trigger inputs to pass manual parameters.
4. **Implement** expressions as **Trigger Conditions** to filter workflow runs at the platform border.
5. **Diagnose** trigger failure alerts and identify root causes in the run history dashboard.

---

### 1. Trigger Types and Execution Mechanics

Power Automate classifies triggers into three distinct patterns based on how execution is initiated:

```mermaid
graph TD
    A[Trigger Type] --> B[Automated]
    A --> C[Instant / Button]
    A --> D[Scheduled]
    B -->|Event-Driven| E[Incoming file/email, item modified]
    C -->|Human-Driven| F[User clicks run, fills out input form]
    D -->|Time-Driven| G[Hourly, daily, weekly recurrences]
```

* **Automated Triggers:** Fire when a specific event occurs in a cloud service (e.g. `When a new email arrives` or `When a file is created`). These are asynchronous and react to environmental state changes.
* **Instant Triggers:** Execute immediately when a user manually clicks a button in the web portal, mobile app, Power Apps interface, or via a webhook endpoint. These triggers are unique because they support custom input forms.
* **Scheduled Triggers:** Run on a time-based frequency defined by the creator (e.g. every weekday at 8:00 AM). They use standard date/time logic and recurrences.

---

### 2. Polling vs. Webhook (Push) Triggers

A fundamental concept in cloud architecture is how Power Automate discovers that an event has occurred. Connectors use two different mechanisms:

| Feature | Polling Trigger | Webhook (Push) Trigger |
| :--- | :--- | :--- |
| **Mechanic** | Power Automate queries the target API at regular intervals to check for new data. | The target API instantly pushes the event data to Power Automate via a webhook URL. |
| **Timing** | Delayed (Dependent on poll frequency, e.g. every 60 seconds). | Instantaneous (Reacts within milliseconds). |
| **Connector Examples** | OneDrive (File created), SQL Server (Row modified), Outlook. | Microsoft Forms (Response submitted), Dataverse (Row added). |
| **API Load** | Higher (Requires continuous requests even if no changes occur). | Lower (Only triggers traffic when a real event occurs). |

---

### 3. Trigger Conditions (Pre-Execution Filtering)

In production environments, it is critical to prevent flows from triggering on irrelevant events. For example, if a flow is supposed to process invoice files, you do not want it to run when a image file is uploaded.

#### The Problem: Default Trigger Behavior
Normally, the OneDrive trigger fires for **every** file created. If you upload 1,000 images, the flow runs 1,000 times, consuming API execution quotas and inflating licensing costs, even if the flow immediately exits via a conditional statement.

#### The Solution: Trigger Conditions
**Trigger Conditions** are expressions added directly to the trigger's settings panel. The Power Platform evaluates these expressions *before* initiating a flow run. If the expression evaluates to `false`, the flow run is canceled entirely. It does **not** register in the run history and does **not** count against your billing run quotas.

```mermaid
flowchart TD
    A[File Created in OneDrive] --> B{Trigger Conditions Configured?}
    B -- No --> C[Flow Runs immediately]
    B -- Yes --> D{Do file properties match expressions?}
    D -- Yes --> E[Flow Runs]
    D -- No --> F[Flow Skipped: No run recorded, 0 quota consumed]
```

#### Syntax Rules
Trigger conditions must be written using Workflow Definition Language (WDL) syntax:
* Must begin with `@` (unlike designer canvas expressions).
* Use logical expressions like `@startsWith(triggerOutputs()?['body/Name'], 'data_')` to check prefixes.
* Use `@endsWith(triggerOutputs()?['body/Name'], '.csv')` to check suffixes.
* Multiple rows in the trigger conditions panel automatically resolve as a logical **AND**.

---

### 4. Parameterized Trigger Inputs

Manual triggers support user-prompt forms. When configuring the **Manually trigger a flow** card, you can add inputs of types:
* **Text:** Long or short text characters.
* **Yes/No (Boolean):** Toggle switch.
* **File:** Upload an attachment binary.
* **Email, Number, or Date:** Standard pre-validated fields.

These inputs are output from the trigger as a structured JSON object (`triggerBody()?['text']` or `triggerBody()?['email']`) and can be dynamically mapped to any subsequent actions in the flow.

---

### 5. Trigger Failures & Troubleshooting

When a flow fails to run, it is often due to a trigger-level failure. Unlike action failures, trigger failures mean the workflow engine did not even start.

#### Common Root Causes
1. **Connection Revocation (Unauthorized):** The OAuth token used to authenticate with OneDrive or Outlook has expired or the password was changed.
2. **Directory Drift (Path Not Found):** The monitored folder was deleted or renamed in the cloud service.
3. **DLP Policy Violation:** The organization's IT department rolled out a new security policy that blocks the flow's trigger connector.

#### How to Debug
* In the Power Automate portal, open your flow details page.
* In the top-right toolbar, click **Triggers** -> **Trigger History**.
* This displays a dedicated dashboard showing all attempts the trigger made to poll or receive webhooks, categorized by status: `Succeeded`, `Failed`, or `Skipped` (due to trigger conditions).
* Click on a failed entry to inspect the raw JSON status code (e.g. `401 Unauthorized` or `404 Folder Not Found`).
