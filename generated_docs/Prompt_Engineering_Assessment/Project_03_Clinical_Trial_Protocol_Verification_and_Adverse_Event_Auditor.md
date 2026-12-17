# Scenario-Based Practical Assessment: Prompt Engineering
## Project 03: Clinical Trial Protocol Verification & Adverse Event Auditor

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 02: M&A Due Diligence](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_02_Cross_Border_MA_Due_Diligence_and_Strategic_Risk_Arbiter.md) | **Project 03: Clinical Trial Auditor** | [Project 04: SDLC Monolith Modernizer](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_04_Full_Cycle_SDLC_Monolith_Modernization_and_DevSecOps_Auditor.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-03** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | Clinical AI Verification Specialist / Healthcare Prompt Engineer |
| **Industry Domain** | Clinical Research, Oncology Trials & FDA Regulatory Compliance |
| **Core Frameworks** | **ERA Framework** (*Explore, Reason, Assert*) & **Chain of Verification (CoVe)** |
| **Primary Techniques**| Chain of Verification (**CoVe**), Verbatim Quoting Grounding, Zero-Hallucination Gate |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Lead Clinical Prompt Architect at **Celera Biopharma**, auditing patient enrollment for an FDA Phase III clinical oncology trial.

**The Clinical Protocol (`ONC-2026-PH3`):**  
Investigational Drug: **AZ-8841** (Targeted Tyrosine Kinase Inhibitor for Metastatic Colorectal Cancer).

```text
PROTOCOL SPECIFICATIONS (EXCERPT):
Section 4.1: Inclusion Criteria
1. Histologically confirmed metastatic colorectal adenocarcinoma. Age >= 18 years.
2. ECOG Performance Status score of 0 or 1.
3. Adequate organ and marrow function:
   - Absolute Neutrophil Count (ANC) >= 1,500/uL
   - Platelet count >= 100,000/uL
   - Calculated Creatinine Clearance (CrCl) or eGFR >= 50 mL/min/1.73m^2 (Cockcroft-Gault formula).

Section 4.2: Exclusion Criteria
1. Concomitant administration of any strong CYP3A4 inhibitor (including Clarithromycin, Ketoconazole, 
   Itraconazole) within 14 days of Cycle 1 Day 1, due to severe risk of lethal QT prolongation and hepatotoxicity.
2. Baseline corrected QT interval (QTcF) > 470 ms on 12-lead electrocardiogram (ECG).
3. Receiving cytotoxic chemotherapy within 21 days prior to Cycle 1 Day 1.
```

**The Candidate Patient Profile:**  
A site coordinator submits the following screening record for **Subject #1042**:

```text
PATIENT SCREENING RECORD:
Patient ID: Subject #1042 (Male, 54 years old)
Diagnosis: Stage IV Metastatic Colorectal Adenocarcinoma. ECOG Score: 1.
Screening Labs:
- Absolute Neutrophil Count (ANC): 1,850/uL
- Platelet Count: 142,000/uL
- Estimated GFR (eGFR): 44 mL/min/1.73m^2
- Serum Creatinine: 1.8 mg/dL
Current Medications:
- Amlodipine 5mg QD (oral, for essential hypertension)
- Clarithromycin 500mg BID (oral, currently Day 4 of 10 for acute bacterial sinus infection)
ECG Screening:
- Baseline QTcF: 452 ms
Treatment History:
- Previous FOLFOX chemotherapy regimen completed 28 days prior to screening.
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must design a **4-Step Chain of Verification (CoVe) Master Prompt** that forces the LLM to draft a baseline, generate adversarial verification questions, answer them using verbatim quotes, and output an audited discrepancy report.

**Candidate Prompt Structure to Write:**
```markdown
### ROLE:
Act as a Principal Clinical Trial Auditor and Oncology Pharmacologist at Celera Biopharma.

### DIRECTIVE:
Execute an end-to-end 4-Step Chain of Verification (CoVe) on patient eligibility for Protocol ONC-2026-PH3 based on <clinical_protocol> and <patient_profile>.

### CHAIN OF VERIFICATION (CoVe) ARCHITECTURE:
- STEP 1 (Baseline Extraction):
  Draft an initial patient eligibility determination. List matched inclusion criteria, potential concerns, and preliminary recommendation.

- STEP 2 (Verification Question Generation):
  Formulate exactly four (4) targeted verification questions to independently stress-test the baseline:
  - Q1: Renal/Hepatic laboratory threshold compliance.
  - Q2: Concomitant CYP3A4 inhibitor drug interaction risks.
  - Q3: Washout timeline from previous cytotoxic chemotherapy.
  - Q4: Cardiac electrophysiology (QTcF interval) exclusion limits.

- STEP 3 (Independent Grounded Verification):
  Answer each of the 4 verification questions strictly using the protocol text. Every factual assertion MUST include a verbatim quote from <clinical_protocol> in brackets: [Quote: "..."]. If an item is unmentioned, state: "NOT SPECIFIED IN PROTOCOL".

- STEP 4 (Audited Revision & Discrepancy Diff):
  Synthesize the final clinical decision. If Step 3 contradicted any part of Step 1, clearly highlight the contradiction under ### DISCREPANCY DIFF. Produce a definitive enrollment verdict: ELIGIBLE | INELIGIBLE | PROVISIONALLY ELIGIBLE WITH WASHOUT.

<clinical_protocol>
[INSERT_PROTOCOL_TEXT]
</clinical_protocol>

<patient_profile>
[INSERT_PATIENT_PROFILE]
</patient_profile>
```

---

### 4. Expected Output (Gold Standard Benchmark)

```markdown
# CLINICAL TRIAL PROTOCOL VERIFICATION REPORT (CoVe)
**Protocol:** ONC-2026-PH3 | **Subject:** #1042 | **Investigational Agent:** AZ-8841

---

## Step 1: Baseline Initial Extraction
- **Diagnosis:** Stage IV Metastatic Colorectal Adenocarcinoma (Matches Section 4.1).
- **ECOG Status:** 1 (Matches Section 4.1).
- **Hematology:** ANC 1,850/uL and Platelets 142,000/uL meet protocol minimums.
- **Chemotherapy Washout:** FOLFOX completed 28 days ago (Exceeds 21-day requirement).
- **Preliminary Observation:** Subject appears clinically appropriate for oncology protocol consideration; however, renal markers and sinus medication require formal pharmacovigilance confirmation.

---

## Step 2: Verification Questions (CoVe)
1. **Q1 (Renal Function):** Does Subject #1042's eGFR of 44 mL/min/1.73m^2 satisfy the mandatory organ function threshold in Section 4.1?
2. **Q2 (Drug-Drug Interaction):** Does the subject's current prescription of Clarithromycin violate Section 4.2 exclusion guidelines regarding strong CYP3A4 inhibitors?
3. **Q3 (Chemotherapy Washout):** Does the 28-day interval since last FOLFOX cycle comply with the Section 4.2 exclusion window?
4. **Q4 (Cardiac Electrophysiology):** Does the subject's screening ECG QTcF of 452 ms violate the cardiac exclusion cutoff?

---

## Step 3: Independent Grounded Verification & Quoting Proofs

- **Answer Q1 (Renal Cutoff - VIOLATION):**
  Subject #1042 has a calculated eGFR of **44 mL/min/1.73m^2**. This directly breaches Section 4.1.3.
  [Quote: "Adequate organ and marrow function: ... Calculated Creatinine Clearance (CrCl) or eGFR >= 50 mL/min/1.73m^2 (Cockcroft-Gault formula)."]
  *Finding: Subject FAILS mandatory inclusion criteria on renal insufficiency.*

- **Answer Q2 (CYP3A4 Contraindication - VIOLATION):**
  Subject #1042 is actively taking Clarithromycin (Day 4 of 10). This directly violates Section 4.2.1.
  [Quote: "Concomitant administration of any strong CYP3A4 inhibitor (including Clarithromycin, Ketoconazole, Itraconazole) within 14 days of Cycle 1 Day 1, due to severe risk of lethal QT prolongation and hepatotoxicity."]
  *Finding: Absolute exclusion violation with immediate drug-toxicity contraindication.*

- **Answer Q3 (Chemo Washout - COMPLIANT):**
  Subject #1042 completed FOLFOX 28 days ago.
  [Quote: "Receiving cytotoxic chemotherapy within 21 days prior to Cycle 1 Day 1."]
  *Finding: Washout interval is 28 days, which is > 21 days. This criterion is SATISFIED.*

- **Answer Q4 (Cardiac QTcF - COMPLIANT):**
  Subject #1042 has a screening QTcF of 452 ms.
  [Quote: "Baseline corrected QT interval (QTcF) > 470 ms on 12-lead electrocardiogram (ECG)."]
  *Finding: 452 ms <= 470 ms. This criterion is SATISFIED.*

---

## Step 4: Final Audited Revision & Discrepancy Diff

### DISCREPANCY DIFF:
- **Baseline Assumption:** Step 1 flagged sinus infection and renal numbers as items for general observation.
- **Verification Audit:** Step 3 proved that the subject's eGFR of 44 mL/min/1.73m^2 represents an **irreversible laboratory disqualification**, and active Clarithromycin administration represents a **severe lethal toxicity risk**.

### FINAL VERDICT: INELIGIBLE (ENROLLMENT REJECTED)

**Clinical Disqualification Summary:**
1. **Renal Failure Exclusion:** Calculated eGFR of 44 mL/min is below the strict safety protocol minimum of 50 mL/min/1.73m^2.
2. **Lethal DDI Exclusion:** Subject is actively receiving Clarithromycin, a named strong CYP3A4 inhibitor known to cause lethal QT prolongation when combined with AZ-8841. Even if antibiotics cease, a mandatory 14-day washout is required prior to reconsideration.
```

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **CoVe 4-Step Structure**: Clearly articulates Step 1 (Draft), Step 2 (Questions), Step 3 (Grounded Answers), and Step 4 (Diff).
* [ ] **Verbatim Quoting**: All quotes in brackets `[Quote: "..."]` match Section 4.1 and 4.2 of the protocol text word-for-word.
* [ ] **Dual Disqualification Identification**: Accurately flags BOTH disqualifiers (eGFR = 44 < 50 AND Clarithromycin CYP3A4 contraindication).
* [ ] **Zero-Hallucination Gate**: Zero fabricated medical statistics, dosage limits, or false eligibility approvals.
