# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 3: Custom Document Processing Solution

---

### 1. Test Strategy & Objectives
Validate that the custom `Contoso PO Extractor` model accurately extracts custom header fields and tabular grids, successfully writes data to Dataverse, and routes low-confidence files into the retraining feed.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Data | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-301** | Standard High-Confidence PO | Clean PO PDF matching training format | Confidence $> 0.85$; Dataverse row inserted with exact PO Number and Total. | Ready |
| **TC-302** | Multi-Line Item Table PO | PO with 5 line items | Table extracted; all 5 lines captured in JSON array. | Ready |
| **TC-303** | Low-Confidence / Skewed PO | Blurry / low-resolution scan | Confidence $< 0.80$; executes **Save to AI Builder feed** step. | Ready |
| **TC-304** | Invalid File Format | Text `.txt` file | Pre-validation flags error; flow handles failure cleanly. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Custom model trained on 5+ PO samples and published.
- [ ] Performance score achieves $\ge 85\%$.
- [ ] Flow triggers upon file arrival in SharePoint.
- [ ] Extracted fields map correctly to Dataverse schema.
- [ ] Low-confidence exceptions route to AI Builder feed.