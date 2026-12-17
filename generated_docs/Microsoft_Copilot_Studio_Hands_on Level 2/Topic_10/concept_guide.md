# Lesson 10: Enterprise Agentic AI Capstone Solution
## Concept Guide • Topic 10: Enterprise Agentic AI Capstone Solution

---

### Architectural Overview
The **Enterprise Agentic AI Capstone** embodies a modern **Hub-and-Spoke Multi-Agent Architecture**. Rather than building a monolithic agent with hundreds of unwieldy topics, we decouple business domains into modular child capabilities coordinated by a master orchestrator.

```mermaid
graph TD
    User([Enterprise Employee in Microsoft Teams]) --> MasterAgent["Master Enterprise Concierge (Copilot Studio)"]

    subgraph MasterAgent["Master Agent Cognitive Layer"]
        GenOrch{"Generative Orchestrator (ReAct Planning Loop)"}
        RAGFallback["Generative Answers: Enterprise SharePoint RAG"]
    end

    subgraph DomainMicroAgents["Domain Integration Services"]
        ITSM["ITSM Agent Flow<br/>(ServiceNow, Teams Approvals, SLA Engine)"]
        HR["HR Lifecycle Agent Flow<br/>(Dataverse Employee DB, Outlook Tasks)"]
        Sales["Sales Quoting Agent Flow<br/>(Dynamic Pricing, Calendar Provisioning)"]
        IDP["Invoice IDP Agent Flow<br/>(AI Builder Document Processing)"]
        Procure["Procurement Agent Flow<br/>(Budget Ledger, Vendor Compliance)"]
    end

    subgraph EnterpriseBackbone["Enterprise Data & Security Backbone"]
        DV[("Microsoft Dataverse Relational Database")]
        Entra["Microsoft Entra ID (SSO & Security Trimming)"]
        O365["Microsoft 365 (Teams, Outlook, SharePoint)"]
    end

    User --> GenOrch
    GenOrch -->|IT Requests| ITSM
    GenOrch -->|Personnel & PTO| HR
    GenOrch -->|Pricing & Demos| Sales
    GenOrch -->|Invoices & Bills| IDP
    GenOrch -->|Purchase Orders| Procure
    GenOrch -->|Unmatched Policies| RAGFallback

    ITSM --> DV
    HR --> DV
    Sales --> DV
    IDP --> DV
    Procure --> DV
    RAGFallback --> O365
    GenOrch -.-> Entra
```

---

### Key Technical Concepts

#### 1. Hub-and-Spoke Intent Delegation
Under Generative Orchestration, the master agent does not need hardcoded keyword triggers for every task. By exposing each domain flow as a registered **Tool** with descriptive metadata, the LLM autonomously plans execution paths.

#### 2. Enterprise ALM & Solution Hygiene
All components reside in a single solution (`Copilot_Studio_HandsOn_L2`). Key artifacts include:
* **Connection References:** Decouples user credentials from cloud flows.
* **Environment Variables:** Externalizes SharePoint site URLs, Teams channel IDs, and email recipients.
* **Managed Export:** Prepares the solution for automated CI/CD pipeline promotion into production.
