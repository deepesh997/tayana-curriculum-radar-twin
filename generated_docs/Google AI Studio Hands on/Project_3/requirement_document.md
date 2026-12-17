# 📋 Project 3: Resume Screener (Score + Reasons) (FitCheck)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A web app where a recruiter pastes or uploads a job description and one or more resumes. Gemini compares each resume with the job, gives a match score out of 100, lists matched and missing skills, and explains the score in plain words.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | JD & Multi-Resume Input | Must Have | Job description textarea + area for up to 5 resumes (paste text or upload `.pdf`/`.txt`) shown as removable chips. |
| **REQ-02** | Rubric Scoring & Ranking | Must Have | Scores each resume 0–100 (Skills 50, Experience 30, Education 20) with colour-coded badges (green 75+, amber 50–74, red <50). |
| **REQ-03** | Detail View & Evidence | Must Have | Clicking a row opens matched skills, missing skills, experience fit, and evidence-backed reasons. |
| **REQ-04** | Validation & Empty States | Must Have | Empty JD or zero resumes shows friendly error without calling Gemini; per-resume loading state. |
| **REQ-05** | Editable Weight Sliders | Nice to Have | Three sliders (Skills, Experience, Education) summing to 100 that dynamically update the scoring prompt. |
| **REQ-06** | CSV Export | Nice to Have | `"Download CSV"` exports rank, candidate name, score, verdict, matched skills, and missing skills. |
| **REQ-07** | UI Polish & Samples | Nice to Have | Hero tagline, sample JD/resume fill buttons, and screening progress bar. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Use fake or consented sample resumes only—never upload real candidates' private data.
* Parse JSON safely per resume with 1 automatic retry before showing a per-resume error.
