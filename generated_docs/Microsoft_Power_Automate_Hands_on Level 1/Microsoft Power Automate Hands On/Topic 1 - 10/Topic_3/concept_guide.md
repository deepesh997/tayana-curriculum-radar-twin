# Lesson 3: Actions
## Concept Guide • Topic 3: Actions

---

### Overview

Once a workflow is triggered, it performs work through a sequence of steps. In Microsoft Power Automate, these steps are called **Actions**. To build robust, enterprise-ready flows, developers must understand:
1. The difference between built-in operations and external connectors.
2. How to inspect JSON payloads flowing between inputs and outputs.
3. How to modify default configurations for error-recovery, mocking, and security logging.

---

### 1. Standard Actions vs. Connector Actions

Actions are divided into two main architectures:

```mermaid
graph TD
    A[Actions] --> B[Standard Built-in Actions]
    A --> C[Connector Actions]
    B -->|Local Runtime execution| D[Compose, Parse JSON, Initialize Variable]
    C -->|API calls requiring Connection Reference| E[OneDrive Create File, Outlook Send Email]
```

* **Standard Actions:** These run locally inside the Power Automate engine and require no external connections. They process logic (such as initializing variables or data operations) and execute in milliseconds.
* **Connector Actions:** These communicate with external APIs (like OneDrive, Excel, SharePoint, or SQL Server). They require a Connection Reference to authorize the API transaction via OAuth. They are subject to API throttling, network dropouts, and rate limits.

---

### 2. Action Input/Output Payloads

Every action accepts a JSON input payload and returns a JSON output payload. 

For example, when the OneDrive **Get file content** action executes, it receives:
* **Input JSON:** Contains the folder path or file identifier.
* **Output JSON:** Returns headers (content type, size) and body (content bytes).

When you drag dynamic content from one card to another, the visual designer generates a reference to parse the prior card's output JSON in the background.

---

### 3. Failsafe Error Handling (Configure Run After)

By default, when any action fails, the Power Automate engine immediately stops execution and marks the flow run as failed. In production, this behavior is unacceptable. If an action fails, you must catch the error.

#### Run After Settings
You can customize the execution path by configuring **Run After** rules on any card. Every action can evaluate four states of the immediately preceding card:
* **is successful:** Run if the prior action completed with code 200/success (default).
* **has failed:** Run if the prior action threw an error (e.g. database locked, API 404).
* **is skipped:** Run if the prior action did not execute due to a conditional branch.
* **has timed out:** Run if the prior action timed out (default limit is 120 seconds).

By grouping actions inside a **Scope** container (Try block) and configuring a subsequent Scope (Catch block) to run if the Try block "has failed," you can build a standard Try-Catch error-handling architecture.

---

### 4. Static Results (Mocking Output)

Testing workflows that write data can result in unwanted changes in staging or production. To prevent this, developers use **Static Results**.

* **What it does:** Enabling Static Results forces a card to bypass its connection and return a predefined JSON response instead of calling the live API.
* **Why it's useful:** You can test downstream actions (like data mapping or formatting expressions) even if you don't have access to the target database, or if the target database is offline.

---

### 5. Secure Inputs & Secure Outputs

By default, any administrator or developer with access to the flow's Run History dashboard can view the inputs and outputs of every action card. This is a security risk if the card processes passwords, API tokens, or personal identifiers.

* **Secure Inputs:** Scrambles the incoming parameters so they do not show in history logs.
* **Secure Outputs:** Scrambles the returned parameters.
* **The Result:** The run history displays a lock icon and the values are replaced with a policy message. This ensures security compliance.
