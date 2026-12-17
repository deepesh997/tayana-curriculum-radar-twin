# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Build a Parent–Child Flow Architecture

---

### 1. Introduction

As enterprise automation grows, individual monolithic flows become difficult to maintain, test, and reuse. If the same email notification logic exists in ten different flows, updating the email template requires editing ten flows — a fragile and error-prone approach.

**Parent–Child Flow Architecture** solves this problem by applying the same modular design principles used in professional software engineering to Power Automate. **Child Flows** act as reusable functions: they encapsulate discrete business logic, accept typed inputs, and return typed outputs. **Parent Flows** act as orchestrators: they compose Child Flows together to implement complete business processes.

This architecture is the foundation of **enterprise-grade automation design** — enabling centralized maintenance, parallel reuse, and consistent behavior across all business processes in an organization.

---

### 2. Core Architecture Concepts

#### 2.1 What is a Child Flow?
A **Child Flow** is a standard cloud flow that:
*   Uses the **Manually trigger a flow** trigger (with typed **User input** parameters).
*   Exposes **input parameters** that callers must supply.
*   Returns **output values** via the **Respond to a Power App or flow** action.
*   Resides in a **Power Platform Solution** (required for discoverability by parent flows).
*   Contains self-contained, reusable business logic (validation, logging, notification, transformation).

Think of a Child Flow as a **subroutine** or **function** in a programming language:
```
function sendNotification(recipientEmail, messageBody) → notificationStatus
```

#### 2.2 What is a Parent Flow?
A **Parent Flow** is an orchestrating cloud flow that:
*   Has its own trigger (scheduled, instant, automated, etc.).
*   Invokes one or more Child Flows using the **Run a Child Flow** action.
*   Passes **input parameters** to Child Flows.
*   Receives and uses **output values** returned by Child Flows.
*   Controls the overall business process sequence and handles conditional branching on Child Flow outputs.

#### 2.3 Why Use Parent–Child Architecture?

| Design Concern | Monolithic Flow | Parent–Child Architecture |
| :--- | :--- | :--- |
| **Reusability** | Logic duplicated in every flow | One child flow, reused by many parents |
| **Maintainability** | Change must be made in N flows | Change once in the child flow |
| **Testability** | Entire flow must be tested end-to-end | Each child flow can be tested independently |
| **Readability** | Long flows with hundreds of actions | Parent flow reads like a high-level process map |
| **Error isolation** | Hard to identify which section failed | Failures surface at the child flow call level |

---

### 3. Key Requirement: Solutions

Child Flows are **only discoverable** by the **Run a Child Flow** action when both the parent and child flows reside in the **same Power Platform Solution**.

| Environment | Discoverability |
| :--- | :--- |
| Default environment (My Flows) | ❌ Child flows NOT discoverable |
| Named Solution (same environment) | ✅ Child flows discoverable |
| Different Solution (same environment) | ✅ May work if shared in same environment |
| Different environment | ❌ Cross-environment invocation not supported |

> **Important**: Always create both parent and child flows inside a **Solution** at the start of the design. Migrating existing flows into a Solution retrospectively can break connections.

---

### 4. Child Flow – Input and Output Parameters

#### 4.1 Defining Input Parameters
Child Flow inputs are defined in the **Manually trigger a flow** trigger using the **Add an input** button. Supported input types are:

| Input Type | Power Automate Label | Use Case |
| :--- | :--- | :--- |
| `string` | Text | Names, emails, messages, IDs |
| `boolean` | Yes/No | Flags, validation results |
| `number` | Number | Quantities, amounts, IDs |
| `date` | Date | Event dates, deadlines |
| `email` | Email | Validated email addresses |
| `file` | File | Binary file content |

When a Parent Flow invokes a Child Flow, the **Run a Child Flow** action displays a field for each defined input parameter — matching exactly what the trigger expects.

#### 4.2 Returning Output Values
Child Flows return values using the **Respond to a Power App or flow** action. This action must be the **final step** in the Child Flow. Output fields are defined by clicking **Add an output** inside the action:

| Output Type | Description |
| :--- | :--- |
| `Text` | String values |
| `Yes/No` | Boolean values |
| `Number` | Integer or decimal values |
| `Date` | Date values |

After the Parent Flow's **Run a Child Flow** action completes, the returned output values are available as **dynamic content tokens** in the Parent Flow — just like outputs from any other action.

---

### 5. The Run a Child Flow Action

The **Run a Child Flow** action is how a Parent Flow invokes a Child Flow. Key behaviors:

*   **Synchronous execution**: The Parent Flow **waits** for the Child Flow to complete before proceeding to the next action.
*   **Input mapping**: Each input parameter defined in the Child Flow trigger appears as a required field in the **Run a Child Flow** action.
*   **Output consumption**: After the child flow completes, its return values are accessible via dynamic content in the parent flow.
*   **Premium requirement**: The **Run a Child Flow** action requires a **Premium Power Automate license** for both the creator and any users running the parent flow.

```
Parent Flow:
  → [Run a Child Flow: CF_ValidateEmployeeData]
      Input: EmployeeName = "John Smith"
      Input: EmployeeEmail = "john@company.com"
      ↓ (waits for child flow to complete)
  → [Output available: IsValid = true, ValidationMessage = "Valid"]
  → [Condition: if IsValid is true]
      → [Run a Child Flow: CF_LogToSharePoint]
      → [Run a Child Flow: CF_SendNotification]
```

---

### 6. Error Propagation

A key architectural principle: **Child Flow failures bubble up to the Parent Flow**.

*   If a Child Flow action fails (e.g., SharePoint is unavailable during `CF_LogToSharePoint`), the **Run a Child Flow** action in the Parent Flow also fails.
*   The Parent Flow run history marks the failed child call clearly, showing exactly which reusable component failed.
*   Parent Flows can use **Configure run-after** on the **Run a Child Flow** action to handle child failures gracefully — sending alerts or logging errors without terminating the entire process.

This makes debugging significantly easier compared to monolithic flows where a failure in step 47 of 60 requires reading through the entire run trace.

---

### 7. Modular Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                   SOLUTION CONTAINER                        │
│                                                             │
│  ┌──────────────────────┐  ┌──────────────────────────┐    │
│  │ PF_NewEmployeeOnboard│  │ PF_EmployeeExitProcess    │    │
│  │ (Parent Flow 1)      │  │ (Parent Flow 2)           │    │
│  │                      │  │                           │    │
│  │ 1. Validate Data ────┼──┼──────────────┐            │    │
│  │ 2. Log Event ────────┼──┼──────────┐   │            │    │
│  │ 3. Send Notification─┼──┼──────┐   │   │            │    │
│  └──────────────────────┘  └──────┼───┼───┼────────────┘   │
│                                   │   │   │                 │
│         ┌─────────────────────────┘   │   │                 │
│         │        ┌────────────────────┘   │                 │
│         │        │        ┌───────────────┘                 │
│         ▼        ▼        ▼                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────────┐        │
│  │CF_Send   │ │CF_LogTo  │ │CF_Validate           │        │
│  │Notific.. │ │SharePoint│ │EmployeeData          │        │
│  │(Child 1) │ │(Child 2) │ │(Child 3)             │        │
│  └──────────┘ └──────────┘ └──────────────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

---

### 8. Child Flow Design Patterns

#### 8.1 Notification Pattern
*   **Input**: Recipient, Subject, Body.
*   **Logic**: Send email.
*   **Output**: Status string (`Sent` / `Failed`).
*   **Reuse**: Any flow that needs to send notifications calls this child.

#### 8.2 Logging Pattern
*   **Input**: Event title, details, type, triggered-by.
*   **Logic**: Create SharePoint list item.
*   **Output**: Created item ID (useful for linking related log entries).
*   **Reuse**: Any flow that needs audit logging calls this child.

#### 8.3 Validation Pattern
*   **Input**: Data fields to validate (name, email, ID, etc.).
*   **Logic**: Expression-based checks; sets boolean result and message.
*   **Output**: `IsValid` (boolean) + `ValidationMessage` (string).
*   **Reuse**: Any flow that needs to validate the same data type calls this child.

---

### 9. Version Management Considerations

When child flows evolve (e.g., a new email template is added to `CF_SendNotification`):

*   All parent flows that call the child **automatically benefit** from the update — no parent flow edits required.
*   **Breaking changes** to input/output parameter names or types require updating all parent flows that depend on those parameters.
*   Best practice: treat Child Flow input/output contracts as an **API interface** — add new optional parameters rather than renaming existing ones.

> **Tip**: Use **Solution versioning** and **managed solutions** when deploying child flows to production environments. This allows controlled rollouts of child flow updates across environments.

---

### 10. Key Concepts Summary

| Concept | Tool / Feature | Purpose |
| :--- | :--- | :--- |
| Child Flow | Instant flow with Manual trigger + User inputs | Reusable, parameterized business logic unit |
| Input Parameters | Manual trigger → Add an input | Define typed inputs the parent must supply |
| Output Values | Respond to a Power App or flow | Return typed results to the parent flow |
| Parent Flow Invocation | Run a Child Flow action (Premium) | Invoke and pass parameters to a child flow |
| Solution Container | Power Platform Solutions | Required for child flow discoverability |
| Error Propagation | Run-after configuration | Child failures surface in parent run history |
| Modular Design | Multiple parents, one child | Centralize logic; eliminate duplication |

---

### 11. References
*   [Run a Child Flow – Power Automate Documentation](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [Respond to a Power App or flow action](https://learn.microsoft.com/en-us/power-automate/flow-run-actions#respond-to-a-power-app-or-flow)
*   [Power Platform Solutions Overview](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Managed Solutions in Power Platform ALM](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm#managed-and-unmanaged-solutions)
