# Lesson 7: Multi-Channel Customer Engagement Copilot
## Concept Guide • Topic 7: Multi-Channel Customer Engagement Copilot

---

### Architectural Overview
A truly enterprise-grade copilot must exist wherever users collaborate. While Copilot Studio provides a centralized cognitive brain, channel endpoints (Teams, Web, Mobile) have fundamentally different UI capabilities, authentication models, and screen dimensions.

```mermaid
graph TD
    subgraph Users["Multi-Channel Endpoints"]
        TeamsClient["Microsoft Teams Client (Desktop/Mobile)"]
        WebClient["Corporate Web Portal (HTML5 / Direct Line)"]
        MobileApp["Custom Mobile App (Direct Line API)"]
    end

    subgraph CopilotCore["Copilot Studio Orchestration Core"]
        ChannelRouter{"Evaluate System.User.Channel"}
        TeamsBranch["Teams UI: Full Adaptive Cards v1.5"]
        WebBranch["Web UI: Compact Markdown + Quick Replies"]
    end

    subgraph StateTier["Cross-Channel State & Sync Tier"]
        SyncFlow["Sync_Channel_Session_Flow"]
        DVSession[("Dataverse: User Channel Sessions")]
    end

    TeamsClient --> ChannelRouter
    WebClient --> ChannelRouter
    MobileApp --> ChannelRouter

    ChannelRouter -->|Teams| TeamsBranch
    ChannelRouter -->|Web/Mobile| WebBranch

    TeamsBranch --> SyncFlow
    WebBranch --> SyncFlow
    SyncFlow --> DVSession
```

---

### Key Technical Concepts

#### 1. The Channel Context Variable (`System.User.Channel`)
Copilot Studio automatically populates the system variable `System.User.Channel` with the protocol identifier of the calling host:
* `msteams`: Microsoft Teams client.
* `directline`: Custom web chat or mobile app embedding Direct Line.
* `test`: Copilot Studio internal authoring test canvas.

#### 2. Channel-Aware Adaptive UI Strategy
* **In Microsoft Teams:** Leverage rich card elements—Action.Execute, FactSets, Image containers, and full input validations.
* **In Web Chat:** Streamline responses. Avoid deep nested containers that cause mobile viewport clipping; use bulleted markdown lists and native quick-reply buttons.
