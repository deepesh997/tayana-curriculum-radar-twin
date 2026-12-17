# 🧪 Project 2: PDF Analyzer (Summary + Q&A) (DocLens)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T2-01** | Upload a one-page invoice PDF | Summary, key points, table with total and date. | [ ] |
| **T2-02** | Upload a 2–3 page article | Summary matches the article; fields table is sensible. | [ ] |
| **T2-03** | Ask `"What is the total amount?"` after Test 1 | Correct amount with `"Source: page 1"`. | [ ] |
| **T2-04** | Ask something not in the PDF | `"Not found in this document"` returned. | [ ] |
| **T2-05** | Upload a `.txt` or `.jpg` file | Friendly error; zero API call made. | [ ] |
| **T2-06** | Click Ask with an empty question | Friendly validation message; zero API call made. | [ ] |

### 2. Common Troubleshooting Fixes
* **Plain text shown instead of sections:** Prompt `"The response is not following the JSON schema. Enable JSON mode with the schema and fix the parser."`
* **API Key / 403 error on Vercel:** Ensure `GEMINI_API_KEY` is added in Vercel Environment Variables and redeploy.
* **404 on page refresh:** Add `vercel.json` rewriting all routes to `/index.html`.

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
- [ ] 3 Screenshots (Upload Screen, Summary & Fields, Q&A with Source)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 6)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
