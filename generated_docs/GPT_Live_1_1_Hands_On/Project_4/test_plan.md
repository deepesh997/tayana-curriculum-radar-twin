# 🧪 Project 4: Deterministic IT Helpdesk Router (DeskRoute)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T4-01** | Report locked password with valid employee ID | Decisions routes to `password`; reset link workflow fires. | [ ] |
| **T4-02** | Report VPN down | Decisions routes to `vpn`; live status check returned. | [ ] |
| **T4-03** | Report broken laptop / hardware failure | Decisions routes to `hardware`; Tier-2 ticket ID generated. | [ ] |
| **T4-04** | Omit employee ID initially | Agent asks for employee ID before executing reset. | [ ] |
| **T4-05** | Ambiguous issue | Routes safely to `other` / general triage without crashing. | [ ] |

### 2. Common Troubleshooting Fixes
* **Decisions trigger fires too early:** Require both `employee_id` and `issue_type` before executing the backend workflow.
* **Voice agent invents ticket numbers:** Instruct `gpt-live-1.1` to read only the exact `ticket_id` returned by the backend.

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
