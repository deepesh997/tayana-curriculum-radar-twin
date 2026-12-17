# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 10: Mini Capstone – Intelligent Business Automation Solution

---

### 1. Test Strategy & Objectives
Verify the end-to-end operation of the `HO10 - Enterprise Cognitive Orchestrator` across multi-format email ingestion, category classification, multi-model branching (Invoices vs. GPT Prompts), Try-Catch exception handling, Teams approvals, and Dataverse queue logging.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Data Payload | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-1001** | Standard Invoice ($1,200) | Email + Clean PDF Invoice | Branch A executed; auto-validated; Dataverse queue status = `Validated`. | Ready |
| **TC-1002** | High-Value Invoice ($18,000) | Email + Clean PDF Invoice | Branch A executed; Teams approval card sent; status = `Approved`. | Ready |
| **TC-1003** | Customer Inquiry Text | Email body: *"How do I reset my password?"* | Branch B executed; GPT prompt generates response; status = `Drafted`. | Ready |
| **TC-1004** | Corrupted Input / Error | Email + Corrupted 0-byte PDF | `Scope: Try` fails; `Scope: Catch` executes; status = `Failed`; Teams alert sent. | Ready |
| **TC-1005** | Security Verification | Execution run history audit | All AI inputs/outputs masked; zero PII leakage in execution logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Multi-model orchestrator executes within a solution container.
- [ ] Category classification accurately determines email intent.
- [ ] Invoice Processing extracts and reconciles totals.
- [ ] GPT Prompt generates contextual responses for inquiries.
- [ ] `Scope: Try-Catch-Finally` pattern prevents unhandled flow crashes.
- [ ] Dataverse queue maintains complete state tracking for all transactions.