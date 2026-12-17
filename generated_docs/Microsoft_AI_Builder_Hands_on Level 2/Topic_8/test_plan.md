# Test Plan: Microsoft AI Builder Level 2
## Topic 8: Sales Lead Qualification Automation

---

### 1. Test Strategy & Objectives
Verify that the `HO08_L2 - Sales Lead Qualification Automation` flow triggers upon lead creation in Dataverse, executes predictive scoring, assigns leads based on probability thresholds, and alerts sales teams via Teams.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Lead Profile | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-801** | Enterprise High-Value Lead | $15M Revenue, 250 Employees, 14 Visits | Probability $\ge 0.70$; Status = `Qualified - High Value`; Teams alert sent. | Ready |
| **TC-802** | Low-Propensity Lead | $50K Revenue, 2 Employees, 1 Visit | Probability $< 0.30$; Status = `Nurture Queue`; No sales alert. | Ready |
| **TC-803** | Dataverse Score Persistence | Any valid submitted lead | `cr001_ConversionProbability` column updated with float decimal. | Ready |
| **TC-804** | Security Verification | Flow execution audit history | Revenue and contact info masked in flow execution run history logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Flow triggers reliably on Dataverse row addition.
- [ ] Prediction model evaluates lead features in $< 3$ seconds.
- [ ] Probability score persists to Dataverse record.
- [ ] High-propensity leads are assigned to senior account executive.
- [ ] Rich notification delivered to Teams sales channel.