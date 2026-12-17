# Lesson 2: HR Employee Lifecycle Copilot
## Concept Guide • Topic 2: HR Employee Lifecycle Copilot

---

### Architectural Overview
The **HR Employee Lifecycle Copilot** is architected around a centralized **Dataverse Person Record** that acts as the single source of truth for all employment lifecycle milestones.

```mermaid
graph TD
    subgraph CopilotAgent["Copilot Studio HR Concierge"]
        Auth["User Auth (Entra ID / System.User.Email)"]
        Router{"Lifecycle Router"}
        Topic_Onboard["Topic: Onboarding Milestones"]
        Topic_PTO["Topic: PTO Balance & Booking"]
        Topic_RAG["Generative Answers: Benefits RAG"]
        Topic_Exit["Topic: Employee Offboarding"]
    end

    subgraph PowerPlatform["Power Platform Integration Tier"]
        Flow["HR_Lifecycle_Orchestrator_Flow"]
        SP["SharePoint: Benefits Handbooks"]
        DV[("Microsoft Dataverse: Employees Table")]
        O365["Office 365: Outlook Tasks & Email"]
    end

    Auth --> Router
    Router -->|New Hire| Topic_Onboard
    Router -->|Balance / Vacation| Topic_PTO
    Router -->|Policy Questions| Topic_RAG
    Router -->|Resignation / Departure| Topic_Exit

    Topic_Onboard --> Flow
    Topic_PTO --> Flow
    Topic_RAG --> SP
    Topic_Exit --> Flow

    Flow --> DV
    Flow --> O365
```

---

### Key Technical Concepts

#### 1. Relational Dataverse Lookups via OData
In Level 2, we query Dataverse records dynamically using OData system filter queries rather than hardcoded tables:
```text
contoso_workemail eq '@{triggerBody()?['employeeEmail']}'
```
The cloud flow inspects the first matching record and returns strongly typed fields (`FullName`, `JobTitle`, `PTO_Balance_Days`, `ManagerEmail`, `AssignedAssets`).

#### 2. Hybrid Conversational Pattern: Grounded RAG + Transactional Logic
The agent combines:
* **Deterministic Transactional Dialogs:** Structured topics for PTO requests and offboarding submissions that enforce validation (start date < end date, reason code).
* **Generative RAG Answers:** Unstructured policy queries (e.g., *"What is the dental implant coverage limit?"*) are intercepted by the **Generative Answers** node grounded on SharePoint handbooks.

#### 3. Multi-System Offboarding Orchestration
When offboarding is triggered, the flow orchestrates three distinct actions simultaneously:
1. Updates Dataverse `OnboardingStatus` to `'Departure Pending'`.
2. Sends an automated Outlook Task to the direct manager with hardware serial numbers extracted from `AssignedAssets`.
3. Posts a high-priority card to the IT Access Management channel to schedule Entra ID account deactivation on the termination date.
