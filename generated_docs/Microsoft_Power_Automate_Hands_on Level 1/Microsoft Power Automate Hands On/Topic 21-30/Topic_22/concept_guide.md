# Lesson 22: Environment Variables
## Concept Guide • Topic 22: Environment Variables

---

### Overview

When deploying automated solutions across Development, Testing, and Production environments, configurations must change. For example, a flow in Development should send alerts to a testing inbox and write files to a `/Dev/` directory. The same flow in Production must send alerts to active queues and write files to a `/Prod/` directory.

To prevent developers from manually editing flow cards in each environment (which breaks managed locks and introduces errors), the Power Platform uses **Environment Variables**.

---

### 1. Variables in Solutions

An **Environment Variable** is a key-value store defined at the solution level. It abstracts parameters from the workflow logic:

```mermaid
graph TD
    A["Environment Variable Schema (Key: tr_TargetFolder)"] --> B["Default Value (Fallback)"]
    A --> C["Current Value (Local Environment Override)"]
    D["Cloud Flow Actions"] -->|References Key Token| A
```

By linking flow cards to the environment variable key instead of typing hardcoded text, the flow becomes dynamic. Changing the environment variable updates every card referencing it.

---

### 2. Variable Value Hierarchy (Default vs. Current)

Each environment variable contains two values:
1. **Default Value:** Define this value when creating the variable. It acts as the global fallback path (typically pointing to Development configurations).
2. **Current Value:** Defines the local override. This value is stored separately from the solution database. When present, the runtime engine prioritizes the Current Value over the Default Value.

---

### 3. ALM Import-Time Deployment Routines

During the solution export process, developers can choose to strip the **Current Value** from the zip package while keeping the **Default Value** and the variable schema.

#### Why this is important
When an administrator imports the Solution package zip file into the target Production environment:
1. The platform detects that the solution contains environment variables missing local Current Values.
2. The import wizard halts and prompts the administrator to input the production configurations (e.g. typing `/PowerAutomateWork/EnvSandbox/Prod`).
3. This ensures configurations are mapped correctly before the flows are initialized.
 Richmond, USA
