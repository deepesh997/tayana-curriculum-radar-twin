# 🧪 Project 4: Community RSVP App (Database-Backed) (RunClub RSVP)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T4-01** | Sign in, add an event `"Sunday 5K"` | Event appears in the upcoming list. | [ ] |
| **T4-02** | Tap Going | Count becomes 1; your name appears in attendee list. | [ ] |
| **T4-03** | Refresh the page | Event and RSVP remain persisted. | [ ] |
| **T4-04** | Open app as second user, tap Going | Count becomes 2. | [ ] |
| **T4-05** | As second user, try to delete first user's event | Action blocked / not allowed. | [ ] |
| **T4-06** | Add event with empty title | Friendly validation error; nothing saved. | [ ] |

### 2. Common Troubleshooting Fixes
* **Data disappears on refresh:** Prompt `"Save events and RSVPs in the database, not in component state."`
* **Sign-in fails in preview:** Prompt `"Fix Google sign-in for the preview URL and show a clear error if it fails."`
* **Count wrong:** Prompt `"Compute going count from RSVP records with status Going."`
* **API Key / 403 error on Vercel:** Ensure `GEMINI_API_KEY` is added in Vercel Environment Variables and redeploy.

### 3. Marking Criteria (100 Marks)
| Area | Marks | Criteria |
| :--- | :---: | :--- |
| **Working App & Core Flow** | **30** | Clean input validation, loading states, and core Gemini output. |
| **JSON Schema & Prompt Quality** | **25** | Reliable structured JSON parsing (or DB rules) and strong System Instructions. |
| **UI Polish & Iterative Features** | **20** | Clean responsive cards, exports/filters, and requested iterations. |
| **Testing & Error Handling** | **15** | All QA tests passed with graceful error messages. |
| **GitHub Sync & Deployment** | **10** | Private/clean repo with zero exposed API keys + live Vercel deploy. |
| **TOTAL** | **100** | **Passing: >= 75 \| Distinction: >= 90** |

### 4. Submission Checklist
- [ ] Shareable live Vercel URL (tested in Incognito with a second account)
- [ ] 4 Screenshots (Events List, RSVP Done, Attendee List, Add Event Form)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 6)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
