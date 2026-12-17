# Microsoft AI Builder (Level 2) —  Assessment Project 4
## Autonomous HR Resume Screening & Talent Intelligence Shortlisting Engine
*Reference Curriculum: Microsoft AI Builder Level 2 —  Topic 4*

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
HR recruitment teams receive hundreds of applicant resumes for each engineering job posting. Manually reviewing 5-page resumes takes up to 30 recruiter hours per vacancy, introduces unconscious screening bias, and delays outreach to top-tier talent who get hired elsewhere before interviews can be scheduled.

The goal of this project is to build an **Autonomous HR Resume Screening & Talent Intelligence Shortlisting Engine** referencing **AI Builder Level 2 Topic 4**. The system ingests candidate PDF resumes, extracts text using AI Builder Text Recognition (OCR), chains a custom Generative AI Prompt template (GPT) to evaluate skills against standard job requirements, computes a normalized suitability score ($0-100\%$), shortlists qualifying candidates ($\ge 75\%$) into Microsoft Dataverse, and sends automated interview scheduling emails.

### 2. System Components & Architecture
* **Ingestion Layer (SharePoint Online):** Dedicated folder `/HRRecruitment/CandidateResumes/` where candidate PDF resumes are uploaded.
* **Cognitive Extraction & Generative AI Pipeline (AI Builder):**
  * **Step 1 (Text Recognition OCR):** Uses AI Builder *Recognize text in image or document* to extract raw text blocks across multi-page, multi-column resume layouts.
  * **Step 2 (Generative AI Prompt Template):** Executes custom prompt template `Evaluate_Resume_v2` in AI Hub, passing the resume text and job specification. Configured with temperature $0.0$ for deterministic, reproducible scoring.
  * Returns a strict JSON payload containing: `CandidateName`, `YearsOfExperience`, `ExtractedSkills`, `MatchScore` (0 to 100), `Justification`, and `Recommendation`.
* **JSON Parsing & Qualification Gating (Power Automate Cloud Flow):**
  * Parses prompt output using the *Parse JSON* action against a strict schema.
  * Evaluates qualification threshold:
    * If `MatchScore >= 75%`: marks candidate as `Shortlisted` and dispatches a personalized interview invitation email via Outlook with a booking link.
    * If `MatchScore < 75%`: marks candidate as `Archived` and records recruiter feedback.
* **Dataverse Persistence & Team Notifications:**
  * Inserts candidate profile into Dataverse table `cr001_CandidateShortlist`.
  * Posts an alert card in Microsoft Teams `#Recruitment-Alerts` highlighting top candidate skills, years of experience, and recruiter rationale.
  * Archives the resume to `/HRRecruitment/Processed/` with appended candidate name.
  * Enforces Secure Inputs/Outputs to ensure applicant personal data complies with privacy standards.

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Assessment Start Date** | **Thursday, October 8, 2026** |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Safety Gates required) |
| **Submission Format** | Exported Power Platform solution package (`.zip`), AI Builder model IDs, evaluation dataset, Dataverse schemas, test run history URLs, and step-by-step Runbook |


### 1. What Gets Assessed for this Project
* **Core Cognitive Evaluation Focus:** Candidate resume PDF ingestion; Text Recognition OCR; custom Generative AI Prompt template (GPT) execution; JSON schema parsing for Candidate Name, Years of Experience, Skills, and Match Score (0-100%); qualification threshold gating (>= 75%); Dataverse Candidate Shortlist persistence; interview invitation dispatch (FR-AIB-401 to FR-AIB-408).
* **Mandatory Evidence to Submit:**
  * Exported Power Platform solution package (`.zip`) and AI Hub prompt template definition.
  * Sample candidate resume dataset (qualified match, borderline candidate, unqualified CV).
  * Flow run logs demonstrating deterministic JSON extraction (temperature 0), candidate qualification gating, and Teams recruiter alerts.
  * Dataverse `cr001_CandidateShortlist` records with match scores, recruiter rationales, and interview invitation logs.

### 📦 Mandatory Submission Package Specifications

Every candidate must prepare, bundle, and submit the following three mandatory deliverables prior to their scheduled assessment review with **Deepesh Jain**:

```
========================================================================================
                          CANDIDATE SUBMISSION DELIVERABLES
========================================================================================
  [1] SOLUTION ZIP PACKAGE (.zip)        -->  Complete deployable solution & assets
  [2] SUPPORTING DOCUMENTATION (.pdf/.md) -->  Schemas, test matrix & deployment runbook
  [3] RECORDED PROJECT VIDEO (.mp4/link)  -->  5 to 10 min narrated live execution proof
========================================================================================
```

#### 1. Solution ZIP Package (`.zip`)
* **Exported Solution Package:** Unmanaged Power Platform Solution `.zip` containing cloud flows, Dataverse table customizations, connection references, and published AI Builder model component references.
* **AI Model Artifacts & Prompt Templates:** Documented Model IDs, training schema definitions, and published Generative AI prompt template definitions (JSON/YAML).

#### 2. Supporting Documentation
* **Dataverse Schema & Entity Dictionary:** Complete schema of custom tables (e.g., `cr001_APLedger`, `cr001_ContractRegistry`, `cr001_SupportTickets`, `cr001_CandidateShortlist`, `cr001_DocumentGatewayLedger`) including column types and relationships.
* **AI Training & Evaluation Datasets:** Separate sets of training documents and unseen evaluation documents with ground-truth labels and measured accuracy/confidence metrics.
* **Test Execution Matrix:** Verification sheet detailing TC-001 through TC-004 with test descriptions, preconditions, expected outcomes, actual outcomes, and live flow run URLs.
* **Second-Maker Deployment Runbook:** Step-by-step instructions for importing the solution into a fresh sandbox, rebinding AI models, and verifying end-to-end execution.

#### 3. Recorded Project Walkthrough Video
* **Duration & Format:** **5 to 10 minutes**, 1080p video recording (MP4 file or unlisted Loom / SharePoint video link) with clear English voiceover narration.
* **Required Video Demonstration Flow:**
  1. **Architecture & Model Overview (1–2 min):** Overview of AI model design, tagging schema, confidence threshold configuration (>= 0.85), and trigger mechanisms.
  2. **Live Cognitive Extraction (2–3 min):** Live execution on high-confidence data showing AI extraction, mathematical verification, and Dataverse ledger persistence.
  3. **Confidence Gating & Human Approval (2–3 min):** Live test of low-confidence (< 0.85) or high-risk inputs demonstrating the Teams Adaptive Card approval and human-in-the-loop review flow.
  4. **Error Handling & Privacy Proof (1–2 min):** Demonstration of Scope Try/Catch error alerting and verification that Secure Inputs/Outputs are enabled to protect PII and commercial data.
* **Submission Rule:** Video must show actual screen recordings of the live Power Platform environment with active browser URL bars visible to verify authenticity.

---

### 2. How the Assessment Is Conducted
1. **Artifact Package Submission:** Learner uploads exported solution (`.zip`), AI Builder model configurations, training/evaluation datasets, Dataverse solution components, and run logs.
2. **Live Functional Demonstration:** 15-minute live demonstration before **Deepesh Jain** executing:
   * End-to-end cognitive extraction on clean, high-confidence data.
   * Low-confidence ($< 0.85$) or boundary exception handling triggering the Human-in-the-Loop review card.
   * Multi-point mathematical / business rule validation against Dataverse relational tables.
3. **Model Evaluation & Quality Audit:** Reviewer audits model accuracy metrics (Precision, Recall, F1 score, or Document Processing confidence distributions) on an unseen evaluation dataset.
4. **Code Inspection & Oral Defense:** Candidate explains WDL expressions, AI Builder prompt templates, confidence filtering logic, secure inputs/outputs, and diagnoses a simulated failure.
5. **Handover & Second-Maker Verification:** Reviewer validates that another engineer can import the solution package, re-bind environment variables to target AI models, and achieve working execution within 15 minutes.
6. **Official Scoring & Feedback Sign-Off:** Reviewer records rubric points across all six dimensions, notes any corrective action items, and signs off on final project status.

### 3. Who Reviews It
* **Primary Reviewer:** **Deepesh Jain** (Course Lead / Lead Evaluator)
  * Responsible for evaluating live demonstration, verifying AI model performance and training sets, auditing Dataverse schema integrity, and scoring rubric criteria.

### 4. How It Is Scored (Official 100-Point Rubric)

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Core functional requirements (FR-AIB-001 to FR-AIB-008) and user stories operate without failure; AI models extract metadata accurately; routing and ledger updates are verified. |
| **Data, AI & Integration Architecture** | **15** | AI model design, training/evaluation data separation, Dataverse relational schema design, confidence score thresholds ($\ge 0.85$), and prompt templates are production-grade. |
| **Reliability & Safety** | **20** | Scope Try/Catch/Finally error handling, confidence gating to prevent AI hallucination, secure inputs/outputs enabled on PII/financial data, and duplicate detection. |
| **Test Evidence & Traceability** | **15** | Separate evaluation dataset metrics, inspectable run-history logs for high/low confidence cases, and complete test matrix matching requirements. |
| **Documentation & Handover** | **10** | Runbook, model training cards, environment variable documentation, and clean second-maker importability. |
| **Explanation & Troubleshooting** | **5** | Candidate demonstrates deep technical understanding during oral defense and accurately diagnoses an edge-case extraction failure. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)

| Gate # | Quality Gate Name | Strict Failure Condition |
| :---: | :--- | :--- |
| **Gate 1** | **Bypassed Approvals / Review Gates** | Automatically approving high-risk transactions or committing low-confidence AI extractions ($< 0.85$) directly to production ledgers without human review. |
| **Gate 2** | **Exposed Credentials & Secrets** | Hardcoding plaintext passwords, API client secrets, or private tokens inside action bodies, variables, or expressions. |
| **Gate 3** | **Unhandled Flow Crashes** | Flows failing abruptly without Scope Try/Catch recovery alerts, leaving orphaned transactions in limbo. |
| **Gate 4** | **Fabricated Execution Proof** | Submitting static mockups or fabricated run tables without verifiable live execution run histories in the Power Platform admin portal. |



---

## Project Requirements Specification

*(Reference: Microsoft AI Builder Level 2 —  Topic 4)*

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Autonomous HR Resume Screening & Talent Intelligence Shortlisting Engine |
| **Course** | Microsoft AI Builder Hands-on for Power Automate —  Level 2 |
| **Target Audience** | HR Automation Specialist / Power Platform Developer / AI Solution Architect |
| **Version** | 2.0 (Assessment Specification) |
| **Status** | Approved for Learner Assessment |
| **Reviewer** | Deepesh Jain |
| **Assessment Start Date** | October 8, 2026 |

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an enterprise HR talent pipeline automation solution that ingests candidate resumes/CVs (PDF format) uploaded to SharePoint Online, extracts unstructured credentials using AI Builder Text Recognition (OCR), chains a custom Generative AI Prompt template (GPT) to evaluate candidate skills and experience against target job requirements, generates a normalized suitability match score ($0\%$ to $100\%$), commits candidate profiles to Microsoft Dataverse, and automatically triggers interview invitations for candidates meeting the shortlist threshold ($\ge 75\%$).

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint document library `/HRRecruitment/CandidateResumes/`.
  * AI Builder OCR: *Recognize text in image or document*.
  * Chaining Generative AI: AI Builder *Run a prompt* using custom prompt template *Evaluate Candidate Resume Against Job Specification*.
  * Parsing structured JSON response from prompt: Candidate Name, Years of Relevant Experience, Key Technical Skills, Match Score (0-100), and Recruiter Evaluation Summary.
  * Conditional qualification gating: Match Score $\ge 75\%$ flags candidate as `Shortlisted`; $< 75\%$ flags as `Archived`.
  * Storing profile data in Dataverse table `cr001_CandidateShortlist`.
  * Dispatching personalized interview invitation email via Outlook to shortlisted candidates.
  * Archiving non-matching resumes with feedback notes.
* **Out of Scope:**
  * Video facial analysis or psychometric scoring.

### 3. Target Audience Requirements (Pre-requisites)
* Power Platform Developer environment with Dataverse.
* AI Builder Generative AI prompt template created and published in AI Hub.
* SharePoint document library `/HRRecruitment/CandidateResumes/`.
* Sample resume dataset: strong matches (Power Platform, Dataverse, Flow, SQL), borderline candidates, and unqualified candidates.

### 4. AI Model Architecture & Prompt Template
* **Model 1:** AI Builder Text Recognition (OCR).
* **Model 2:** AI Builder Generative Prompt Template (`Evaluate_Resume_v2`).
* **Prompt Template Specification:**
  ```text
  You are an expert HR Talent Acquisition Specialist evaluating a candidate for the position: Senior Power Platform Automation Engineer.
  
  Job Requirements:
  - Minimum 3 years experience with Power Automate, SharePoint Online, and Microsoft Dataverse.
  - Demonstrated hands-on expertise with AI Builder, Expressions, and API integrations.
  - Experience in enterprise ALM and error handling.
  
  Candidate Resume Content:
  {{ResumeText}}
  
  Evaluate the resume objectively. Return a valid JSON object strictly matching this schema:
  {
    "CandidateName": "string",
    "YearsOfExperience": number,
    "ExtractedSkills": ["string"],
    "MatchScore": number (0 to 100),
    "Justification": "string (max 150 words)",
    "Recommendation": "Shortlist" | "Archive"
  }
  ```

### 5. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-AIB-401** | Rapid Candidate Screening | Corporate job postings receive hundreds of applicant CVs; manual screening creates multi-week hiring bottlenecks. | Critical |
| **BRD-AIB-402** | Objective Merit-Based Evaluation | Candidates must be evaluated strictly against standard technical competencies without unconscious demographic bias. | High |
| **BRD-AIB-403** | Accelerated Talent Acquisition | Qualified candidates ($\ge 75\%$ match) must be advanced to scheduling within hours before competitors secure them. | High |
| **BRD-AIB-404** | Structured Talent Repository | All applicant skills, scores, and recruiter rationales must be indexed in Dataverse for talent pool re-engagement. | High |

### 6. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-AIB-401** | Multi-Page Resume Parsing | Accurately extracts full text across complex multi-column and graphical CV designs. | High |
| **PRD-AIB-402** | Generative Suitability Grading | Delivers a standardized 0-100% suitability score accompanied by a professional justification paragraph. | High |
| **PRD-AIB-403** | Automated Interview Dispatch | Immediately sends interview scheduling links to qualifying candidates. | High |
| **PRD-AIB-404** | Candidate Anonymization Support | Capable of evaluating technical skills independently of personal demographic identifiers. | High |

### 7. Software Requirements Specification (SRS)

#### 7.1 Functional Requirements
* **FR-AIB-401 (Intake Trigger):** Trigger upon resume upload to SharePoint `/HRRecruitment/CandidateResumes/`.
* **FR-AIB-402 (OCR Text Extraction):** Invoke AI Builder *Recognize text in image or document* to extract text buffer.
* **FR-AIB-403 (Generative AI Prompt):** Invoke AI Builder *Run a prompt* passing extracted text to `Evaluate_Resume_v2`.
* **FR-AIB-404 (JSON Parsing):** Execute *Parse JSON* on the AI Builder response matching the defined output schema.
* **FR-AIB-405 (Shortlist Gating):** If `MatchScore >= 75`:
  * Set CandidateStatus to `Shortlisted`.
  * Send interview scheduling email via Office 365 Outlook.
  * Else set CandidateStatus to `Archived`.
* **FR-AIB-406 (Dataverse Record Creation):** Insert row into Dataverse table `cr001_CandidateShortlist`.
* **FR-AIB-407 (Recruiter Alert):** Post summary notification to Teams channel `#Recruitment-Alerts` highlighting top candidate profiles.
* **FR-AIB-408 (File Archival):** Move resume file to `/HRRecruitment/Processed/` with appended Candidate Name.

#### 7.2 Non-Functional Requirements
* **NFR-AIB-401 (Reliability):** Parse JSON action must include schema validation; malformed LLM outputs must trigger automated retry with temperature 0.
* **NFR-AIB-402 (Privacy):** Candidate resume files and extracted PII must comply with GDPR/data privacy policies (Secure Inputs/Outputs enabled).
* **NFR-AIB-403 (Consistency):** Prompt temperature must be set to $0.0$ to ensure deterministic, reproducible match scoring across identical inputs.

### 8. Technical Architecture & Data Schema

#### Dataverse Table: `cr001_CandidateShortlist`
* `cr001_CandidateShortlistId` (GUID, Primary Key)
* `cr001_CandidateName` (Text 150, Required)
* `cr001_CandidateEmail` (Text 150)
* `cr001_YearsOfExperience` (Decimal)
* `cr001_KeySkills` (Multiple Lines of Text)
* `cr001_MatchScore` (Integer, 0 to 100, Required)
* `cr001_RecruiterJustification` (Multiple Lines of Text)
* `cr001_Recommendation` (Choice: Shortlist, Archive, Manual Review)
* `cr001_InterviewStatus` (Choice: Invitation Sent, Interview Scheduled, Declined)
* `cr001_ResumeStorageUrl` (URL)

---