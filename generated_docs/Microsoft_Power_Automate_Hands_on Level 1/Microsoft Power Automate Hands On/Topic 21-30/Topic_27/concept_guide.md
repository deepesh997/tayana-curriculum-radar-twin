# Lesson 27: Static Results
## Concept Guide • Topic 27: Static Results

---

### Overview

When building complex workflows, testing downstream cards can be difficult if they depend on actions that write data to production systems (like debiting a bank account, deleting database rows, or sending emails to clients). 

To test these workflows safely, developers use **Static Results**. This concept guide details native platform mocking, configuring status schemas, and run trace indicators.

---

### 1. Native Platform Mocking

**Static Results** (also called Mocking) allows developers to bypass an action's real connection code and instead return a pre-defined static JSON payload.

```mermaid
graph TD
    A[Action Executed] --> B{Static Result Active?}
    B -->|No| C[Outbound API Call to OneDrive/Database]
    B -->|Yes| D[Connector immediately returns static mock payload]
    C --> E[Action finishes]
    D --> E
```

When active, the connector card does not send any HTTP requests out to OneDrive, SharePoint, or external API endpoints. It returns the mocked outputs directly from memory, completing execution in milliseconds.

---

### 2. Defining Mock Schemas

Inside the settings panel, developers configure:
* **Status:** Select whether the mock represents a successful run (`Succeeded`) or a failure exception (`Failed`).
* **Error Code / Error Message:** If mocking a failure, specify the HTTP error codes (e.g. `404`, `500`) to test how downstream Try/Catch scope blocks respond.
* **Payload Body:** Specify key-value parameters representing properties (e.g. mock file names, IDs, dates) that downstream dynamic tokens reference.

---

### 3. Visual Mock Indicators in Run History

To ensure support teams do not mistake mock execution runs for real business transactions:
* **The Beaker Icon:** The Power Automate visual designer renders a distinct **beaker icon** (chemistry flask) next to the green checkmark or red cross on mocked action cards inside the run trace.
* **Warning banner:** Expanding a mocked card displays a warning: *"This action returned a static result. Connection calls were bypassed."*
* **Production Warning:** Before deploying a Solution package to production, verify that all static results are toggled **Off**. If left active, the production flow will process mock data indefinitely instead of executing live actions.
 Richmond, USA
