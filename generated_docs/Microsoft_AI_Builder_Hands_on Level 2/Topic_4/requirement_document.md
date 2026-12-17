# Requirement Document: Microsoft AI Builder Level 2
## Topic 4: HR Resume Screening & Candidate Shortlisting

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - HR Resume Screening & Candidate Shortlisting |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **HR Recruitment & Talent Pipeline Automation Solution** that ingests candidate resumes/CVs (PDF format) uploaded to SharePoint Online, extracts textual credentials using **AI Builder Document Processing** and **Text Recognition (OCR)**, evaluates candidate experience against target job requirements using the **Run a prompt** (Generative AI GPT) action, generates a numerical suitability match score ($0\%$ to $100\%$), stores shortlisted candidates in Microsoft Dataverse, and dispatches automated interview invitation emails or recruiter notifications.

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint document library `/HRRecruitment/CandidateResumes/`.
  * Extracting unstructured resume text using AI Builder **Recognize text in image or document** (OCR).
  * Chaining Generative AI: AI Builder **Run a prompt** executing custom prompt template *Evaluate Candidate Resume Against Job Specification*.
  * Parsing prompt output for: Candidate Name, Years of Experience, Key Technical Skills, Match Score (Percentage), and Recruiter Justification.
  * Conditional branching: Candidates with Match Score $\ge 75\%$ are flagged as `Shortlisted`; $< 75\%$ are flagged as `Archived`.
  * Writing structured candidate profile to Dataverse table `cr001_CandidateShortlist`.
  * Dispatching automated interview invitation email to shortlisted candidates.
* **Out of Scope:**
  * Video interview facial expression assessment.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* Prebuilt OCR model or Unstructured Document model enabled.
* AI Builder Generative Prompt template created in AI Hub.
* Sample candidate resume PDF files.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-401** | Rapid Candidate Screening | Corporate job postings receive hundreds of applicants. Manual resume screening takes 30+ recruiter hours per vacancy. | Critical |
| **BRD-402** | Objective Criteria Matching | Candidates must be evaluated against standard required skills (e.g., Power Platform, Dataverse, SQL) without unconscious bias. | High |
| **BRD-403** | Automated Shortlist Pipeline | Top-tier candidates ($\ge 75\%$ match) must be advanced immediately to schedule screening interviews. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-401** | Multi-Page Resume Text Parsing | Extracts text lines and blocks across multi-page PDF candidate resumes. | High |
| **PRD-402** | Generative Fit Scoring | GPT prompt outputs structured JSON containing match score percentage and technical summary. | High |
| **PRD-403** | Recruiter Notification | Sends instant summary card to hiring managers with direct candidate resume links. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-401:** Trigger: SharePoint *When a file is created (properties only)* in `/HRRecruitment/CandidateResumes/`.
* **FR-402:** Action: AI Builder *Recognize text in image or document* extracts raw resume text.
* **FR-403:** Action: AI Builder *Run a prompt* evaluates extracted text against job description criteria.
* **FR-404:** Action: Parse JSON on prompt output.
* **FR-405:** Condition: If `MatchScore >= 75`:
  * Add Dataverse row with `CandidateStatus = 'Shortlisted'` $ightarrow$ Send interview email to candidate.
  * Else: Add Dataverse row with `CandidateStatus = 'Archived'`.

#### 6.2 Non-Functional Requirements
* **NFR-401 (Evaluation Latency):** Resume OCR and GPT prompt evaluation must complete in $< 15$ seconds per applicant.
* **NFR-402 (Candidate Privacy):** Resume text and contact numbers must have Secure Outputs enabled.