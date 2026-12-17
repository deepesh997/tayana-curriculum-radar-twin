# 📘 Project 4: Deterministic IT Helpdesk Router (DeskRoute)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build an IT Helpdesk voice agent using `gpt-live-1.1` and **Built-In Delegation with Decisions**. Instead of letting an LLM guess which tools to call, deterministic **Decisions** triggers inspect the conversation and route callers into strict workflows (Password Reset, VPN Outage Check, or Tier-2 Escalation).

**Estimated Time:** 75 – 105 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 3, 6

---

### 1. Core Concepts Taught
* **Built-In Delegation with Decisions:** Using structured Decisions triggers when business rules live in your backend, not in a prompt.
* **Decisions Question Types & Triggers:** Extracting classification fields (`issue_type`, `urgency`, `employee_id`) deterministically.
* **Transcript Triggers:** Firing backend workflows automatically as soon as key facts appear in the live transcript.
* **Responses vs. Decisions Selection:** Knowing when deterministic rule routing (Decisions) beats open-ended tool choice (Responses).

```mermaid
flowchart LR
    Caller["Employee Voice<br>(WebRTC)"] <--> Live["gpt-live-1.1<br>(Voice Interface)"]
    Live -- "Transcript Trigger" --> Dec["Decisions Engine<br>(Classify & Route)"]
    Dec -- "Password Reset" --> R1["Reset Link Workflow"]
    Dec -- "Outage" --> R2["Status Page Check"]
    Dec -- "Critical / Hardware" --> R3["Tier-2 Ticket Escalation"]
    R1 & R2 & R3 --> Live
```
