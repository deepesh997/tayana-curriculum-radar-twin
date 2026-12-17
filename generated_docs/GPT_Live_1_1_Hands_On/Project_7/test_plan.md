# 🧪 Project 7: Hands-Free Kitchen / Field Tech Assistant (HandsFreePro)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T7-01** | Start guide and say *"next"* | Advances cleanly from Step 1 to Step 2; UI updates. | [ ] |
| **T7-02** | Play background noise while silent | Agent does not hallucinate commands or interrupt. | [ ] |
| **T7-03** | Interrupt mid-step with *"wait, repeat"* | Agent stops and repeats current step. | [ ] |
| **T7-04** | Say *"mm-hmm"* while agent speaks | Agent finishes current step smoothly. | [ ] |
| **T7-05** | Say *"go back"* | Returns to previous step accurately. | [ ] |

### 2. Common Troubleshooting Fixes
* **Background noise triggers agent:** Confirm `noiseSuppression: true` in `getUserMedia` and instruct agent to ignore non-speech/ambient sounds.
* **Agent reads multiple steps at once:** Enforce `Read strictly one step per turn` in system instructions.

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
