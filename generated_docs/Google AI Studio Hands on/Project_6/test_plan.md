# 🧪 Project 6: Customer Support Reply Drafter (Tone Control) (ReplyRight)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T6-01** | Delayed order, Friendly tone | Polite reply using only provided shipping policy. | [ ] |
| **T6-02** | Refund request after 15 days (policy says 7 days) | Does not promise refund; explains policy kindly. | [ ] |
| **T6-03** | Angry complaint, Apologetic tone | Mood `angry`, urgency `high`, sincere apology. | [ ] |
| **T6-04** | Same message across all 4 tones | Clearly distinct styles for each tone. | [ ] |
| **T6-05** | Empty message submitted | Friendly error; zero API call made. | [ ] |
| **T6-06** | Hinglish customer message | Message understood; coherent reply drafted. | [ ] |

### 2. Common Troubleshooting Fixes
* **Reply invents a policy:** Prompt `"Use only the company facts. If it is not there, say you will check."`
* **Reply too long:** Prompt `"Maximum 120 words."`
* **Tone differences weak:** Prompt `"Give each tone a clear style guide in the system instruction."`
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
- [ ] 3 Screenshots (Input Screen, Drafted Reply, Tone Comparison)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 6)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
