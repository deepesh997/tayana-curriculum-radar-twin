# 📋 Project 7: Hands-Free Kitchen / Field Tech Assistant (HandsFreePro)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build a hands-free step-by-step voice assistant for noisy environments (cooking in a kitchen or repairing equipment in the field) where `gpt-live-1.1` reads one step at a time, ignores background clatter and brief *"okay"* / *"mm-hmm"* acknowledgements, and responds instantly to *"wait"* or *"next step"*.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Checklist / Recipe Loader | Must Have | Select or paste a multi-step guide (e.g., Recipe or Equipment Checklist). |
| **REQ-02** | One-Step-at-a-Time Voice Flow | Must Have | Reads current step clearly and waits for *"next"*, *"repeat"*, or *"previous"*. |
| **REQ-03** | Noisy Background Tolerance | Must Have | Ambient kitchen/workshop noise does not trigger false responses. |
| **REQ-04** | Barge-In Command Interrupt | Must Have | Saying *"wait"* or *"repeat that"* mid-sentence stops and obeys immediately. |
| **REQ-05** | High-Contrast Step Display | Nice to Have | Large font current-step card synced via sideband WebSocket for glanceability. |

### 3. Security, Privacy & Latency Gates
* Keep `OPENAI_API_KEY` strictly on the backend server.
* Enable browser `noiseSuppression: true` and `echoCancellation: true` on `getUserMedia`.
* Keep spoken steps short (1–2 sentences) so users don't have to memorize long instructions.
