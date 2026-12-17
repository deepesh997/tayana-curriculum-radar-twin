# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 6: Customer Churn Prediction Workflow

---

### 1. Test Strategy & Objectives
Verify that the `HO06 - Customer Churn Risk Evaluator` flow triggers upon account record modification, invokes the published binary prediction model via record GUID, logs probability to Dataverse, and triggers high-risk retention alerts when probability $\ge 0.75$.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Dataverse Attributes | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-601** | High-Risk Account Update | `DaysSinceLogin = 65`, `Tickets = 9` | Probability $\ge 0.75$; Condition passes; Teams alert posted. | Ready |
| **TC-602** | Healthy Active Account | `DaysSinceLogin = 1`, `Tickets = 0` | Probability $< 0.20$; Condition fails; no alert dispatched. | Ready |
| **TC-603** | Dataverse Score Update | Modified account record | `cr001_ChurnRiskScore` column updated with decimal float. | Ready |
| **TC-604** | Security Log Inspection | Execution run history audit | Inputs/outputs masked with *"Content not shown"* notice. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Binary prediction model trained and published with score $\ge 75\%$.
- [ ] Flow triggers reliably on Dataverse account modification.
- [ ] `Predict by record ID` reads features directly from Dataverse row.
- [ ] Probability scores are persisted back to Dataverse.
- [ ] Teams alert card posts accurately for high-risk accounts.