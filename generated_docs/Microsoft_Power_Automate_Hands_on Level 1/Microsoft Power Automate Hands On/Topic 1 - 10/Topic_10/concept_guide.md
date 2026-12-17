# Lesson 10: Connectors
## Concept Guide • Topic 10: Connectors

---

### Overview

Microsoft Power Automate does not execute actions directly on databases or mail servers. Instead, it interacts with their APIs. To make this low-code, the platform wraps these APIs in blocks called **Connectors**. Understanding connector types, security tokens, connection references, and administrative policies is essential for deploying flows into production.

---

### 1. Connector Categories

Power Automate divides its library of over 1,000 connectors into three primary tiers:

```mermaid
graph TD
    A[Connector Tiers] --> B[Standard]
    A --> C[Premium]
    A --> D[Custom]
    B -->|Included with M365| E[OneDrive, Outlook, Forms, Teams, SharePoint]
    C -->|Requires Paid License| F[SQL Server, Dataverse, HTTP, Salesforce]
    D -->|Developer-Built| G[Custom REST API wrappers using OpenAPI Swagger]
```

* **Standard Connectors:** Available with any standard Microsoft 365 license (no additional cost). These cover productivity tools like Outlook, OneDrive, SharePoint, Teams, and Excel.
* **Premium Connectors:** Require a paid Power Automate per-user or per-flow license. These cover relational databases (SQL, Dataverse), advanced cloud features (HTTP connector), and third-party enterprise apps (Salesforce, SAP).
* **Custom Connectors:** Built by developers when no pre-made connector exists. They wrap a custom REST API using OpenAPI (Swagger) schemas. (Custom connectors behave as premium connectors).

---

### 2. Connection References vs. Direct Connections

By default, when you add a OneDrive trigger to a flow from the portal, Power Automate links that card directly to your user account connection.

#### The Problem: Deployment Failures
If you export the flow as a package and send it to another developer or environment, the flow will fail because it contains hardcoded references to your user credentials.

#### The Solution: Connection References
When you build workflows inside a **Solution** container, Power Automate abstracts the connection credentials into a component called a **Connection Reference**.
* The flow card points to the Connection Reference (e.g. `shared_onedriveforbusiness`).
* The Connection Reference points to the actual credential token (e.g., `user@domain.com`).
* When you import the Solution sandbox into UAT or Production, the importer prompts you to link the Connection Reference to the target environment's connection account once. You do **not** need to open the flows or edit individual cards.

---

### 3. Data Loss Prevention (DLP) Policies

Administrative teams configure Data Loss Prevention (DLP) security rules at the tenant level to prevent data leaks.

* **DLP Groups:** Admins classify connectors into three groups:
  1. **Business:** Contains connectors that handle company data (e.g., SharePoint, Dataverse, Office 365 Outlook).
  2. **Non-Business:** Contains connectors that process personal data (e.g. Google Drive, personal Gmail, Twitter).
  3. **Blocked:** Connectors that are blocked from execution entirely.
* **The Security Boundary Rule:** Connectors in the Business group **cannot share data** with connectors in the Non-Business group.
* *Example:* If a DLP policy is active, a flow that triggers on Office 365 Outlook (Business) and attempts to write a file to Google Drive (Non-Business) will be blocked and will not run.
