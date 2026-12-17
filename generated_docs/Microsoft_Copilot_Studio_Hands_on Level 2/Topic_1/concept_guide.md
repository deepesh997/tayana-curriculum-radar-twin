# Lesson 1: Enterprise IT Service Management Copilot
## Concept Guide • Topic 1: Enterprise IT Service Management Copilot

---

### Architectural Overview
Building an enterprise-grade ITSM assistant requires moving beyond basic Q&A bots to an **event-driven, transactional AI architecture**. The copilot acts as the intelligent digital front-door, while **Power Automate** serves as the integration middleware connecting to enterprise systems of record (ServiceNow, Microsoft Lists, Dataverse).

```mermaid
sequenceDiagram
    autonumber
    actor Employee as User / Employee
    participant Copilot as Copilot Studio Agent
    participant Flow as Power Automate (ITSM Orchestrator)
    participant ITSM as ServiceNow / Microsoft Lists
    participant Teams as Manager (Microsoft Teams)

    Employee->>Copilot: "I need to request a replacement laptop"
    Copilot->>Employee: Renders it_service_request_card.json (Adaptive Card v1.5)
    Employee->>Copilot: Submits form (Hardware, Tier-2, Reason)
    Copilot->>Flow: POST { Category, Summary, Urgency, Requester }
    rect rgb(240, 248, 255)
        Note over Flow: Scope_Try Block Execution
        Flow->>ITSM: Create Incident / Request Record
        ITSM-->>Flow: Returns TicketID ("INC-2026-9021")
        alt Hardware Request requires Approval
            Flow->>Teams: Post Actionable Adaptive Card Approval
            Teams-->>Flow: Manager Approves / Rejects
        end
    end
    alt Flow Failure Detected
        Note over Flow: Scope_Catch Block
        Flow->>Teams: Alert IT Ops Channel (Error Details)
        Flow-->>Copilot: Return Error Status & Fallback Guidance
    end
    Flow-->>Copilot: Return { TicketID, SLAHours, Status }
    Copilot->>Employee: Displays Confirmation Card with SLA Target
```

---

### Key Technical Concepts

#### 1. Resilient Flow Architecture (Scope Try / Catch / Finally)
In production environments, external APIs can fail due to authentication timeouts, rate limiting, or payload mismatches. Power Automate flows must never terminate unexpectedly. We enforce the **Scope Try/Catch Pattern**:
* **`Scope_Try`**: Houses all external REST calls, database writes, and ticket provisioning logic.
* **`Scope_Catch`**: Configured to run only if `Scope_Try` **has failed, timed out, or been skipped**. It captures error codes (`result('Scope_Try')`) and dispatches a notification to IT Ops.
* **`Scope_Finally`**: Executes regardless of outcome, ensuring diagnostic telemetry is logged to Dataverse.

#### 2. Adaptive Card v1.5 Submission Contract
Unlike standard conversational questions that gather variables across multiple turns, **Adaptive Cards** gather all required business attributes atomically in a single turn. When the user clicks `Action.Submit`, Copilot Studio captures the card outputs as a structured object:

```mermaid
graph LR
    subgraph AdaptiveCard["Adaptive Card Inputs"]
        A1["serviceType : 'Hardware'"]
        A2["summary : 'Laptop broken'"]
        A3["urgencyLevel : 'High'"]
        A4["details : 'Screen cracked'"]
    end
    subgraph CopilotBinding["Copilot Topic Variable"]
        CB["Topic.ITSMSubmission (Record)"]
    end
    subgraph FlowContract["Power Automate Trigger"]
        FC["category : string<br/>summary : string<br/>urgency : string<br/>requester : string"]
    end
    AdaptiveCard --> CB --> FlowContract
```

#### 3. Dynamic SLA Calculation Logic
The SLA target timestamp is calculated inside Power Automate using expressions:
```json
if(equals(triggerBody()['urgency'], 'Critical'), 
   addHours(utcNow(), 1), 
   if(equals(triggerBody()['urgency'], 'High'), 
      addHours(utcNow(), 4), 
      if(equals(triggerBody()['urgency'], 'Medium'), 
         addHours(utcNow(), 24), 
         addHours(utcNow(), 48)
      )
   )
)
```
