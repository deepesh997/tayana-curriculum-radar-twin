# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 8: Automated Invoice Approval Workflow

---

### 1. Test Strategy & Objectives
Verify that the `HO08 - Invoice Approval Orchestrator` flow automatically processes low-value invoices ($\le $5,000), intercepts high-value orders ($> $5,000), dispatches interactive Teams Adaptive Cards, and logs approval outcomes in Dataverse.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Invoice Total | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-801** | Straight-Through Processing | $1,500 (Clean PDF) | Condition True; Auto-approved without human intervention; Dataverse logged. | Ready |
| **TC-802** | High-Value Approval Request | $12,500 (Clean PDF) | Condition False; Teams card sent; Manager clicks Approve; Logged as `Manager-Approved`. | Ready |
| **TC-803** | High-Value Manager Rejection | $8,200 (Clean PDF) | Teams card sent; Manager enters comment and clicks Reject; Logged as `Rejected`. | Ready |
| **TC-804** | Low-Confidence Math Error | $2,000 ($100 tax math mismatch) | Math condition fails; forced to Teams approval card despite total $\le $5,000. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Email attachment triggers AI Builder extraction cleanly.
- [ ] Multi-criteria formula correctly evaluates total, confidence, and math.
- [ ] Low-value invoices are auto-approved in $< 10$ seconds.
- [ ] High-value invoices post interactive Teams Adaptive Cards.
- [ ] Approver identity and comments are recorded in Dataverse.