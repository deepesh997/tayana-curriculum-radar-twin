# 🧪 Project 2: Restaurant Delivery Order Voice Agent (BiteLine)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T2-01** | Order 2 menu items by voice | Delegation fires; both items added with accurate prices. | [ ] |
| **T2-02** | Interrupt mid-readback to change quantity | Voice stops; backend cart updates quantity cleanly. | [ ] |
| **T2-03** | Request an out-of-menu item | Backend flags unavailable; voice agent offers valid menu items. | [ ] |
| **T2-04** | Confirm order with address | Final order ID and ETA spoken and logged. | [ ] |
| **T2-05** | Simulated backend delay (2s) | Voice agent handles pause gracefully without dropping call. | [ ] |

### 2. Common Troubleshooting Fixes
* **Delegation never triggers:** Confirm `delegation.type` is set to `"client"` in session creation and sideband WS is subscribed.
* **Stale cart total:** Keep cart state in the backend session store keyed by `session_id`, not in prompt memory alone.
* **Dead silence during lookup:** Instruct `gpt-live-1.1` to give a brief natural filler (*"Let me check that for you..."*) when delegating.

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
