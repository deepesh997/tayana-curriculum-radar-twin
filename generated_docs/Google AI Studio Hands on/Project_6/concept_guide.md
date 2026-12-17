# 📘 Project 6: Customer Support Reply Drafter (Tone Control) (ReplyRight)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A web app where a support agent pastes a customer message, picks a tone (Friendly, Formal, Apologetic, Concise) and optional company facts. Gemini drafts a reply, flags the customer's mood and issue type, and the agent can edit and copy it.

**Estimated Time:** 45 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Tone & Style Steering:** Controlling reply register across 4 distinct modes (Friendly, Formal, Apologetic, Concise).
* **Grounding in Company Facts:** Restricting Gemini to provided policies so it never invents refunds, discounts, or delivery dates.
* **Triage Classification via JSON:** Returning `mood`, `topic`, `urgency`, `reply`, and `missingInfo[]` simultaneously.
* **Multilingual Support Detection:** Optionally detecting the customer's language (e.g., Hindi/Hinglish) and replying in kind.

```mermaid
flowchart LR
    Input["Customer Message +<br>Company Facts + Tone"] --> Gemini["Gemini Flash<br>(Support System Inst + Schema)"]
    Gemini --> Triage["Mood / Topic / Urgency Badges"] & Draft["Editable Draft Reply + Copy"]
    Draft --> Alt["More Options (3 Tabs)"] & Lang["Reply in Customer Language"]
```
