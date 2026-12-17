# Lesson 19: Child Flows
## Concept Guide • Topic 19: Child Flows

---

### Overview

As organizations scale their cloud integrations, duplicating identical tasks across separate workflows becomes a maintenance headache. If 15 separate flows send the exact same email layout, updating that layout requires editing all 15 flows.

To build production-grade workflows, developers use a **Parent-Child architecture**. This guide explains how to package workflows inside solutions, run modular child sub-runs, and configure permissions.

---

### 1. Parent-Child Architecture

A parent-child workflow splits automation into distinct logical components:

```mermaid
sequenceDiagram
    participant Parent as Master Parent Flow
    participant Engine as Workflow Orchestrator
    participant Child as Sub-Utility Logger Flow
    
    Parent->>Engine: Run a Child Flow (passes parameters: Subj, Msg)
    Note over Parent: Parent execution pauses (synchronous wait)
    Engine->>Child: Trigger Sub-Run
    Child->>Child: Writes file/executes logic
    Child->>Engine: Respond to Flow (returns ResultStatus: Success)
    Note over Child: Sub-run terminates
    Engine-->>Parent: Returns Payload
    Note over Parent: Parent resumes execution
```

* **Parent Flow:** Evaluates business rules and triggers helper modules when needed, transferring parameters.
* **Child Flow:** Acts as a reusable utility. It accepts input parameters from the parent, executes actions, and returns results.

---

### 2. Mandatory Solution Context

You cannot create a child flow from the generic "My Flows" portal dashboard. The Power Platform requires both the parent and child workflows to reside inside a **Solution** container.
* Solutions act as application packages. Bundling flows inside a solution enables dependency tracking and allows the deployment of connection references between development and production environments.

---

### 3. Run-Only User Settings (The Security Boundary)

The most common error developers encounter when creating child flows is a runtime crash: `ChildFlowConnectionError`.

#### The Cause
By default, when a flow runs, it runs under the credentials of the user who triggered it. When a parent attempts to trigger a child, the security engine blocks the connection to prevent the parent from executing database actions using the child owner's account permissions.

#### The Fix
You must edit the **Run-only users** permissions panel of the child flow. For each connector connection (e.g. OneDrive, Outlook), change the dropdown from **Provided by run-only user** to **Use this connection (<your credential email>)**. This explicitly delegates authentication, allowing the parent flow to execute the child synchronously.
 Richmond, USA
