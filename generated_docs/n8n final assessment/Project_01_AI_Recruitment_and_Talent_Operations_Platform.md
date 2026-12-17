# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 01: AI Recruitment & Talent Operations Platform
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | **Project 01: AI Recruitment Platform** | [Project 02: Sales Intelligence](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_02_Autonomous_Sales_Intelligence_and_Lead_Conversion.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 01: AI Recruitment & Talent Operations Platform |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-01** |
| **Difficulty Level** | Very Hard (Enterprise Autonomous System) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Setup Fee (₹1,50,000–₹3,000,000) + Monthly SaaS/Support Retainer |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

Candidates must configure and connect the following tools upfront to complete this assessment:

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, Code nodes, AI Agent & PostgreSQL nodes
 [2] RELATIONAL DB     : PostgreSQL (Docker, Supabase, Neon, or Railway)
 [3] AI / LLM ENGINE   : OpenAI API (gpt-4o / gpt-4o-mini) or Anthropic Claude (Structured Outputs)
 [4] DOCUMENT PARSER   : n8n "Extract from File" (PDF/DOCX) or pdf-parse
 [5] CALENDAR ENGINE   : Google Calendar API (OAuth2) or Outlook Calendar API
 [6] NOTIFICATIONS     : Gmail / SMTP / SendGrid (HTML Emails) & WhatsApp Business API / Twilio
 [7] HUMAN APPROVAL    : n8n Form Trigger / Webhook Approval Callback Node
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Recruitment agencies and corporate HR departments spend over 65% of their working hours manually downloading resumes from job portals, keying candidate information into applicant tracking systems (ATS), screening qualifications, sending rejection emails, and coordinating interview calendars across timezones. Critical breakdowns occur:
1. **Candidate Duplicate Leakage:** Candidates apply repeatedly across different job boards using variations of their names or emails, causing duplicate ATS records and redundant recruiter outreach.
2. **Opaque Resume Screening:** Keyword filters discard non-traditional candidates or hallucinate qualifications without providing explainable evidence.
3. **Calendar Conflicts & Timezone Errors:** Booking interviews manually leads to double-booked interviewers and timezone mixups (especially converting to Indian Standard Time - IST).
4. **Unregulated Rejections:** Sending automated rejection notices without human oversight creates severe brand and compliance liabilities.

#### 2.2 The Automation Solution
Candidates must build an end-to-end **AI Recruitment & Talent Operations Platform** in n8n that manages the entire candidate lifecycle:
* Ingests candidate job applications via webhook or ATS trigger.
* Parses unstructured PDF/DOCX resumes into validated JSON schemas using LLM structured outputs.
* Executes semantic skills matching against official Job Descriptions (JDs) with explainable reasoning.
* Detects duplicate candidates in PostgreSQL using exact email match and fuzzy name matching.
* Enforces a mandatory **Human-in-the-Loop (HITL) Recruiter Approval Gate** prior to rejection or interview dispatch.
* Automatically schedules 30-minute interview slots in Google Calendar, normalizing time to IST and preventing double-booking.
* Sends automated confirmation emails with calendar invitations and WhatsApp reminders.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Job Application Webhook POST /v1/recruitment/apply] -->|Binary Resume + JSON| B[Phase 1: Binary PDF/DOCX Text Extraction]
    B -->|Raw Text Stream| C[Phase 2: LLM Structured Resume Parser]
    
    C -->|Validated Candidate JSON| D[Phase 3: PostgreSQL Duplicate Candidate Check]
    D -->|Existing Candidate Detected| E[Update ATS Record & Link Secondary Application]
    D -->|New Unique Candidate| F[Phase 4: AI Skills Matching & Explainable Scoring Engine]
    
    F -->|Match Score Calculated 0-100| G{Evaluation Score Threshold}
    
    G -->|Score >= 75: High Fit| H[Phase 5: Automated Google Calendar Slot Check in IST]
    G -->|Score < 75: Low Fit| I[Phase 6: Route to Recruiter Review Queue HITL]
    
    H -->|Available Slot Located| J[Phase 7: Human Approval Gate: Recruiter Confirms Interview]
    J -->|Approved| K[Create Google Calendar Event & Dispatch Candidate Email + WhatsApp]
    J -->|Rejected by Recruiter| L[Phase 8: Human-Approved Friendly Rejection Email]
    
    I -->|Recruiter Overrides to Approve| H
    I -->|Recruiter Confirms Rejection| L
    
    K --> M[Phase 9: Persist Audit Record & Interview Log in PostgreSQL]
```

---

### 4. Database Schema Specification (`schema.sql`)

Candidates must execute this PostgreSQL schema and connect n8n to it:

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Candidates Master Table
CREATE TABLE candidates (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    phone_e164 VARCHAR(50),
    current_title VARCHAR(255),
    total_experience_years NUMERIC(4, 1),
    linkedin_url VARCHAR(500),
    resume_file_name VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. Job Requisitions Table
CREATE TABLE job_requisitions (
    job_id VARCHAR(50) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    department VARCHAR(100) NOT NULL,
    required_skills JSONB NOT NULL,
    min_experience_years INT NOT NULL,
    interviewer_email VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);

-- 3. Applications & AI Evaluations Table
CREATE TABLE applications (
    application_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    candidate_id UUID REFERENCES candidates(id),
    job_id VARCHAR(50) REFERENCES job_requisitions(job_id),
    match_score INT NOT NULL,
    skills_found JSONB NOT NULL,
    skills_missing JSONB NOT NULL,
    recommendation_rationale TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'PENDING_REVIEW', -- PENDING_REVIEW, APPROVED, REJECTED, SCHEDULED
    recruiter_notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Scheduled Interviews Table
CREATE TABLE interviews (
    interview_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    application_id UUID REFERENCES applications(application_id),
    scheduled_start_ist TIMESTAMP WITH TIME ZONE NOT NULL,
    scheduled_end_ist TIMESTAMP WITH TIME ZONE NOT NULL,
    google_calendar_event_id VARCHAR(255) UNIQUE,
    meet_link VARCHAR(500),
    reminder_sent BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1 & 2: Resume Ingestion & LLM Structured Parsing
* **Trigger:** Webhook POST `/v1/recruitment/apply` taking multipart form-data (Candidate Name, Email, Job ID, Resume binary).
* **PDF Extraction:** Use n8n `Extract from File` to extract plain text from resume binary.
* **LLM Node (Structured Outputs):**
  * Pass raw resume text to OpenAI `gpt-4o-mini` with strict JSON schema:
    ```json
    {
      "fullName": "string",
      "email": "string",
      "phone": "string",
      "totalExperienceYears": 5.5,
      "primarySkills": ["string"],
      "education": [{"degree": "string", "institution": "string", "graduationYear": 2021}],
      "workHistory": [{"company": "string", "role": "string", "duration": "string"}]
    }
    ```

#### Phase 3: PostgreSQL Deduplication Engine
* **Database Check:**
  * Query `candidates` table matching on `email` OR telephone.
  * If candidate exists: Retrieve `candidate_id` and check if an active application exists for the same `job_id`. If so, log `DUPLICATE_APPLICATION_SUPPRESSED` and update timestamp.
  * If new candidate: Insert into `candidates` table and return generated UUID.

#### Phase 4: Skills Matching & Explainable Scoring
* **Evaluation Code / LLM Node:**
  * Fetch required skills from `job_requisitions`.
  * Calculate semantic overlap. Prompt model to produce:
    1. `matchScore`: Integer between 0 and 100.
    2. `skillsFound`: Array of verified skills from resume.
    3. `skillsMissing`: Array of required JD skills not substantiated.
    4. `recommendationRationale`: Detailed 2–3 sentence factual justification.

#### Phase 5: Google Calendar Slot Check (IST Normalization)
* **Timezone Math:**
  * Query interviewer's Google Calendar API for free/busy intervals across the next 3 business days.
  * Target interview duration: 30 minutes.
  * Convert all timestamps strictly to **Asia/Kolkata (IST)** using Luxon: `DateTime.fromISO(slot).setZone('Asia/Kolkata')`.
  * Ensure slot falls between **10:00 AM and 05:00 PM IST**, Monday through Friday.

#### Phase 6 & 7: Human-in-the-Loop (HITL) Recruiter Approval
* **Zero-Tolerance Safety Gate:**
  * Do NOT allow the workflow to automatically reject candidates or dispatch calendar invitations without recruiter sign-off.
  * Send an interactive **n8n Form / Webhook Approval Message** to the recruiter's Slack/Email with candidate profile, resume summary, AI score, and proposed interview slot.
  * Recruiter clicks `[APPROVE & SCHEDULE]` or `[REJECT CANDIDATE]`.

#### Phase 8 & 9: Booking, Multi-Channel Alerts & Audit Persistence
* **Post-Approval Action:**
  * On Approve: Create Google Calendar event with Google Meet link. Send calendar invite to candidate and interviewer. Send WhatsApp reminder template via Twilio/WhatsApp API.
  * On Reject: Send personalized, professional rejection email explaining that other profiles were a closer fit.
  * Persist final status and event ID into PostgreSQL `interviews` and `applications` tables.

---

### 6. Synthetic Mock Payloads & Test Assets

#### Inbound Application Payload (`POST /v1/recruitment/apply`)
```json
{
  "jobId": "JOB-ENG-001",
  "candidateName": "Rohit Sharma",
  "candidateEmail": "rohit.sharma.dev@gmail.com",
  "candidatePhone": "+91 98201 44829",
  "submittedAt": "2026-10-28T10:30:00Z"
}
```

#### Job Requisition Mock Record (`job_requisitions`)
```json
{
  "jobId": "JOB-ENG-001",
  "title": "Senior Backend Automation Engineer",
  "department": "Engineering",
  "requiredSkills": ["Node.js", "PostgreSQL", "n8n", "REST APIs", "Docker", "AWS"],
  "minExperienceYears": 4,
  "interviewerEmail": "lead.architect@enterprise.com"
}
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path High-Fit Application** | Resume has 6 years Node.js/PostgreSQL experience. | AI extracts profile; score = 88; free slot found in IST; HITL card sent; recruiter approves; calendar event booked; PostgreSQL updated. |
| **TC-02** | **Duplicate Candidate Re-Application** | Existing email `rohit.sharma.dev@gmail.com` applies again. | PostgreSQL finds existing candidate record; links application without creating duplicate candidate row. |
| **TC-03** | **Low-Fit Candidate Rejection Gate** | Resume has 1 year non-technical experience; Score = 35. | Routed to Recruiter Review; recruiter confirms rejection; human-approved polite rejection email dispatched; marked REJECTED in DB. |
| **TC-04** | **Calendar Conflict Double-Booking Defense** | Selected slot is occupied on Google Calendar. | Workflow detects busy status; advances to next available 30-min window in 10:00-17:00 IST range. |
| **TC-05** | **Downstream WhatsApp API Failure** | WhatsApp API returns HTTP 500. | Caught by `Continue on Fail`; email delivery succeeds; failure logged to DLQ table; interview record preserved. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is it dangerous to let the LLM automatically trigger rejection emails without human recruiter sign-off?"*
  * **Expected Answer:** LLMs can misread non-standard resume formats, foreign credentials, or project titles, leading to false negatives and regulatory liability. Human-in-the-loop ensures legal compliance and prevents catastrophic brand damage.
* **Question 2:** *"Walk me through how your workflow handles timezone conversion from UTC to Indian Standard Time (IST) in Google Calendar."*
  * **Expected Answer:** We use Luxon's `DateTime.fromISO(time, { zone: 'utc' }).setZone('Asia/Kolkata')` to anchor all slot comparisons to IST (+05:30) and format the Google Calendar API `start.dateTime` payload with the exact ISO offset.

