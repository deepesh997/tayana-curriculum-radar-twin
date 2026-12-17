# 📘 Project 3: Appointment Booking Voice Assistant (SlotSync)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build an interactive voice scheduling assistant using `gpt-live-1.1` and **Built-In Delegation with Responses**. When a caller asks to book, reschedule, or check availability, `gpt-live-1.1` delegates reasoning and custom calendar tool execution to the Responses backend and speaks the confirmed slot back.

**Estimated Time:** 75 – 105 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 3, 4, 5

---

### 1. Core Concepts Taught
* **Built-In Delegation with Responses:** Offloading tool selection, date/time reasoning, and custom function calls to a backend model via Responses.
* **Context Handoff:** Passing caller name, preferred date, and service type cleanly into the delegated Responses call.
* **Non-Blocking Voice Flow:** Keeping the conversation responsive while slot availability is checked.
* **Conflict & Double-Booking Prevention:** Validating slot availability deterministically inside the custom calendar function.

```mermaid
flowchart LR
    User["Caller Voice<br>(WebRTC)"] <--> Live["gpt-live-1.1<br>(Voice Layer)"]
    Live -- "Built-In Delegation" --> Resp["Responses Model<br>(Reasoning + Tool Choice)"]
    Resp --> Tools["Custom Functions:<br>check_slots / book_slot"]
    Tools --> Cal["bookings.json / Calendar"]
    Resp -- "Confirmed Slot" --> Live
```
