# 🧪 Project 6: Order Status & Refund Support Agent (CarePulse)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T6-01** | Ask status of valid `order_id` | Accurate status and items spoken. | [ ] |
| **T6-02** | Request refund for 3-day-old order | Decisions approves; refund confirmation spoken. | [ ] |
| **T6-03** | Request refund for 15-day-old order | Decisions denies; agent explains 7-day policy kindly. | [ ] |
| **T6-04** | Ask for unknown `order_id` | Clear "not found" message; asks caller to re-check. | [ ] |
| **T6-05** | Ask to speak to a manager | Escalation ticket created and ID spoken. | [ ] |

### 2. Common Troubleshooting Fixes
* **Agent approves expired refund:** Ensure Decisions returns an explicit `reason` and system instruction forbids overriding it.
* **Order ID misheard:** Instruct agent to read back alphanumeric order IDs character-by-character for confirmation.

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
