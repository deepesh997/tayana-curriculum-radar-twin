# 📘 Project 2: Restaurant Delivery Order Voice Agent (BiteLine)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build a restaurant delivery voice agent using `gpt-live-1.1` with Client Delegation (`delegation.type: "client"`). The voice layer takes the caller's order naturally while your backend delegates menu lookups, cart updates, and order placement to your existing text/SOP agent over a sideband WebSocket.

**Estimated Time:** 75 – 105 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 3, 4, 7

---

### 1. Core Concepts Taught
* **Client Delegation (`delegation.type = "client"`):** Routing complex SOP/order tasks from `gpt-live-1.1` to an existing backend text agent.
* **Sideband WebSocket Orchestration:** Server receives delegation events, runs your order agent/tools, and sends the result back to `gpt-live-1.1`.
* **Conversational Continuity:** Voice model keeps the caller engaged while backend menu/price checks run.
* **SOP & Order Confirmation:** Confirming items, customizations, address, and total before submitting.

```mermaid
flowchart LR
    Caller["Caller Voice<br>(WebRTC)"] <--> Live["gpt-live-1.1<br>(delegation.type = client)"]
    Live -- "Sideband WS<br>Delegation Event" --> Server["Backend Orchestrator"]
    Server --> OrderAgent["Existing Restaurant<br>Order & Menu Agent"]
    OrderAgent -- "Cart / Total / ETA" --> Server
    Server -- "Result Payload" --> Live
```
