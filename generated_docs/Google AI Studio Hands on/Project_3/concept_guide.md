# 📘 Project 3: Resume Screener (Score + Reasons) (FitCheck)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A web app where a recruiter pastes or uploads a job description and one or more resumes. Gemini compares each resume with the job, gives a match score out of 100, lists matched and missing skills, and explains the score in plain words.

**Estimated Time:** 45 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Two-Document Comparison:** Comparing a job description against up to 5 resumes (pasted text, `.pdf`, or `.txt`) in a single workflow.
* **Fixed Rubric Scoring (50 / 30 / 20):** Enforcing explicit point weights (Skills 50, Experience 30, Education 20) so scores are consistent and explainable.
* **Ranked JSON Table & Detail Cards:** Returning structured JSON (`score`, `verdict`, `matchedSkills[]`, `missingSkills[]`, `reasons[]`) to sort candidates automatically.
* **Fairness & Privacy Guardrails:** Instructing Gemini to ignore name, gender, age, photo, marital status, and nationality, and never fabricate skills.

```mermaid
flowchart LR
    Inputs["Job Description +<br>Up to 5 Resumes"] --> Gemini["Gemini Flash<br>(Rubric + Fairness Prompt)"]
    Gemini -- "JSON per Resume" --> Table["Ranked Table<br>(Green 75+ / Amber 50-74 / Red <50)"]
    Table --> Detail["Detail Card<br>(Matched / Missing Skills + Reasons)"]
    Table --> Weights["Editable Weight Sliders"] & CSV["Download CSV"]
```
