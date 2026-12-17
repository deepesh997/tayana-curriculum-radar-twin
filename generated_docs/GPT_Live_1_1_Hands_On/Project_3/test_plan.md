# 🧪 Project 3: Appointment Booking Voice Assistant (SlotSync)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T3-01** | Ask for open slots on a valid future date | `check_slots` runs; accurate open times spoken. | [ ] |
| **T3-02** | Book an open slot with name + service | `book_slot` persists to `bookings.json`; UI updates. | [ ] |
| **T3-03** | Attempt to book an already-taken slot | Conflict detected; 2 nearest alternatives offered. | [ ] |
| **T3-04** | Say *"book me for yesterday"* | Politely rejects past date; asks for future date. | [ ] |
| **T3-05** | Cancel an existing booking by name | `cancel_slot` removes booking and frees the slot. | [ ] |

### 2. Common Troubleshooting Fixes
* **Wrong year/date resolved:** Inject `Current Date: YYYY-MM-DD` dynamically into the session/Responses context.
* **Agent confirms before tool finishes:** Instruct `gpt-live-1.1` to wait for tool output before saying "booked".
* **Schema validation error:** Ensure `time` format (`HH:MM`) is normalized on the backend before comparing.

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
