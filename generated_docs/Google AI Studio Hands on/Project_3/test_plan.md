# 🧪 Project 3: Resume Screener (Score + Reasons) (FitCheck)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T3-01** | Job: Python developer; Resume of a Python developer | Score 75 or more; core skills matched. | [ ] |
| **T3-02** | Same job; Resume of a graphic designer | Score below 40; missing skills clearly listed. | [ ] |
| **T3-03** | 3 resumes screened at once | Ranked table sorted descending by score. | [ ] |
| **T3-04** | Empty job description submitted | Friendly error; zero API call made. | [ ] |
| **T3-05** | Resume missing a skills section | App states what it could not find; no made-up skills. | [ ] |

### 2. Common Troubleshooting Fixes
* **Scores always similar:** Prompt `"Use the rubric strictly and spread scores across the full range."`
* **Candidate names missing:** Prompt `"Read the candidate name from the top of the resume."`
* **PDF upload ignored:** Prompt `"Attach uploaded PDFs to the Gemini request as inline data."`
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
- [ ] 3 Screenshots (Input Form, Ranked Table, Candidate Detail Card)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 5)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
