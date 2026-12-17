# Test Plan: Microsoft AI Builder Level 2
## Topic 10: AI-Powered Enterprise Service Request Portal

---

### 1. Test Strategy & Objectives
Verify the end-to-end operation of the `HO10_L2 - AI Enterprise Service Request Portal` across multi-channel ingestion, Category Classification, Entity Extraction, Generative AI GPT Prompts, Try-Catch exception handling, Teams Adaptive Card approvals, and Dataverse state tracking.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Service Request Payload | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-1001** | Standard Self-Service Inquiry | Forms submission: Wi-Fi setup inquiry | Classified as IT; GPT prompt generates solution; Dataverse = `Resolved`; User emailed. | Ready |
| **TC-1002** | High-Cost Hardware Purchase | Hardware request, Cost = $750 | Cost $> $500 triggers Teams approval card; Status = `Approved` upon sign-off. | Ready |
| **TC-1003** | Resiliency & Error Handling | Corrupted payload triggering AI failure | `Scope: Try` fails; `Scope: Catch` catches error; Status = `Failed`; Teams alert sent. | Ready |
| **TC-1004** | Security Log Inspection | Execution run audit history | All employee details and financial figures masked with secure output tags. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Multi-model orchestrator executes cleanly inside solution container.
- [ ] Category Classification accurately predicts request domain.
- [ ] Entity extraction identifies assets and dates.
- [ ] Generative GPT prompt outputs contextual guidance.
- [ ] `Scope: Try-Catch-Finally` pattern guarantees zero unhandled crashes.
- [ ] Dataverse service ledger maintains complete lifecycle tracking.