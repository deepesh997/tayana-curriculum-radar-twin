# 🧪 Project 10: Lost-and-Found Local Noticeboard (FindIt)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T10-01** | Sign in, post a Found wallet with photo | Card appears with AI description and tags. | [ ] |
| **T10-02** | Refresh the page | Post remains persisted. | [ ] |
| **T10-03** | Search `"wallet"` | Matching post displayed. | [ ] |
| **T10-04** | Filter by Lost | Only Lost items displayed. | [ ] |
| **T10-05** | Second user tries `"Mark as returned"` on first user's post | Action blocked / not allowed. | [ ] |
| **T10-06** | Upload photo with visible ID card | Personal-details warning banner displayed. | [ ] |
| **T10-07** | Submit form with no title | Friendly validation error; nothing saved. | [ ] |

### 2. Common Troubleshooting Fixes
* **Data disappears on refresh:** Prompt `"Save posts in the database, not only in state."`
* **Photo too large:** Prompt `"Resize photos to max 1200 px before saving."`
* **Tags too generic:** Prompt `"Give specific tags: colour, material, brand if visible."`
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
- [ ] 4 Screenshots (Noticeboard, New Post with AI Tags, Matches, Filter by Lost)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 7)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
