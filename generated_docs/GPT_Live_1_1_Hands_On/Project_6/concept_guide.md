# 📘 Project 6: Order Status & Refund Support Agent (CarePulse)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build a production-style customer support voice agent combining **Decisions** (deterministic refund eligibility & escalation rules) with **Responses** (dynamic order database lookup and policy QA), ensuring `gpt-live-1.1` never promises unauthorized refunds.

**Estimated Time:** 90 – 120 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 4, 5, 6

---

### 1. Core Concepts Taught
* **Hybrid Delegation Architecture:** Using **Decisions** for strict policy gates and **Responses** for open-ended order/FAQ lookups.
* **Policy Grounding:** Preventing hallucinated discounts, dates, or refund approvals.
* **Mood & Escalation Handling:** Detecting frustrated callers and routing gracefully to a human queue.
* **Sideband Audit Logging:** Recording every decision outcome and tool lookup for compliance.

```mermaid
flowchart LR
    Caller["Customer Voice<br>(WebRTC)"] <--> Live["gpt-live-1.1<br>(Support Persona)"]
    Live --> Dec["Decisions<br>(Refund / Escalation Rules)"]
    Live --> Resp["Responses<br>(Order Lookup Tool)"]
    Dec & Resp --> Policy["orders.json + policy.json"]
    Policy --> Live
```
