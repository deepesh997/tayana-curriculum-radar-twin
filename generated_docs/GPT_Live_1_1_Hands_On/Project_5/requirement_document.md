# 📋 Project 5: Multilingual Role-Play Voice Coach (SpeakFlow)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build a real-time spoken language tutor using `gpt-live-1.1` where learners practice scenarios (Cafe Order, Job Interview, Asking Directions) in English, Hindi, Spanish, or French—benefiting from `gpt-live-1.1`'s steady multilingual accent consistency and learner-friendly pause tolerance.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Scenario & Level Setup | Must Have | Dropdowns for Language (English, Hindi, Spanish, French), Level (Beginner/Int/Adv), and Scenario. |
| **REQ-02** | In-Character Role-Play | Must Have | Agent speaks first in character at the selected difficulty level. |
| **REQ-03** | Learner Pause Tolerance | Must Have | Brief thinking pauses by the learner do not cause the agent to talk over them. |
| **REQ-04** | Gentle Correction Mode | Must Have | When learner makes a clear mistake, agent responds naturally and offers one kind tip. |
| **REQ-05** | Live Transcript & Vocab Log | Nice to Have | Sideband WebSocket logs transcript and highlights useful phrases in the UI. |

### 3. Security, Privacy & Latency Gates
* Never expose `OPENAI_API_KEY` in client code.
* Enforce respectful, encouraging coaching rules in system instructions (never mock mistakes).
* Allow instant scenario reset (`End & Switch Scenario`) closing the old WebRTC session cleanly.
