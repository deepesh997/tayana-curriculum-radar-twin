# Test Plan: Microsoft AI Builder Level 2
## Topic 2: AI-Based Contract Management System

---

### 1. Test Strategy & Objectives
Verify that the `HO02_L2 - AI-Based Contract Management System` flow detects incoming contracts, extracts standard entities, verifies mandatory compliance clauses, routes high-value agreements to legal counsel, and logs records to Dataverse.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Contract Text | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-201** | High-Value Compliant Contract | Contains confidentiality + indemnity, Value = $75,000 | Variable = Compliant; Triggers legal approval; Dataverse row created. | Ready |
| **TC-202** | Standard Low-Value Contract | Contains clauses, Value = $15,000 | Fast-tracks without legal approval card; Logged as Approved. | Ready |
| **TC-203** | Missing Mandatory Clause | Agreement missing indemnity section | Variable set to `Missing Required Clauses`; flagged in Dataverse. | Ready |
| **TC-204** | Security Verification | Execution run audit log | Contract terms and counterparty details masked in execution history. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Flow triggers upon file arrival in SharePoint legal library.
- [ ] Prebuilt entity extraction model identifies counterparty and dates.
- [ ] Key phrase generator checks mandatory compliance clauses.
- [ ] Contracts exceeding $50,000 trigger approval workflow.
- [ ] Dataverse contract registry records all metadata.
- [ ] File is relocated to executed archive folder.