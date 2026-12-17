# 🧪 Project 10: Automated Voice Eval & Latency Benchmark Suite (VoiceEval)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T10-01** | Run Crawl single-turn eval with prior context | Transcript, backend assertion, and latency recorded. | [ ] |
| **T10-02** | Run multi-turn simulated caller (3 attempts) | Task completion rate (e.g., 3/3) reported. | [ ] |
| **T10-03** | Run Phone-Line & Background Speech variants | Degradation or failures surfaced clearly in report. | [ ] |
| **T10-04** | Compute P50 and P90 latency | Percentiles calculated accurately across all runs. | [ ] |
| **T10-05** | Intentionally break a backend tool | Eval report pinpoints backend failure vs voice layer. | [ ] |

### 2. Common Troubleshooting Fixes
* **Single pass looks good, prod fails:** Always run >= 3 attempts per scenario and inspect P90 latency, not just averages.
* **Simulated caller loops forever:** Enforce a strict `max_turns` cap (e.g., 8 turns) and explicit goal-completion check.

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
