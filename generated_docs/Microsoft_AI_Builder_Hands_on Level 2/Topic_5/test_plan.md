# Test Plan: Microsoft AI Builder Level 2
## Topic 5: AI-Driven Purchase Order Processing

---

### 1. Test Strategy & Objectives
Verify that the `HO05_L2 - AI-Driven Purchase Order Processing` flow parses proprietary supplier POs, extracts dynamic line-item tables, verifies supplier status in Dataverse, and routes high-value orders to directors.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input PO Document | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-501** | Standard Low-Value PO | Total = $4,200, Active Vendor, Clean PDF | Auto-approved; Dataverse row inserted; 3 line items written to Excel. | Ready |
| **TC-502** | High-Value PO | Total = $24,500, Active Vendor | Teams approval card dispatched to director; status = `Director-Approved`. | Ready |
| **TC-503** | Suspended Vendor PO | Total = $2,000, Vendor = "Inactive Corp" | Vendor check fails; flow diverts to director review with warning. | Ready |
| **TC-504** | Security Log Inspection | Execution run audit history | Line item pricing and supplier banking masked in run history logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Flow triggers upon PO upload in SharePoint.
- [ ] Custom document processing model extracts headers and table lines.
- [ ] Dataverse vendor check filters inactive suppliers.
- [ ] Teams Adaptive Card collects director authorization for orders $> $10,000.
- [ ] Excel table stores complete line items.