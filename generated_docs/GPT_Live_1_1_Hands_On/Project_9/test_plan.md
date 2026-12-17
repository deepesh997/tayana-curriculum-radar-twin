# 🧪 Project 9: Voice Wrapper for Legacy CRM Text Agent (VoiceBridge)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T9-01** | Ask for account summary by company name | Text agent runs; concise spoken summary returned. | [ ] |
| **T9-02** | Say *"Log a note on that account"* | Context preserved; note saved to `crm_db.json`. | [ ] |
| **T9-03** | Create a follow-up task by voice | Task persisted and shown in Live CRM Feed. | [ ] |
| **T9-04** | Ask for non-existent account | Friendly not-found response; no crash. | [ ] |

### 2. Common Troubleshooting Fixes
* **Agent reads raw JSON:** Add explicit `Summarize naturally in 1-2 sentences, never read JSON keys` to system instructions.
* **Context lost between turns:** Store `active_account_id` per `session_id` on the bridge server.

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
