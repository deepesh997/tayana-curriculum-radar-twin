# Lesson 7: Enterprise SharePoint Document Search Assistant
## Concept Guide • Topic 7: Enterprise SharePoint Document Search Assistant

---

### Overview

Enterprises store their most critical intellectual property and internal operational procedures inside **Microsoft SharePoint Online** libraries. Unlike public websites, internal SharePoint repositories are governed by strict identity boundaries and role-based access control (RBAC). 

In this module, learners will build an **Enterprise SharePoint Document Search Assistant** in Microsoft Copilot Studio. This copilot leverages Generative Answers (RAG) directly grounded on internal SharePoint sites, enforces **Microsoft Entra ID Single Sign-On (SSO)**, respects **Document Security Trimming**, and provides deep contextual citations linking directly to exact sections in enterprise files.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Explain** the architecture of SharePoint grounding within the Microsoft Graph and Copilot Studio.
2. **Connect** enterprise SharePoint document libraries to an agent's knowledge base.
3. **Configure** User Authentication (Entra ID SSO) to enable **Security Trimming**.
4. **Understand** how security trimming prevents unauthorized data exfiltration.
5. **Verify** deep document citations that open authenticated SharePoint files.

---

### 1. SharePoint RAG & Security Trimming Architecture

When grounding on SharePoint, Copilot Studio acts on behalf of the signed-in user, querying through the Microsoft Graph API with the user's Entra ID claims token:

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Authenticated Employee
    participant Copilot as Copilot Studio
    participant Entra as Microsoft Entra ID (SSO)
    participant Graph as Microsoft Graph / SharePoint Index
    participant Docs as SharePoint Document Library

    Employee->>Copilot: "What are the travel reimbursement limits for directors?"
    Note over Copilot: Identifies user Entra ID token
    Copilot->>Graph: Semantic search query + User Security Principal Token
    Note over Graph: Applies Security Trimming: Filters out docs the user cannot access
    Graph->>Docs: Retrieves passages ONLY from authorized libraries
    Docs-->>Copilot: Returns authorized document snippets
    Copilot-->>Employee: Synthesizes grounded answer + direct SharePoint link citation
```

#### What is Security Trimming?
Security trimming ensures that if an employee does not have read access to a confidential SharePoint folder (e.g. `Executive Compensation` or `Mergers & Acquisitions`), the copilot will **never** retrieve snippets or generate answers from those documents for that employee. The copilot responds as if the document does not exist, preserving enterprise security boundaries.

---

### 2. Difference Between Uploaded Files (Topic 2) vs. SharePoint Grounding (Topic 7)

| Dimension | Topic 2: Uploaded Files (Dataverse) | Topic 7: Enterprise SharePoint Grounding |
| :--- | :--- | :--- |
| **Storage Location** | Uploaded into Dataverse bot database. | Resides natively in enterprise SharePoint Online site. |
| **Synchronization** | Static snapshot; must re-upload file when updated. | Dynamic; updates automatically as SharePoint files change. |
| **File Capacity** | Max 3 MB per file; limited total bot quota. | Scales to enterprise SharePoint document library volumes. |
| **Security Trimming** | All users of the bot see answers from uploaded files. | Strict RBAC; users only see answers from files they have permissions to view. |
| **Authentication** | Works without user login. | Requires Entra ID (Azure AD) Single Sign-On. |

---

### 3. Deep Citations in Enterprise Documents

In SharePoint grounding, citations do not merely show document names; they generate authenticated **Sharing Links**:
* Users can click directly on the citation badge to open Microsoft Word Online, Excel Online, or PowerPoint Online.
* The document opens directly at the relevant page or bookmark.

---

### 4. Setting Up User Authentication (Entra ID)

To enable security trimming in Copilot Studio:
1. Navigate to **Settings** -> **Security** -> **Authentication**.
2. Select **Authenticate with Microsoft** (for Teams & Power Apps) or **Manual (for any channel with Entra ID)**.
3. This passes the user's `User.AccessToken` into knowledge queries.

---

### 5. Portfolio Showcase Value

Adding this project to your professional portfolio demonstrates:
* Enterprise knowledge architecture integrating Microsoft 365, SharePoint Online, and Graph search.
* Expertise in AI governance, identity-based security trimming, and compliance with data access policies.
* Practical ability to replace legacy intranet search bars with intelligent conversational assistants.
