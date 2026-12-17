# 📘 Project 10: Automated Voice Eval & Latency Benchmark Suite (VoiceEval)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build an automated **Crawl-Walk-Run** evaluation harness for your `gpt-live-1.1` voice agents. Test single-turn audio prompts (Crawl), multi-turn simulated callers across clean, background-speech, and phone-line audio (Walk/Run), and grade task completion plus P50/P90 response latency.

**Estimated Time:** 75 – 105 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 2, 8

---

### 1. Core Concepts Taught
* **Two Evaluation Axes:** Grading both `gpt-live-1.1` conversational quality and backend delegation/tool accuracy.
* **Crawl-Walk-Run Stages:** Progressing from single generated caller audio requests (with prior context) to full simulated multi-turn calls.
* **Audio Condition Matrix:** Testing `Clean audio`, `Background speech`, and `Phone line` degradation.
* **Latency Percentiles (P50 / P90):** Measuring silent wait time during backend work (e.g., `0.90 s` / P90 tail latency) rather than trusting one demo call.

```mermaid
flowchart LR
    Scenarios["Test Scenarios JSON<br>(Clean / Noise / Phone)"] --> Sim["Simulated Caller<br>(Generated Audio)"]
    Sim <--> Target["gpt-live-1.1 App<br>(+ Backend Delegation)"]
    Target --> Grader["Eval Grader<br>(Task Completion + P50/P90 Latency)"]
    Grader --> Report["Eval Dashboard /<br>JSON Report"]
```
