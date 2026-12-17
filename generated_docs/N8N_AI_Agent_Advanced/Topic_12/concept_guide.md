# Lesson 12: Production Deployment, Version Control, and System Monitoring
## Concept Guide • Topic 12: Production Deployment, Monitoring, and Version Control

---

### Overview

Creating an AI Agent workflow is only half the battle. In an enterprise environment, your agent must be deployed reliably, updated through version control pipelines without causing service interruptions, secured against credential leaks, and monitored to ensure system stability.

This concept guide examines production operations (GitOps) for n8n AI Agents. You will explore how to sync workflows with GitHub using n8n's native version control integrations, use environment variables to split credentials between development and production stages, configure strict execution log retention parameters to prevent server database crashes, and monitor server CPU, memory, and task queues.

This guide focuses on:
*   Configuring n8n native Git Integration for version control.
*   Decoupling workflow variables from environment keys using `.env` configurations.
*   Enforcing enterprise security policies, credential isolation, and encryption.
*   Setting up SQL database pruning to purge historical execution logs.
*   Retrieving and tracking server resource utilization metrics.

#### Learning Objectives
By the end of this lesson, you should be able to:
*   **Establish** a Git-linked n8n repository using secure SSH key pairs.
*   **Write** expression parameters that pull keys dynamically from environment parameters.
*   **Understand** n8n's internal database architecture and configure log pruning values.
*   **Formulate** security guidelines to protect sensitive CRM and user data.
*   **Monitor** host system health metrics to prevent resource exhaustion crashes.

---

### 1. n8n Git Integration & Version Control

In professional team setups, making live edits directly to production workflows is a major risk. A single misplaced node connection can break active services. Instead, teams use a **GitOps workflow**: building in development, committing to Git, and pulling updates to production.

> **Simple idea**
>
> *n8n Git Integration links your n8n workspace directly to a remote GitHub or GitLab repository, allowing you to commit, push, and pull workflows like code.*

#### Key Git Integration Features in n8n:
*   **Push & Pull Interface:** The n8n UI displays a visual sidebar for version control, where you can stage changes, write commit messages, and push to a remote repository.
*   **SSH Key Authentication:** n8n connects to GitHub using secure SSH keys. You upload the public key to GitHub as a deploy key and save the private key in n8n's server environment.
*   **Decoupled Variables:** When a workflow is pushed to Git, the credentials are automatically stripped out. This ensures that the git repository contains only the clean workflow structure.

---

### 2. Decoupling Configuration: Multi-Stage Environment Variables

A development workflow often queries sandbox endpoints (e.g. `https://dev-crm.company.com/api`), while a production workflow must target live customer data. 

To avoid maintaining two separate, duplicate workflows, developers use **Environment Variables**.

#### Using `.env` Configuration Files:
On the host server, n8n reads key-value pairs stored in a system `.env` file:
```bash
# Example server .env file config
CRM_API_URL=https://api-prod.company.com/v1
SLACK_ALERT_CHANNEL=#prod-alerts
```

#### Mapping Environment Variables inside n8n:
You can reference these system variables directly on the n8n canvas using dynamic expressions:
*   `{{ $env.CRM_API_URL }}`
*   `{{ $env.SLACK_ALERT_CHANNEL }}`

When the workflow executes, n8n dynamically injects the value of the host environment, allowing a single workflow design to run seamlessly across local development, staging, and production servers.

---

### 3. Enterprise Security and Data Privacy Policies

AI agents often process customer queries that contain personally identifiable information (PII) like names, phone numbers, or credit card details.

#### Enterprise Security Best Practices:
1.  **Encryption at Rest:** Ensure the n8n system database (PostgreSQL) is encrypted at rest to protect archived execution data.
2.  **PII Data Masking:** Use a JavaScript code node to strip or mask sensitive strings (e.g. replacing credit card digits with `XXXX-XXXX-XXXX-1234`) before sending payloads to cloud LLMs or logging nodes.
3.  **Role-Based Access Control (RBAC):** Restrict who can edit or view workflows. In n8n Enterprise, administrators can restrict access to credentials and workflow sheets using permissions roles.

---

### 4. Database Pruning and Log Cleanup

By default, n8n saves the execution data (inputs, outputs, and status logs of every single node run) to its SQL database. For high-frequency, production-grade agents (e.g., an email agent running thousands of times an hour), this data will rapidly balloon, filling up the server's hard drive and crashing the instance.

#### Managing Database Bloat:
To prevent server crashes, configure automated log pruning in your server environment settings:

*   `EXECUTIONS_DATA_PRUNE=true`: Enables automated deletion of historical execution logs.
*   `EXECUTIONS_DATA_MAX_AGE_OF_PROCESS_EVERY_X_HOURS=168`: Defines the max retention threshold in hours (e.g., 168 hours = 7 days). Any logs older than 7 days are permanently purged from the database.
*   `EXECUTIONS_DATA_PRUNE_TIMEOUT=3600`: Sets the maximum execution time allowed for the database pruning worker to run before timing out.

---

### 5. Server Resource and Performance Monitoring

To maintain high availability in enterprise environments, system administrators track n8n server resource telemetry metrics using monitoring agents like Prometheus and Grafana.

#### Metrics to Monitor:
1.  **CPU & Memory Utilization:** AI workflows handling large document chunks or image models can spike memory utilization. Alerts should trigger if utilization stays above 85% for more than 5 minutes.
2.  **Concurrency Limits:** Track the number of active execution threads. If threads exceed maximum worker capacity, workflows will be queued, increasing response latency.
3.  **Metrics API Endpoint:** n8n exposes a `/metrics` API endpoint that outputs standard Prometheus format data, allowing external monitoring dashboards to track server performance in real time.

---

### 6. Common Beginner Misunderstandings

#### Misunderstanding 1: "To change the environment variables inside n8n, I just add a Set node to my canvas."
*   **The Reality:** System environment variables (accessed via `{{ $env.VAR_NAME }}`) are read from the host OS environment or docker container configuration at boot time. They cannot be modified dynamically during runtime by canvas nodes. To define dynamic canvas variables, use memory nodes or custom JSON states.

#### Misunderstanding 2: "Enabling log pruning deletes active workflows."
*   **The Reality:** Pruning only deletes *execution history logs* (the run records and past run details). It never deletes your active, saved workflows.

---

### 7. Key Terms Every Developer Should Know

| Term | Definition |
| :--- | :--- |
| **GitOps** | An operational framework that takes DevOps best practices used for application development (such as version control) and applies them to infrastructure and workflow deployments. |
| **Deploy Key** | An SSH key stored in GitHub that grants read-only (or write) access to a single specific repository. |
| **Pruning** | The process of automatically deleting old execution records from the database to prevent storage bloat. |
| **Prometheus** | An open-source system monitoring and alerting toolkit widely used to aggregate telemetry metrics. |
| **Grafana** | A visualization platform used to chart server metrics and design operational dashboards. |
| **PII Masking** | Stripping or redacting sensitive personal information from text prior to external processing. |
