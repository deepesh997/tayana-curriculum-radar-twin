# Test Plan: Microsoft AI Builder Level 2
## Topic 4: HR Resume Screening & Candidate Shortlisting

---

### 1. Test Strategy & Objectives
Verify that the `HO04_L2 - HR Resume Screening & Shortlisting` flow extracts text from candidate resume PDFs, evaluates candidate fit using Generative AI prompts, parses match scores, commits records to Dataverse, and delivers interview invitations to qualified applicants.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Resume Qualifications | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-401** | High-Fit Candidate Resume | 4 years Power Automate, AI Builder, Dataverse | MatchScore $\ge 75$; Dataverse status = `Shortlisted`; Interview email sent. | Ready |
| **TC-402** | Unqualified Candidate Resume | Junior resume with 0 Power Platform experience | MatchScore $< 50$; Dataverse status = `Archived`; No interview email. | Ready |
| **TC-403** | Multi-Page PDF Format | 3-page comprehensive CV | OCR extracts text across all pages; prompt executes successfully. | Ready |
| **TC-404** | Security Verification | Flow run audit history | Candidate phone numbers and personal text masked in execution history. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Flow triggers upon resume upload in SharePoint.
- [ ] OCR model extracts full text blocks.
- [ ] AI Builder prompt evaluates candidate experience against criteria.
- [ ] Match score triggers correct conditional branch ($\ge 75\%$).
- [ ] Dataverse candidate table stores applicant metadata.