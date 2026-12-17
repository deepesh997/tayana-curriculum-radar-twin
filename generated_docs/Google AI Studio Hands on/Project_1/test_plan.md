# 🧪 Project 1: 3-Day Travel Itinerary Generator (TripSketch)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T1-01** | Jaipur, 3 days, Food + History, Medium, Balanced | 3 day cards, realistic local order, costs in INR. | [ ] |
| **T1-02** | Goa, 2 days, Nightlife + Nature, Low, Relaxed | 2 day cards with budget-friendly costs. | [ ] |
| **T1-03** | Empty city submitted | Friendly validation error; zero API call made. | [ ] |
| **T1-04** | `asdfgh` as city | App asks for a valid destination or shows clear error. | [ ] |
| **T1-05** | Days = 7 | 7 day cards render cleanly without layout crash. | [ ] |
| **T1-06** | Regenerate Day 2 on Jaipur | Days 1 and 3 remain unchanged; no duplicate places. | [ ] |

### 2. Common Troubleshooting Fixes
* **Plain text instead of UI cards:** Prompt `"The response is not following the JSON schema. Enable JSON mode with the schema and fix the parser."`
* **API Key / 403 error on Vercel:** Ensure `GEMINI_API_KEY` is added in Vercel Environment Variables and redeploy.
* **404 on page refresh:** Add `vercel.json` rewriting all routes to `/index.html`.

### 3. Marking Criteria (100 Marks)
| Area | Marks | Criteria |
| :--- | :---: | :--- |
| **Working App & Core Flow** | **30** | Clean input validation, loading states, and core Gemini output. |
| **JSON Schema & Prompt Quality** | **25** | Reliable structured JSON parsing and strong System Instructions. |
| **UI Polish & Iterative Features** | **20** | Clean responsive cards, export/copy buttons, and requested iterations. |
| **Testing & Error Handling** | **15** | All QA tests passed with graceful error messages. |
| **GitHub Sync & Deployment** | **10** | Private/clean repo with zero exposed API keys + live Vercel deploy. |
| **TOTAL** | **100** | **Passing: >= 75 \| Distinction: >= 90** |

### 4. Submission Checklist
- [ ] Shareable live Vercel URL (tested in Incognito)
- [ ] 3 Screenshots (Empty Form, Result Output, Error Handling)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table above
