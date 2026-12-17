# 📋 Project 10: Automated Voice Eval & Latency Benchmark Suite (VoiceEval)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build an automated **Crawl-Walk-Run** evaluation harness for your `gpt-live-1.1` voice agents. Test single-turn audio prompts (Crawl), multi-turn simulated callers across clean, background-speech, and phone-line audio (Walk/Run), and grade task completion plus P50/P90 response latency.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Scenario Suite Definition | Must Have | `scenarios.json` with at least 6 voice test cases (happy path, barge-in, noisy audio, invalid request). |
| **REQ-02** | Crawl Stage: Single-Request Eval | Must Have | Converts text test request to caller audio (with optional prior context) and grades single-turn response. |
| **REQ-03** | Walk/Run Stage: Multi-Turn Sim | Must Have | Runs automated simulated caller against `gpt-live-1.1` across multiple turns until task completion. |
| **REQ-04** | Audio Condition Variants | Must Have | Tests scenarios under Clean, Background Speech, and Phone-Line audio profiles. |
| **REQ-05** | Latency & Pass-Rate Report | Must Have | Computes task completion rate across repeated attempts plus P50 and P90 latency metrics. |

### 3. Security, Privacy & Latency Gates
* Keep `OPENAI_API_KEY` strictly in `.env`; never commit eval audio or keys to public repos.
* Run each critical scenario multiple times (e.g., 3 attempts) to catch non-deterministic barge-in or latency spikes.
* Separate conversational grading from backend tool/delegation assertions so failures pinpoint the exact layer.
