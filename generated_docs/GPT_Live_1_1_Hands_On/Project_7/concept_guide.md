# 📘 Project 7: Hands-Free Kitchen / Field Tech Assistant (HandsFreePro)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build a hands-free step-by-step voice assistant for noisy environments (cooking in a kitchen or repairing equipment in the field) where `gpt-live-1.1` reads one step at a time, ignores background clatter and brief *"okay"* / *"mm-hmm"* acknowledgements, and responds instantly to *"wait"* or *"next step"*.

**Estimated Time:** 60 – 90 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 1, 4

---

### 1. Core Concepts Taught
* **Background Noise Resilience:** Leveraging `gpt-live-1.1`'s full-duplex audio model to stay reliable amid ambient noise.
* **Acknowledgement vs. Command Separation:** Not treating *"got it"* or *"mm-hmm"* as an interruption while acting immediately on *"stop"*, *"repeat"*, or *"next"*.
* **Hands-Free Step State:** Tracking current step index on the sideband server so the user never loses their place.
* **Concise Spoken Formatting:** Converting dense checklists into single-action spoken instructions.

```mermaid
flowchart LR
    User["Hands-Free User<br>(Noisy Environment)"] <--> Live["gpt-live-1.1<br>(Noise + Ack Handling)"]
    Live <--> Server["Sideband WS<br>(Step Tracker State)"]
    Server --> UI["Large High-Contrast<br>Step Card UI"]
```
