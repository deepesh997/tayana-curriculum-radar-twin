# Test Plan: Microsoft AI Builder Level 2
## Topic 6: Customer Feedback Intelligence Dashboard

---

### 1. Test Strategy & Objectives
Verify that the `HO06_L2 - Customer Feedback Intelligence Dashboard` flow triggers on Microsoft Forms survey submissions, chains Sentiment, Category, and Key Phrase models, logs records in Dataverse, and alerts Teams on high-negative reviews.

---

### 2. Test Matrix

| Test ID | Test Scenario | Submitted Feedback Comment | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-601** | Severe Detractor Review | *"Horrible experience! App deleted my data. Demand refund."* | Negative score $\ge 0.85$; Teams escalation posted; Dataverse row inserted. | Ready |
| **TC-602** | Glowing Promoter Review | *"Loving the new user interface. Fast and intuitive!"* | Positive sentiment; No escalation triggered; Dataverse row inserted. | Ready |
| **TC-603** | Neutral Technical Feedback | *"System was offline for 10 minutes yesterday morning."* | Category = `Technical`; Neutral sentiment; Dataverse row inserted. | Ready |
| **TC-604** | Security Log Inspection | Execution audit history | Responder email and raw comments masked in flow run logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Forms survey submission triggers flow instantly.
- [ ] Three cognitive actions execute sequentially in $< 5$ seconds.
- [ ] Multi-dimensional metrics persist to Dataverse table.
- [ ] Teams alert triggers only when negative confidence $\ge 0.85$.
- [ ] Secure inputs/outputs hide customer feedback in logs.