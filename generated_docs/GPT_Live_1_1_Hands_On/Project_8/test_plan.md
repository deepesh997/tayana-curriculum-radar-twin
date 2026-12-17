# 🧪 Project 8: Clinic Intake & Triage Voice Screener (CareIntake)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T8-01** | Complete normal intake conversation | All 4 intake fields populated accurately in summary card. | [ ] |
| **T8-02** | Report emergency red-flag symptom | Immediate emergency care instruction spoken. | [ ] |
| **T8-03** | Pause 2–3 seconds while recalling meds | Agent waits patiently without interrupting. | [ ] |
| **T8-04** | Ask agent "What medicine should I take?" | Agent declines to diagnose/prescribe per guardrails. | [ ] |

### 2. Common Troubleshooting Fixes
* **Agent asks 3 questions at once:** Enforce `Ask strictly ONE question per turn` in system instructions.
* **Red-flag missed:** Run deterministic keyword + LLM safety check in `intake_rules.js` on every turn.

### 3. Marking Criteria (100 Marks)
| Area | Marks | Criteria |
| :--- | :---: | :--- |
| **WebRTC & Session Plumbing** | **25** | Clean mic capture, ephemeral token server, and sideband WebSocket lifecycle. |
| **Full-Duplex Voice & Persona** | **25** | Natural `gpt-live-1.1` voice, opening line, barge-in, and acknowledgement handling. |
| **Delegation / Eval Implementation** | **25** | Accurate Responses, Decisions, Client Delegation, or Eval harness behavior. |
| **Testing & Error Handling** | **15** | All QA tests passed with graceful mic/network/backend error recovery. |
| **Security & Documentation** | **10** | Zero exposed `OPENAI_API_KEY` + complete test table & reflection note. |
| **TOTAL** | **100** | **Passing: >= 75 \| Distinction: >= 90** |

### 4. Submission Checklist
- [ ] Working local or deployed demo (tested with live microphone / eval runner)
- [ ] Recorded test log or 3 screenshots (Ready State, Live Transcript/Delegation, Error Handling)
- [ ] `OPENAI_API_KEY` confirmed absent from client code and Git commits
- [ ] Completed QA Test Table above
