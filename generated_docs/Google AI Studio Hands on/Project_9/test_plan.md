# 🧪 Project 9: Language Practice Chatbot with Role-Play (TalkBuddy)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T9-01** | Beginner, Cafe, send `"I want coffee"` | Short in-character reply; feedback suggests `"I would like"`. | [ ] |
| **T9-02** | Intermediate, Job interview | Natural interview questions; stays in character. | [ ] |
| **T9-03** | Sentence with a clear grammar mistake | Feedback shows corrected sentence and simple reason. | [ ] |
| **T9-04** | Grammatically correct sentence | Feedback sets `hadMistake: false` / confirms no mistake. | [ ] |
| **T9-05** | Ask 5 questions in a row | AI remembers earlier conversation context. | [ ] |
| **T9-06** | Empty message submitted | Friendly message; zero API call made. | [ ] |

### 2. Common Troubleshooting Fixes
* **AI breaks character:** Prompt `"Never leave the role. If asked something off-topic, answer briefly in character."`
* **Replies too long or hard:** Prompt `"Max 2 sentences, use only common words for Beginner."`
* **Feedback object missing:** Prompt `"Always fill the feedback object, set hadMistake false if all correct."`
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
- [ ] 3 Screenshots (Setup Screen, Chat with Feedback Card, Vocabulary Panel)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 6)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
