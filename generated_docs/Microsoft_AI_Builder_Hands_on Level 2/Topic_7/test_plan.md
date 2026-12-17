# Test Plan: Microsoft AI Builder Level 2
## Topic 7: Warehouse Inventory Verification System

---

### 1. Test Strategy & Objectives
Verify that the `HO07_L2 - Warehouse Inventory Verification System` flow detects objects from shelf photographs, counts units via expressions, compares detected counts against Dataverse expected stock levels, and posts Teams discrepancy alerts.

---

### 2. Test Matrix

| Test ID | Test Scenario | Uploaded Image Input | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-701** | Inventory Shortage Photo | Photo with 8 pallets (Expected = 10) | Variance = -2; Discrepancy logged; Teams alert posted. | Ready |
| **TC-702** | Perfect Stock Match | Photo with 10 pallets (Expected = 10) | Variance = 0; Condition evaluates False; Status = `Audit Passed`. | Ready |
| **TC-703** | Inventory Overage Photo | Photo with 12 pallets (Expected = 10) | Variance = +2; Discrepancy logged; Teams alert posted. | Ready |
| **TC-704** | Security Log Inspection | Execution audit history | Photos and coordinate bounding boxes masked in run history logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Flow triggers upon photo upload in SharePoint.
- [ ] Object detection model detects pallets with high confidence.
- [ ] Filter array isolates target tags and `length()` calculates count.
- [ ] Dataverse lookup retrieves expected stock numbers accurately.
- [ ] Discrepancy card delivers rich alert to Teams supervisors.