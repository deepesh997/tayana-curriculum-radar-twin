# Lesson 30: Best Practices & Design Patterns
## Concept Guide • Topic 30: Best Practices & Design Patterns

---

### Overview

When building cloud flows, citizen developers often leave actions with default names (e.g. `Compose 1`, `Compose 2`, `Create file 3`) and omit documentation. When these flows fail in production, troubleshooting them becomes difficult because support engineers must expand every card to trace what they do.

To build production-grade, enterprise-scale automations, developers follow standard **Best Practices & Design Patterns**.

---

### 1. Enterprise Card Naming Conventions

Default card labels describe the connector, not the business logic. You must rename every action using a **PascalCase Verb-Noun** structure:

| Default Card Label | Production-Grade Renamed Label | Business Rationale |
| :--- | :--- | :--- |
| **Get file content** | `ReadInvoiceData` | Identifies which file is queried. |
| **Compose** | `CalculateSLAThreshold` | Describes the calculation being made. |
| **Create file** | `SaveAuditReceipt` | Describes what file is written. |
| **Send an email (V2)** | `NotifyOperationsTeam` | Identifies who receives the alert. |

---

### 2. Action Card Annotations (Note Comments)

Even with renamed cards, complex expressions can be hard to interpret. 

* **Add a Note:** Click any card's three dots (`...`) -> **Add a note**.
* **Why it's important:** This allows you to append description notes directly to the card header (visible without expanding the card). Annotations explain:
  * The purpose of custom WDL expressions.
  * The business rule triggering the card.
  * Dependency requirements (e.g. *"Requires folder path mapped in Env Variables"*).

---

### 3. Production Scope Architectures

Group actions into logical zones using **Scope** cards:
* `Scope_Initialize`: Houses variables and config validations.
* `Scope_Try_Business_Logic`: Houses the core processing steps.
* `Scope_Catch_Error_Handler` (Run After = failed/timedout): Houses exception logging and alert dispatches.

This isolates logical boundaries and keeps the flow trace clean.

---

### 4. The Flow Checker Tool

The **Flow Checker** is the platform's diagnostic compiler tool (represented by a stethoscope icon).

* **Errors:** Flags missing parameters, syntax errors in WDL expressions, or disconnected branches. The flow cannot be saved or run until resolved.
* **Warnings:** Flags performance risks (e.g., loops missing concurrency tuning or actions missing timeout bounds) and data security risks (e.g. secure values passing to unsecure loggers).
* **Production Deployment Standard:** Before exporting solutions, resolve all errors and warnings.
 Richmond, USA
