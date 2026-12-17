# Lesson 4: Intelligent Sales Assistant Copilot
## Concept Guide • Topic 4: Intelligent Sales Assistant Copilot

---

### Architectural Overview
The **Intelligent Sales Assistant** operates as an autonomous sales development representative (SDR). It qualifies prospects, references real-time enterprise product catalogs in Dataverse, and coordinates meetings and quotation collateral.

```mermaid
sequenceDiagram
    autonumber
    actor Prospect as Buyer / Client
    participant Copilot as Copilot Sales Agent
    participant Flow as Power Automate Sales Flow
    participant DV as Dataverse (Products & Leads)
    participant Graph as Office 365 (Outlook / Teams)

    Prospect->>Copilot: "I want pricing for Contoso AI Assistant for 150 users"
    Copilot->>Copilot: Evaluates BANT Parameters
    Copilot->>Flow: Request Quote (SKU: PRD-COP-01, Qty: 150, Email)
    rect rgb(240, 248, 255)
        Flow->>DV: Query Product Record (PRD-COP-01)
        DV-->>Flow: BasePrice: $30, Tier1: 50 (10%), Tier2: 200 (20%)
        Note over Flow: Calculates: Qty 150 qualifies for Tier 1 (10% off)<br/>Net Price = $27/user, Total = $4,050/mo
        Flow->>DV: Create Lead Record (Score: 85 - HOT)
        Flow->>Graph: Provision Demo Invite in Outlook
        Flow->>Prospect: Email PDF Quote & Calendar Invite
    end
    Flow-->>Copilot: Return { TotalUSD: 4050, DiscountPct: 10, MeetingDate: "Tomorrow 2PM" }
    Copilot->>Prospect: Renders Quote Card & Confirms Calendar Invite
```

---

### Key Technical Concepts

#### 1. Algorithmic Lead Scoring
Instead of qualitative guesses, the agent computes an objective lead score using Power Fx or Power Automate:
```text
Score = (If(BudgetOK, 30, 0) + If(IsAuthority, 30, 0) + If(UrgentTimeline, 25, 0) + If(ClearNeed, 15, 0))
```
Leads with `Score >= 75` are assigned priority routing and prompt immediate calendar booking.

#### 2. Graph API Online Meeting Generation
Using the Outlook 365 connector `Create event (V4)`, the agent provisions an online Teams meeting dynamically:
* `Start Time`: Calculated based on business hours.
* `End Time`: Start Time + 30 minutes.
* `Online Meeting Provider`: `teamsForBusiness`.
* `Subject`: `Contoso Enterprise Architecture Demo - [CompanyName]`.
