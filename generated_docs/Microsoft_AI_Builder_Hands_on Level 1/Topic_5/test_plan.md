# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 5: Extract Business Information from Text

---

### 1. Test Strategy & Objectives
Verify that the `HO05 - Contract Business Entity Extractor` flow processes unstructured text payloads, extracts universal entities (`Organization`, `Person`, `DateTime`, `Money`), generates key phrases, and writes records into Dataverse.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Contract Text | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-501** | Full Multi-Entity Agreement | Text containing Organization, Person, Date, and Location | All 4 entity types isolated via Filter array; Dataverse row inserted. | Ready |
| **TC-502** | Multiple Organizations | Text mentioning 3 companies | Filter array extracts primary entity without throwing runtime index error. | Ready |
| **TC-503** | Relative Date Phrasing | *"Agreement effective next Monday"* | DateTime entity extracts normalized date value. | Ready |
| **TC-504** | Security Verification | Flow run audit history | Entity input/output payloads masked with security alert. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Prebuilt entity extraction model identifies standard entity types.
- [ ] Filter array successfully segregates `Organization` and `DateTime`.
- [ ] Key phrases are extracted and combined into summary text.
- [ ] Dataverse row is created with all mapped attributes.
- [ ] Secure inputs/outputs hide contractual terms in execution logs.