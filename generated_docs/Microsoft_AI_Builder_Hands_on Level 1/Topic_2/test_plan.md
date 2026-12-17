# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 2: Intelligent Invoice Data Extraction

---

### 1. Test Strategy & Objectives
Verify that the `HO02 - Intelligent Invoice Extractor` flow triggers upon PDF arrival in SharePoint, successfully invokes AI Builder Invoice Processing, extracts header and line-item tokens, executes mathematical validation, and writes structured records to SharePoint and Excel.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Data | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-201** | Standard 1-page PDF Invoice | Valid invoice ($1,000 subtotal + $100 tax = $1,100 total) | Math condition passes; SharePoint list item created; Excel table updated. | Ready |
| **TC-202** | Multi-line item PDF Invoice | Invoice with 4 separate line items | All 4 line items inserted into Excel table via Apply to each loop. | Ready |
| **TC-203** | Math Discrepancy Invoice | Invoice with corrupted tax math ($1,000 + $50 = $1,100) | Condition evaluates to False; status set to `Review Required`. | Ready |
| **TC-204** | Corrupted / 0-byte File | Empty `.pdf` file (0 bytes) | Pre-validation flags error; flow handles failure gracefully. | Ready |
| **TC-205** | Security Run Masking | Flow run history audit log inspection | Run history displays *"Content not shown due to security configuration"*. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] SharePoint trigger fires reliably on PDF upload.
- [ ] Prebuilt invoice model extracts `InvoiceID`, `VendorName`, and `Total`.
- [ ] Mathematical validation formula correctly reconciles subtotal, tax, and total.
- [ ] Excel table correctly stores line item rows.
- [ ] Secure inputs/outputs hide financial values from execution logs.