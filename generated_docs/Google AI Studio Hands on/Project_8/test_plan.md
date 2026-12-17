# 🧪 Project 8: Expense Receipt Reader (Image to Table) (ReceiptBox)
## Test Plan & 100-Mark Rubric (`test_plan.md`)
### Lead Evaluator: Deepesh Jain

---

### 1. QA Test Matrix
| Test ID | Input / Scenario | Expected Result | Pass/Fail |
| :---: | :--- | :--- | :---: |
| **T8-01** | Clear shop bill | Merchant, date, line items, and total all accurate. | [ ] |
| **T8-02** | Restaurant bill with tax | Tax separated; total accurate. | [ ] |
| **T8-03** | Crumpled or dark receipt photo | Reads most fields or provides a clear `readabilityNote`. | [ ] |
| **T8-04** | Random non-receipt photo | Marked `failed` (`isReceipt: false`) with clear reason. | [ ] |
| **T8-05** | Upload 3 receipts together | Three rows created, each tracking its own status. | [ ] |
| **T8-06** | Receipt where items + tax ≠ total | Row flagged with yellow mismatch warning icon. | [ ] |

### 2. Common Troubleshooting Fixes
* **Totals wrong by a digit:** Prompt `"Re-check that items plus tax equal total. If not, set a mismatch flag and keep the printed total."`
* **Mixed date formats:** Prompt `"Show dates as YYYY-MM-DD."`
* **Missing currency:** Prompt `"Return the currency code like INR or USD."`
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
- [ ] 3 Screenshots (Upload Thumbnails, Expenses Table, Receipt Detail)
- [ ] Text file of all prompts used in order
- [ ] Completed QA Test Table (Tests 1 to 6)
- [ ] Short 5-line reflection note (what worked, what broke, how you fixed it)
