# 🧪 Project 5: Multilingual Role-Play Voice Coach (SpeakFlow)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T5-01** | Start Beginner Cafe scenario | Agent greets in character with simple, slow-paced sentences. | [ ] |
| **T5-02** | Pause 2 seconds mid-sentence | Agent waits patiently instead of interrupting. | [ ] |
| **T5-03** | Speak a sentence with a grammar error | Agent gives kind 1-line tip and stays in character. | [ ] |
| **T5-04** | Switch language to Hindi or French | Consistent pronunciation and natural accent maintained. | [ ] |
| **T5-05** | Click Repeat Slower | Agent repeats last turn clearly and slowly. | [ ] |

### 2. Common Troubleshooting Fixes
* **Agent interrupts too fast:** Add explicit pause-tolerance guidance in system instructions and test VAD/turn sensitivity.
* **Replies too long for Beginner:** Enforce `Maximum 2 short sentences` in the Beginner template.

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
