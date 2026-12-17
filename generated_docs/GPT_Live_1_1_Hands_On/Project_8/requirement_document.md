# 📋 Project 8: Clinic Intake & Triage Voice Screener (CareIntake)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build a pre-visit clinic intake voice screener using `gpt-live-1.1` with **Client Delegation**. The voice agent collects patient symptoms, allergies, and visit reason at a patient-friendly pace (tolerating pauses) while delegating structured intake validation and emergency red-flag checks to a backend workflow.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | WebRTC Intake Voice UI | Must Have | Voice call controls + live Structured Intake Form preview. |
| **REQ-02** | Safety Disclaimer Opening | Must Have | Opening line states this is an intake screener, not medical diagnosis. |
| **REQ-03** | Client Delegation Validation | Must Have | Backend agent validates captured fields and checks emergency red-flag keywords. |
| **REQ-04** | Pause-Friendly Pacing | Must Have | Handles slow speech and thinking pauses without cutting off the caller. |
| **REQ-05** | Structured Intake Summary | Must Have | Final screen displays structured JSON/card for clinic staff review. |

### 3. Security, Privacy & Latency Gates
* Use synthetic/fake test patient data only—never enter real PHI without compliant hosting.
* Never expose `OPENAI_API_KEY` in browser code.
* If emergency red-flag symptoms are detected, immediately advise calling emergency services (e.g., 911/112).
