# 📘 Project 9: Voice Wrapper for Legacy CRM Text Agent (VoiceBridge)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Take an existing multi-tool text agent (CRM lookup, note logger, follow-up task creator) and put a `gpt-live-1.1` full-duplex voice front-end in front of it via **Client Delegation**—without rewriting the underlying text agent.

**Estimated Time:** 75 – 105 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lesson 7

---

### 1. Core Concepts Taught
* **Decoupled Voice vs. Reasoning:** Keeping your existing text agent, tools, and business logic intact while upgrading the interface to live voice.
* **Model Upgrade Independence:** Upgrading backend reasoning models independently of the `gpt-live-1.1` voice layer.
* **Sideband Event Bridge:** Translating voice delegation requests into text-agent API calls and streaming spoken summaries back.
* **Latency & Filler Management:** Keeping the caller informed when multi-step CRM tools take 1–2 seconds.

```mermaid
flowchart LR
    Rep["Sales Rep Voice<br>(WebRTC)"] <--> Live["gpt-live-1.1<br>(Voice Front-End)"]
    Live -- "Sideband WS<br>Client Delegation" --> Bridge["VoiceBridge Server"]
    Bridge --> TextAgent["Existing Text CRM Agent<br>(get_account / log_note / add_task)"]
    TextAgent --> CRM["crm_db.json"]
    Bridge --> Live
```
