# Test Plan: Microsoft AI Builder Level 2
## Topic 1: Intelligent Accounts Payable Automation

---

### 1. Test Strategy & Objectives
Verify the operational integrity of the `HO01_L2 - Intelligent Accounts Payable Automation` flow across SharePoint ingestion, AI extraction, Dataverse vendor verification, mathematical integrity, Straight-Through Processing ($\le $5,000), and Teams Adaptive Card approvals ($> $5,000$).

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Data Payload | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-101** | Low-Value Standard Invoice | Clean PDF, Total = $1,500, Active Vendor | Evaluates True; Auto-approved without human touch; Dataverse row created; Line items in Excel. | Ready |
| **TC-102** | High-Value Registered Invoice | Clean PDF, Total = $14,000, Active Vendor | Evaluates False; Teams Adaptive Card delivered; Manager approves; Logged as `Manager-Approved`. | Ready |
| **TC-103** | Unregistered Supplier | Total = $800, Vendor = "Unknown LLC" | Dataverse vendor query returns 0 rows; Route to Teams approval with alert flag. | Ready |
| **TC-104** | Corrupted Subtotal Math | Subtotal: $1,000 + Tax: $50 != Total: $1,200 | Math validation fails; forced to manager review. | Ready |
| **TC-105** | Security Run Masking | Flow run history audit log | Inputs and outputs masked with *"Content not shown due to security configuration"*. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] SharePoint trigger fires reliably on PDF upload.
- [ ] AI Builder prebuilt invoice model extracts header fields and line items.
- [ ] Dataverse vendor master lookup filters active vendors correctly.
- [ ] Straight-Through Processing succeeds in $< 12$ seconds for low-value bills.
- [ ] Teams Adaptive Card pauses flow and collects manager input.
- [ ] Excel table stores all individual line items.