# Lesson 28: Co-authoring & Sharing
## Concept Guide • Topic 28: Co-authoring & Sharing

---

### Overview

When citizen developers build workflows in their personal account, the automation depends entirely on a single person. If that employee leaves the company or changes passwords, the flow crashes and locks out other users.

To build production-grade workflows, teams use **Co-authoring & Sharing** to delegate ownership, manage co-owners, and control execution credentials.

---

### 1. Personal Flows vs. Team Flows

Power Automate classifies workflows into two types based on ownership:
* **Personal Flows:** Owned by a single developer. Only they can edit, view run histories, or manage configurations.
* **Team Flows:** A personal flow becomes a Team Flow the instant you add a **Co-owner** (another user, an Entra ID security group, or a SharePoint site). Co-owners share full administration privileges: they can edit, delete, inspect runs, and re-authenticate connections.

---

### 2. The Connection Sharing Security Risk

When you add a co-owner to a flow:
* **Connection Access:** Co-owners can edit the flow and add new action cards. These new cards can use the **existing connection profiles** already authenticated by the original owner.
* *Security Warning:* If you share a flow that contains a connection linked to your personal OneDrive, the co-owner can build actions to read or delete your personal files.
* **Production Rule:** Never share flows containing personal, high-privilege connection profiles. Use dedicated **Connection References** linked to shared service accounts when co-authoring.

---

### 3. Run-Only User Credentials (Instant Flows)

When using instant flows (triggered by a button click, PowerApps, or Teams events), you must define who authorizes connection cards during execution:

```mermaid
graph TD
    A[Run-Only User Configuration] --> B["Provided by Run-Only User (Default)"]
    A --> C["Use this Connection (Owner Account)"]
    B -->|User Auth| D[Uses the trigger user's account and folders]
    C -->|System Auth| E[Uses the owner's service account and folders]
```

1. **Provided by Run-Only User:** The flow prompts the user who clicked the button to log in and use their own credentials. This is ideal when writing files to user directories.
2. **Use this Connection:** The flow executes using the owner's authenticated profile. This is ideal when writing to central company folders or sending emails from a central corporate inbox.
 Richmond, USA
