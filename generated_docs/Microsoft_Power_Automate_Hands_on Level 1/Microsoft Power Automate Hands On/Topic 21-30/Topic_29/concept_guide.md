# Lesson 29: Admin Governance & DLP
## Concept Guide • Topic 29: Admin Governance & DLP

---

### Overview

When citizen developers build cloud flows, they can connect to over 1,000 services. Without administrative oversight, a developer could easily create a flow that reads confidential database records from a company server (Business connector) and posts them to a personal Twitter feed or Gmail account (Non-Business connector).

To prevent this exfiltration, IT administrators configure **Data Loss Prevention (DLP) Policies**.

---

### 1. Data Loss Prevention (DLP) Policies

A **DLP Policy** is a set of security rules defined at the tenant or environment level. It restricts which connectors can share data with each other.

IT administrators classify connectors into three groups:

```mermaid
graph TD
    A[DLP Connector Groups] --> B["Business (Data sharing allowed within this group)"]
    A --> C["Non-Business (Data sharing allowed within this group)"]
    A --> D["Blocked (Cannot be used in any flow)"]
    
    B -->|Connectors| B1[SharePoint, OneDrive, Office 365, SQL]
    C -->|Connectors| C1[Slack, Twitter, personal Gmail, RSS]
    D -->|Connectors| D1[HTTP, custom APIs, third-party databases]
```

---

### 2. The Data Sharing Boundary Rule

The fundamental security rule of DLP is: **Connectors in the Business group cannot share data with connectors in the Non-Business group.**

* **Valid Flow:** A flow reads a file from OneDrive (Business) and sends it via Office 365 Outlook (Business). Since both are in the Business group, the flow compiles and runs.
* **Blocked Flow:** A flow reads a file from OneDrive (Business) and posts it to Slack (Non-Business). Since they cross the group boundary, the compiler intercepts the save call, blocks the save, and deactivates the flow.

---

### 3. Solution Checker Compliance Auditing

Before exporting solutions to test or production environments, release engineers run the **Solution Checker**.
* The Solution Checker scans the customizations database, checking flows against current DLP policies.
* If a flow violates a policy, the checker flags the violation, preventing the solution from being imported into target production environments.
 Richmond, USA
