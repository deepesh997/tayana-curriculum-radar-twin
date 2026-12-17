# 🧪 Project 1: Live Voice Concierge & FAQ Desk (VoxDesk)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T1-01** | Click Start Call with mic allowed | WebRTC connects; opening greeting plays clearly. | [ ] |
| **T1-02** | Ask a factual FAQ question | Concise 1–2 sentence spoken answer + transcript logged. | [ ] |
| **T1-03** | Interrupt agent mid-sentence with new question | Agent stops speaking immediately and answers new question. | [ ] |
| **T1-04** | Say *"mm-hmm"* while agent is explaining | Agent continues smoothly without restarting. | [ ] |
| **T1-05** | Deny mic permission in browser | Friendly error shown; no crash. | [ ] |
| **T1-06** | Click End Call | Mic indicator turns off; WebRTC and sideband WS close cleanly. | [ ] |

### 2. Common Troubleshooting Fixes
* **No audio heard:** Verify remote `ontrack` is bound to an `<audio autoplay>` element and browser audio is unmuted.
* **Sideband WS disconnects immediately:** Ensure `session_id` is passed in the WebSocket URL and `OPENAI_API_KEY` is in the server `Authorization` header.
* **Agent talks over user:** Tighten system instruction interruption policy and verify echo cancellation (`echoCancellation: true`) on `getUserMedia`.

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
