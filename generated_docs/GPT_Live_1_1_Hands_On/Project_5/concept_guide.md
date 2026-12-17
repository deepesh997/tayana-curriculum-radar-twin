# 📘 Project 5: Multilingual Role-Play Voice Coach (SpeakFlow)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build a real-time spoken language tutor using `gpt-live-1.1` where learners practice scenarios (Cafe Order, Job Interview, Asking Directions) in English, Hindi, Spanish, or French—benefiting from `gpt-live-1.1`'s steady multilingual accent consistency and learner-friendly pause tolerance.

**Estimated Time:** 60 – 90 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 1, 4

---

### 1. Core Concepts Taught
* **Multilingual Voice Consistency:** `gpt-live-1.1` maintains steady pronunciation and tone across languages without jarring accent shifts.
* **Pause Tolerance for Learners:** Tuning silence/interruption instructions so hesitant learners aren't cut off mid-thought.
* **Dynamic Persona Injection:** Updating scenario, language, and proficiency level (`Beginner`, `Intermediate`, `Advanced`) per session.
* **Gentle Post-Turn Coaching:** Offering a natural in-character reply plus one brief, encouraging phrasing tip.

```mermaid
flowchart LR
    Setup["Language + Level +<br>Scenario Selector"] --> Session["POST /api/session<br>(Dynamic System Prompt)"]
    Session --> WebRTC["WebRTC Live Voice<br>(gpt-live-1.1)"]
    WebRTC <--> Learner["Learner Mic / Speaker<br>(Pause-Tolerant Turn-Taking)"]
    WebRTC --> Notes["Sideband Transcript +<br>Vocabulary & Tips Panel"]
```
