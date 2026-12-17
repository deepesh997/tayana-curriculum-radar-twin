# 🧪 Project 5: Recipe Card Digitizer (Photo to Structured Recipe) (CardCook)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T5-01** | Clear printed recipe photo | All ingredients and steps extracted accurately. | [ ] |
| **T5-02** | Handwritten recipe card | Mostly accurate; unclear words marked with `?`. | [ ] |
| **T5-03** | Blurry or dark photo | Friendly message or populated `unclearParts` list. | [ ] |
| **T5-04** | Non-recipe photo (e.g., cat) | `"This does not look like a recipe"` message shown. | [ ] |
| **T5-05** | Upload a `.pdf` or `.txt` file | Friendly error; zero API call made. | [ ] |
| **T5-06** | Edit an ingredient quantity / scale 4 → 6 | Edits persist; scaled quantities show `1.5x`. | [ ] |

### 2. Common Troubleshooting Fixes
* **Fractions like `1/2` read wrong:** Prompt `"Convert fractions to decimals and keep the original text in a note."`
* **Steps merged into one paragraph:** Prompt `"Split the method into one step per action."`
* **Image too large:** Prompt `"Resize the image in the browser to max 1600 px before sending."`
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
- [ ] 3 Screenshots (Upload Screen, Digitized Recipe Card, Unclear-Word Highlight)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 6)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
