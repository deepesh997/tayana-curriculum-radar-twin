# 📘 Project 8: Clinic Intake & Triage Voice Screener (CareIntake)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build a pre-visit clinic intake voice screener using `gpt-live-1.1` with **Client Delegation**. The voice agent collects patient symptoms, allergies, and visit reason at a patient-friendly pace (tolerating pauses) while delegating structured intake validation and emergency red-flag checks to a backend workflow.

**Estimated Time:** 90 – 120 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 4, 7

---

### 1. Core Concepts Taught
* **Empathetic, Pause-Tolerant Voice UX:** Allowing callers time to recall medications or symptoms without rushing.
* **Client Delegation for Safety:** Delegating red-flag symptom checks (chest pain, severe breathing difficulty) to deterministic backend rules.
* **Structured Intake JSON:** Building a clean intake summary (`reason`, `duration`, `allergies`, `redFlags`) via sideband WebSocket.
* **Privacy & Disclaimer Guardrails:** Making clear the screener does not provide medical diagnoses.

```mermaid
flowchart LR
    Patient["Patient Voice<br>(WebRTC)"] <--> Live["gpt-live-1.1<br>(Empathetic Intake)"]
    Live -- "Sideband WS<br>Client Delegation" --> Backend["Intake & Safety<br>Workflow Agent"]
    Backend -- "Red-Flag / Next Q" --> Live
    Backend --> Summary["Structured Intake<br>Summary Card"]
```
