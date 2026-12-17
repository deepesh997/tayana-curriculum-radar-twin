# 🧪 Project 7: Meeting Notes to Action Items (ActionPad)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T7-01** | Clean notes with names and dates | All actions extracted with accurate owners and dates. | [ ] |
| **T7-02** | Messy chat-style transcript | Action items found; summary is coherent. | [ ] |
| **T7-03** | Notes with no action items | `"No action items found"`; summary still displayed. | [ ] |
| **T7-04** | Action without a stated owner | Owner renders as `"Unassigned"`. | [ ] |
| **T7-05** | `"Ravi to send report next Friday"` + meeting date | Due date resolved to the exact Friday. | [ ] |
| **T7-06** | Empty notes submitted | Friendly error; zero API call made. | [ ] |

### 2. Common Troubleshooting Fixes
* **Invented owners:** Prompt `"Use null when the owner is not stated."`
* **Duplicate actions:** Prompt `"Merge actions that mean the same thing."`
* **Wrong dates:** Prompt `"Show the resolved date and the original phrase."`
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
- [ ] Shareable live Vercel URL (tested in Incognito)
- [ ] 3 Screenshots (Input Screen, Extracted Actions Table, Group-by-Owner View)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 6)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
