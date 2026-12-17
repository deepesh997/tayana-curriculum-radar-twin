# Lesson 3: AI-Powered Customer Support Agent
## Concept Guide • Topic 3: AI-Powered Customer Support Agent

---

### Architectural Overview
In modern customer service architectures, an AI agent must not only answer questions but also act as an **empathetic gatekeeper**. By integrating **AI Builder Sentiment Analysis** into the conversational loop, the agent monitors customer frustration in real time.

```mermaid
sequenceDiagram
    autonumber
    actor Customer as Inbound Customer
    participant Copilot as Copilot Studio Support Agent
    participant AIModel as AI Builder Sentiment Analysis
    participant Flow as Power Automate (Support Orchestrator)
    participant DV as Dataverse (Support Audit Log)
    participant Teams as Tier-2 Human Team (Teams)

    Customer->>Copilot: "Your software crashed again and deleted my work!"
    Copilot->>Flow: Evaluate Message Sentiment
    Flow->>AIModel: Analyze Text Sentiment
    AIModel-->>Flow: Sentiment: "Negative" (Score: 0.12)
    Flow-->>Copilot: Return { Sentiment: "Negative", Score: 0.12 }
    
    alt Sentiment is Negative
        Note over Copilot: Immediate Empathy & Escalation Trigger
        Copilot->>Customer: "I understand this is frustrating. Let me connect you directly to a specialist."
        Copilot->>Flow: Log Escalation & Dispatch Alert
        Flow->>DV: Insert Conversation Audit Record
        Flow->>Teams: Post High-Priority Escalation Card with Context
        Teams-->>Customer: Human Specialist joins / calls back
    else Sentiment is Neutral / Positive
        Copilot->>Customer: Standard RAG Resolution / Transactional Flow
    end
```

---

### Key Technical Concepts

#### 1. Sentiment Score Thresholding
AI Builder Sentiment Analysis classifies text into `Positive`, `Neutral`, or `Negative`, accompanied by confidence probabilities. Level 2 implementations enforce conditional branch logic:
* If `Sentiment == "Negative"` AND `Confidence >= 0.70` -> Immediate Escalation branch.
* If `Sentiment == "Neutral"` OR `Sentiment == "Positive"` -> Continue standard conversational resolution.

#### 2. Non-Disruptive Audit Logging
To prevent latency, conversational logging to Dataverse should capture essential governance metadata:
* `SessionID`: Unique GUID generated per conversation (`System.Conversation.Id`).
* `CustomerEmail`: Authenticated user email or gathered email address.
* `Sentiment`: Evaluated sentiment tag.
* `ResolvedByAI`: Boolean flag indicating if the session required human takeover.
