# Test Plan: Microsoft AI Builder Level 2
## Topic 9: Enterprise Document Intake & Approval System

---

### 1. Test Strategy & Objectives
Verify that the `HO09_L2 - Enterprise Document Intake & Approval System` flow classifies mixed document uploads, routes files to specialized prebuilt AI models, executes approval gates, renames files systematically, and logs metadata to Dataverse.

---

### 2. Test Matrix

| Test ID | Test Scenario | Uploaded Document Input | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-901** | Invoice Document Upload | PDF containing "Invoice" keywords, Total = $1,800 | Auto-classified as Invoice; Invoice model executed; Moved to `/ArchivedDocs/Invoices/`. | Ready |
| **TC-902** | High-Value Bill Upload | Invoice with Total = $8,500 | Teams approval card delivered to lead; Moved upon approval. | Ready |
| **TC-903** | Point-of-Sale Receipt | Scanned retail gas/meal receipt | Auto-classified as Receipt; Receipt model executed; Moved to `/ArchivedDocs/Receipts/`. | Ready |
| **TC-904** | Security Verification | Flow execution audit history | Banking details, passport numbers, and amounts masked in execution logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Flow triggers upon file arrival in staging dropbox.
- [ ] OCR text analysis accurately classifies document format.
- [ ] Switch control routes to dedicated prebuilt AI models.
- [ ] Standardized file naming expression handles special characters.
- [ ] File is moved to archive destination and deleted from intake.
- [ ] Dataverse catalog maintains complete transaction audit record.