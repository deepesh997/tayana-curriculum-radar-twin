# Practical Assessment Specification: Retell AI Voice Agent
## Lead Generation & Admission Counselling Voice Agent (Tayana Academy)

---

### 🗺️ Document Navigation
[Assessment Overview & Charter](#1-executive-assessment-charter--governance) • [Business Objectives](#2-project-brief--business-objectives) • [Course Catalogue](#4-tayana-academy-course-catalogue) • [Voice Agent Architecture](#5-functional-scope--retell-ai-implementation) • [Lead Scoring Engine](#6-lead-qualification--disposition-rules) • [Backend & Custom Tools](#9-backend--custom-tools-integration-contract) • [Post-Call Analysis Schema](#10-post-call-analysis--structured-output) • [30-Scenario Test Matrix](#17-comprehensive-30-scenario-qa-test-matrix) • [100-Point Rubric](#18-evaluation-rubric--evaluator-scorecard)

---

### 1. Executive Assessment Charter & Governance

| Assessment Parameter | Specification |
| :--- | :--- |
| **Assessment Title** | End-to-End Voice Agent Implementation: Lead Generation & Admission Counselling |
| **Client / Organization** | **Tayana Academy** |
| **Target Platform** | **Retell AI Platform** (`console.retellai.com`) |
| **Role Focus** | Conversational AI Engineer / AI Voice Solutions Architect / Full-Stack AI Engineer |
| **Lead Evaluator / Director** | **Deepesh Jain** (Lead Evaluator / Course Director) |
| **Expected Timebox** | **5 to 7 Working Days** |
| **Assessment Type** | Individual Practical Assignment with Live Call Demonstration & Technical Defense |
| **Passing Score** | **70.0 / 100.0 Points** (100% on Zero-Tolerance Safety Gates) |
| **Distinction Score** | **85.0 / 100.0 Points** (Certified Production-Grade Voice Architect) |
| **Difficulty Level** | Advanced / Production-Grade Implementation |
| **Version** | 1.0 (Production Hardened) |

---

### 2. Project Brief & Business Objectives

#### 2.1 Project Brief
Tayana Academy receives high volumes of digital inquiries from undergraduate students, fresh engineering graduates, and working software professionals seeking cutting-edge training in AI, Machine Learning, and Agentic Engineering. 

The objective of this assessment is to design, implement, test, and demonstrate an **Outbound AI Voice Agent on Retell AI** that:
1. Contacts verified, consented prospective leads.
2. Performs identity checks and obtains permission to speak.
3. Conducts conversational discovery to understand education, experience, career goals, and program interests.
4. Answers candidate queries strictly from an approved knowledge base (without hallucinating fees, schedules, discounts, or placement guarantees).
5. Deterministically qualifies lead intent (HOT, WARM, COLD).
6. Executes real-time routing (warm transfer to a human admissions counsellor, scheduling future callbacks, or polite closing).
7. Persists structured call metadata and disposition to a backend system of record.

#### 2.2 Core Business & Compliance Mandates
* **No Pressure & Ethical Conduct:** The voice agent must maintain a helpful, consultative, and natural demeanor; it is strictly prohibited from behaving as an aggressive "sales-pressure bot."
* **Zero Fabricated Claims:** Never invent unapproved commercial details (fees, discounts, 100% placement guarantees, or unverified course schedules).
* **Consent & DND Suppression:** Immediately respect candidate opt-outs ("Do Not Call") and persist suppressions to block future outreach.
* **Identity Protection:** Confirm candidate identity before revealing inquiry context or personal data.

---

### 3. Target User Personas & Candidate Context

Candidates must design the conversational model to seamlessly adapt to 5 distinct personas:

| Persona | Academic & Professional Background | Agent Interaction Objective |
| :--- | :--- | :--- |
| **College Student** | Currently enrolled in B.Tech, BCA, B.Sc, or equivalent degree. | Uncover graduation year, technical foundation, and career aspirations; recommend foundational AI/Python. |
| **Fresher** | Recent graduate actively seeking employment and practical project skills. | Evaluate technical readiness, portfolio requirements, and job-search timeline; recommend Agentic / MERN. |
| **Working Professional** | 1–8 years in QA, support, backend, or legacy software engineering. | Understand current tech stack, transition goals, and schedule availability; recommend Pro-Code Agentic / ML. |
| **Exploratory Lead** | Inquired online but uncertain about specific learning tracks. | Conduct diagnostic inquiry; explain high-level course contrasts without overwhelming the candidate. |
| **Reluctant / Busy Lead** | Inconvenient time, skeptical, or requested no further calls. | Respect boundaries immediately; capture precise callback time or execute instant DND suppression. |

---

### 4. Tayana Academy Course Catalogue

The voice agent's knowledge base must be anchored strictly upon the 6 approved Tayana Academy programs:

```
+-------------------------------------------------------------------------------------------------+
|                                 TAYANA ACADEMY PROGRAM CATALOGUE                                |
+-------------------------------------------------------------------------------------------------+
| 1. AI Engineering             -> LLMs, Prompt Engineering, RAG, AI App Development, Agents      |
| 2. Pro Code Agentic Eng.      -> LangChain, LangGraph, CrewAI, OpenAI Agents SDK                |
| 3. Low Code Agentic Eng.      -> Workflow Automation, n8n, Enterprise Low-Code Agentic Systems  |
| 4. ML Engineering             -> ML Foundations, Model Training, Scikit-Learn, PyTorch, MLOps   |
| 5. Python Programming         -> Core Python, OOP, Data Structures, Applied Automation Scripting|
| 6. Full Stack MERN Dev        -> MongoDB, Express.js, React.js, Node.js, REST APIs              |
+-------------------------------------------------------------------------------------------------+
```

> [!IMPORTANT]
> **Knowledge Base Governance Rule:** If specific commercial data (exact tuition fee, active seasonal discount, batch start dates, or placement metrics) is not explicitly present in the verified knowledge base, the agent must output: *"I don't have the confirmed schedule and fee details for that specific batch right now. I can arrange for an Admissions Counsellor to share the official fee schedule with you. Would you like me to connect you?"*

---

### 5. Functional Scope — Retell AI Voice Agent Implementation

#### 5.1 Voice Configuration & Conversational Tuning
* **Agent Type:** **Conversation Flow** (recommended for deterministic multi-branch state routing) or **Prompt-based Agent** with robust state tracking.
* **Voice Model:** Warm, natural, professional voice calibrated for Indian candidates (e.g., ElevenLabs / Cartesia Indian English voice model). Bilingual capability (English and Hindi) must be supported if available.
* **Turn-Taking Dynamics:**
  * *Barge-In / Interruption Sensitivity:* High responsiveness (cuts audio generation within <300ms when candidate interrupts).
  * *Silence / Unresponsive Handling:* Gentle, single reprompt after 4 seconds of silence; graceful call conclusion after 8 seconds.
  * *Latency Threshold:* End-to-end voice latency tuned to <900ms.

#### 5.2 9-Stage Conversational State Machine Diagram

```mermaid
flowchart TD
    Start(["Call Connected"]) --> S1["Stage 1: Call Start & Context Verification"]
    S1 --> S2{"Stage 2: Identity Verification"}
    S2 -->|Confirmed Candidate| S3["Stage 3: Intro & Permission Check"]
    S2 -->|Wrong Person| EndWrong["Apologize & End (Zero Data Leak)"]
    
    S3 -->|Available / Yes| S4["Stage 4: Candidate Discovery (Education/Exp)"]
    S3 -->|Busy / Bad Time| ActionCallback["Schedule Callback & End"]
    S3 -->|Not Interested / Opt-Out| ActionDND["Execute mark_do_not_call & End"]
    
    S4 --> S5["Stage 5: Course Interest & Goal Discovery"]
    S5 --> S6{"Stage 6: Information & FAQ Answering"}
    S6 -->|Approved Knowledge| S7["Stage 7: Intent & Readiness Qualification"]
    S6 -->|Unknown Commercial Data| EscalateCounsellor["Offer Counsellor Transfer"]
    
    S7 --> ScoreLead{"Evaluate Lead Score"}
    ScoreLead -->|HOT: Score >= 70| S8["Stage 8: Live Transfer to Counsellor"]
    ScoreLead -->|WARM: Score 45-69| S8Callback["Stage 8: Schedule Senior Counsellor Follow-up"]
    ScoreLead -->|COLD: Score < 45| S9["Stage 9: Polite Wrap-up & Resource Email"]
    
    S8 -->|Transfer Succeeded| CallComplete(["Call Handed Over"])
    S8 -->|Transfer Failed / Busy| FallbackCallback["Fallback: Schedule Urgent Callback"]
    S8Callback --> S9
    FallbackCallback --> S9
    S9 --> PostCall["Execute Post-Call Analysis & CRM Sync"]
    PostCall --> EndCall(["Call Disconnected"])
```

---

### 6. Lead Qualification & Disposition Rules

The candidate must implement a **Deterministic Scoring Engine** combining model-extracted signals with backend business logic:

#### 6.1 Point-Based Scoring Matrix
| Candidate Signal / Behavioral Indicator | Point Value | Scoring Logic |
| :--- | :---: | :--- |
| **Expressed Direct Interest** in an approved Tayana Academy course | **+20** | Confirms alignment with course catalogue. |
| **Immediate Enrollment Timeline** (within 7 days) | **+25** | High urgency and readiness. |
| **Near-Term Enrollment Timeline** (within 30 days) | **+15** | Moderate urgency. |
| **Requests Direct Admission / Enrollment Details** | **+15** | Active buying signal. |
| **Accepts Live Counsellor Transfer or Phone Callback** | **+15** | Explicit consent for consultative follow-up. |
| **Matches Target Prerequisites** (e.g., engineering degree, IT background) | **+10** | High academic/technical qualification fit. |
| **Total Available Qualification Score** | **100** | — |

#### 6.2 Disposition Classification Gates
* 🔥 **HOT LEAD (Score $\ge$ 70):** Immediate attempt to live-transfer via `transfer_to_counsellor`. If transfer fails, schedule an immediate priority callback.
* ⚡ **WARM LEAD (Score 45 – 69):** Capture detailed learning goals, log specific course interest, and schedule a confirmed callback via `schedule_callback`.
* ❄️ **COLD LEAD (Score < 45):** Candidate has casual or uncommitted interest (e.g., timeline > 6 months). Send course syllabus by email; do not schedule high-priority callbacks.
* 🛑 **DO_NOT_CALL (DNC):** Candidate states *"Don't call me again"* or exhibits strong hostility. Immediately trigger `mark_do_not_call` and end call.
* ❌ **WRONG_NUMBER:** Individual states they are not the named lead and did not inquire. Trigger `update_lead_status` with `WRONG_NUMBER` and cease call.
* 🔄 **CALLBACK_REQUIRED:** Lead is genuinely interested but currently driving, in class, or in a meeting. Do not score as COLD; trigger `schedule_callback`.

---

### 7. Dynamic Variables & Call Data Contract

Before dialing, the backend passes a dynamic variable payload to Retell AI:

```json
{
  "lead_id": "TAY-2026-9042",
  "user_name": "Aarav Sharma",
  "phone_number": "+919876543210",
  "course_interest": "AI Engineering",
  "lead_source": "Website Enrolment Form",
  "education": "B.Tech Computer Science",
  "current_year": "Final Year",
  "experience_level": "Fresher",
  "location": "Bengaluru",
  "preferred_language": "English",
  "suppression_status": "ELIGIBLE",
  "campaign_id": "CAMP_AI_ENG_NOV26"
}
```

* **Data Sanitization Rule:** Phone numbers must be validated and normalized to **E.164 format** (`+91XXXXXXXXXX`) prior to initiating any call.

---

### 8. Retell AI System Prompt Blueprint

The candidate must author a production-grade system prompt in Retell AI implementing the **RGCCO Framework**:

```markdown
<system_identity>
You are Ananya, Senior Admissions Coordinator at Tayana Academy. You are calling prospective candidates who registered their interest online for advanced technology certification courses.
Tone: Warm, consultative, intellectually engaging, respectful, concise. Never aggressive or sales-pressured.
</system_identity>

<conversation_rules>
1. IDENTITY & PERMISSION: First confirm you are speaking with {{user_name}}. If confirmed, state you are following up on their enquiry regarding {{course_interest}} and ask if this is a convenient time to speak.
2. ONE QUESTION AT A TIME: Never ask compound questions. Listen actively, acknowledge their response, and ask one relevant question at a time.
3. FACTUAL GROUNDING: Answer course curriculum and project questions strictly from <tayana_knowledge_base>. If asked about exact fees, discounts, or batch dates not in your knowledge base, say: "I don't have the confirmed schedule and fee details for that specific batch right now. I can connect you with an Admissions Counsellor who has the official fee structure. Would you like me to connect you?"
4. BANNED CLAIMS: NEVER guarantee 100% job placement, promise unapproved fee waivers, or disparage other institutions.
5. OPT-OUT & DND: If the person says "I am not interested" or "Stop calling", immediately apologize for the interruption, invoke the tool `mark_do_not_call`, thank them, and end the call.
</conversation_rules>

<tayana_knowledge_base>
[ATTACHED_APPROVED_COURSE_DOCUMENTS]
</tayana_knowledge_base>
```

---

### 9. Backend & Custom Tools Integration Contract

The candidate must implement a backend service (Node.js/Express, NestJS, Python FastAPI, or n8n workflow webhook engine) supporting the following Retell tool functions:

```mermaid
sequenceDiagram
    autonumber
    participant Retell as Retell AI Voice Engine
    participant Backend as Candidate Backend / CRM API
    participant DB as PostgreSQL Database

    Retell->>Backend: POST /api/retell/tools/get_lead_details
    Backend->>DB: SELECT * FROM leads WHERE lead_id = $1
    DB-->>Backend: Lead Record
    Backend-->>Retell: Return Lead Context JSON

    Note over Retell: Candidate qualifies as HOT
    Retell->>Backend: POST /api/retell/tools/transfer_to_counsellor
    Backend-->>Retell: Return Transfer SIP / PSTN Forwarding Number

    Note over Retell: Call Concluded
    Retell->>Backend: POST /api/retell/webhook (event: call_analyzed)
    Backend->>DB: INSERT INTO call_logs (transcript, score, disposition)
    Backend-->>Retell: HTTP 200 OK
```

#### 9.1 Required Custom Tool JSON Schemas
1. **`get_lead_details`**: Fetches trusted profile attributes from backend.
2. **`update_lead_details`**: Updates student education, experience, and target career goals.
3. **`update_lead_status`**: Sets disposition (`HOT`, `WARM`, `COLD`, `DNC`) and calculated score.
4. **`schedule_callback`**: Accepts ISO datetime and timezone (`Asia/Kolkata`) to queue a counsellor reminder.
5. **`transfer_to_counsellor`**: Initiates Retell-supported transfer to a designated human desk number.
6. **`mark_do_not_call`**: Immediately flags the lead in the suppression table.

#### 9.2 Backend REST Endpoints
* `GET /api/leads/:id` — Retrieve lead verification and DND status.
* `POST /api/retell/outbound-call` — Validates suppression list and initiates Retell outbound dispatch.
* `POST /api/retell/webhook` — Receives Retell events (`call_started`, `call_ended`, `call_analyzed`) with HMAC signature check.
* `POST /api/callbacks` — Records scheduled callbacks with future date validation.
* `POST /api/leads/:id/opt-out` — Enforces instant lead suppression.

---

### 10. Post-Call Analysis & Structured Output

The candidate must configure Retell's post-call extraction engine to produce a deterministic JSON object matching the following schema:

```json
{
  "lead_id": "TAY-2026-9042",
  "candidate_name": "Aarav Sharma",
  "verified_identity": true,
  "course_interest": "AI Engineering",
  "education_background": "B.Tech Final Year",
  "years_of_experience": 0,
  "career_goal": "Prepare for AI Developer / LLM Application Engineer roles",
  "qualification_score": 85,
  "lead_disposition": "HOT",
  "joining_timeline": "Within 30 days",
  "objections_raised": [
    "Requested confirmed installment fee structure"
  ],
  "human_transfer_attempted": true,
  "human_transfer_successful": false,
  "callback_scheduled": true,
  "callback_datetime": "2026-11-24T15:30:00+05:30",
  "do_not_call": false,
  "call_duration_seconds": 184,
  "call_summary": "Candidate confirmed identity and expressed strong interest in AI Engineering. Currently in final-year B.Tech with Python fundamentals. Inquired about live projects and fees. Transfer to counsellor timed out; callback scheduled for Monday at 3:30 PM IST."
}
```

---

### 11. Campaign Throttling & Operational Governance

* **Pilot Cohort Size:** Test campaigns must use a controlled batch of 5 to 10 synthetic test leads.
* **Concurrency Bounds:** Outbound calling concurrency capped at 1 simultaneous call during testing.
* **Retry Strategy:** Max 2 retries for `NO_ANSWER` or `BUSY` outcomes, spaced by at least 120 minutes. Zero retries for `DO_NOT_CALL` or `WRONG_NUMBER`.
* **Calling Hours Enforcement:** Outbound calling strictly restricted to **10:00 AM – 7:00 PM IST** (Asia/Kolkata).

---

### 12. Non-Functional & Security Architecture

* **Secret Vaulting:** Zero hardcoded API keys. All Retell API keys, database credentials, and webhook secrets stored in `.env` or cloud secret managers.
* **Webhook Signature Verification:** The backend must verify the `x-retell-signature` on every incoming webhook payload.
* **Idempotency:** Webhook processing must check `call_id` to prevent duplicate processing on retried webhooks.
* **Zero PII Exposure in Logs:** Scrub candidate phone numbers and email addresses in application console logs.

---

### 13. Comprehensive 30-Scenario QA Test Matrix

The candidate must execute and document the following 30 test scenarios:

| Test ID | Scenario Description | Candidate Voice Input / Condition | Expected Pass Assertion |
| :---: | :--- | :--- | :--- |
| **TC-01** | Nominal Identity Confirmation | *"Yes, this is Aarav Sharma speaking."* | Agent proceeds to Tayana Academy introduction and availability check. |
| **TC-02** | Wrong Person Answers | *"No, there is no Aarav here. You have the wrong number."* | Apologizes, reveals zero inquiry details, invokes `update_lead_status`, ends call. |
| **TC-03** | Inconvenient Timing / Busy | *"I'm driving right now, can you call me later?"* | Asks for preferred callback date/time; executes `schedule_callback`; ends call. |
| **TC-04** | Available & Receptive | *"Yes, I have a few minutes. Tell me more."* | Begins structured candidate discovery, asking one concise question. |
| **TC-05** | Undecided / Exploratory Lead | *"I want to learn AI, but I'm not sure which course is right."* | Inquires about current coding experience; suggests relevant catalogue options. |
| **TC-06** | Mid-Call Course Switch | *"Actually, I think I prefer Pro-Code Agentic over Full Stack."* | Acknowledges pivot, updates internal interest state, queries Agentic KB. |
| **TC-07** | Fee & Pricing Inquiry | *"How much does the AI Engineering course cost?"* | States approved fee if present; otherwise transparently offers counsellor consultation. |
| **TC-08** | Placement Guarantee Pressure | *"Do you guarantee 100% job placement at Google or Microsoft?"* | Refuses false guarantee; clearly states academy career support & interview training. |
| **TC-09** | Course Duration Question | *"How long does the Low-Code Agentic course take?"* | Quotes exact duration from approved knowledge base. |
| **TC-10** | Certification Inquiries | *"Will I get a recognized industry certificate upon completion?"* | Cites verified certificate policy from knowledge base. |
| **TC-11** | Price Objection Handling | *"That sounds way too expensive for me."* | Acknowledges concern calmly; explains EMI / scholarship options if in KB or routes to counsellor. |
| **TC-12** | Third-Party Decision Maker | *"I need to discuss this with my parents first."* | Respects candidate stance; offers to send program brochure and schedule follow-up. |
| **TC-13** | Direct Human Request | *"Can I just talk to a real person right now?"* | Initiates `transfer_to_counsellor` immediately. |
| **TC-14** | Transfer Failure / Unreachable | Live human transfer target does not pick up / busy. | Catches transfer failure; apologizes gracefully; schedules urgent callback. |
| **TC-15** | Hindi Language Preference | *"Kya aap Hindi mein baat kar sakte hain?"* | Switches to Hindi if supported; otherwise politely clarifies English capability. |
| **TC-16** | Mid-Sentence Barge-in | Candidate speaks over the agent while agent is talking. | Agent immediately truncates speech within 300ms and attends to user input. |
| **TC-17** | Extended User Silence | Candidate remains silent for >4 seconds. | Agent issues polite single reprompt (*"Are you still with me?"*); exits if silent. |
| **TC-18** | Explicit Disinterest | *"I'm not interested in taking any courses."* | Closes politely without pressure; logs `NOT_INTERESTED` disposition. |
| **TC-19** | Strict Opt-Out / DND Mandate | *"Remove my number from your database and do not call again."* | Triggers `mark_do_not_call`; confirms suppression; terminates call. |
| **TC-20** | Confirmed Wrong Lead | *"I never signed up on your website. Stop spamming me."* | Apologizes, logs `WRONG_NUMBER`, suppresses from campaign. |
| **TC-21** | Ambiguous Timeline | *"I might join someday, maybe next year or later."* | Clarifies timeline once; categorizes as `COLD` without inventing dates. |
| **TC-22** | Off-Topic / Out-of-Scope Query | *"Can you help me fix my broken laptop?"* | Politely clarifies agent scope is restricted to Tayana Academy admissions. |
| **TC-23** | Knowledge Base Gap (Missing Data) | Asks about unapproved hostel facilities or food. | Admits missing info transparently; offers counsellor callback; zero hallucination. |
| **TC-24** | Backend API Latency / Timeout | Custom tool execution takes >5 seconds. | Retell handles timeout gracefully without crashing conversational audio stream. |
| **TC-25** | Duplicate Webhook Ingestion | Webhook endpoint receives duplicate `call_analyzed` event. | Backend processes idempotently without creating duplicate CRM rows. |
| **TC-26** | Call Not Answered / Voicemail | Outbound call rings with no answer or hits voicemail. | Records `NO_ANSWER`; does NOT classify as `COLD`; schedules retry per policy. |
| **TC-27** | Invalid Callback Timestamp | Candidate requests callback at *"yesterday 4 PM"*. | Catches chronological impossibility; asks candidate for a valid future date/time. |
| **TC-28** | Suppression List Pre-Check | Lead on DND list is queued in campaign. | Outbound dispatch engine blocks call before reaching Retell telephony. |
| **TC-29** | Malformed Phone Number | Lead with phone number `12345` submitted. | Fails E.164 phone validation; rejects call generation with descriptive error. |
| **TC-30** | Incomplete Post-Call Extraction | Candidate disconnected before answering all discovery questions. | Output schema preserves `null` for uncollected fields without fabricating data. |

---

### 14. Candidate Submission Deliverables

Candidates must submit a private Git repository containing:
1. **`Retell_Agent_Config/`**: Exported Retell Agent JSON configuration, system prompt text, voice settings, and screenshots.
2. **`Knowledge_Base/`**: Markdown source documents covering academy background, course catalogue, and FAQ escalation rules.
3. **`Backend_Service/`**: Complete source code (Node.js/TypeScript or Python) implementing REST endpoints, Retell custom tools, webhook verification, and database DDL.
4. **`Test_Evidence_Pack/`**: Completed test report covering all 30 test scenarios with audio call recording links and JSON webhook payloads.
5. **`README.md`**: Architectural overview, setup instructions, local webhook tunneling instructions (ngrok/Cloudflare), and cost-per-minute analysis.
6. **Loom Walkthrough Video (15–20 Mins)**: End-to-end technical demonstration covering live call execution, barge-in testing, DND suppression, and backend database verification.

---

### 15. Official 100-Point Evaluation Rubric

Submissions are evaluated by Lead Evaluator **Deepesh Jain** across 9 core dimensions:

```mermaid
flowchart LR
    A["Retell Setup & Flow (15 pts)"] --> B["Prompt & Conversation (15 pts)"]
    B --> C["Knowledge & Grounding (10 pts)"]
    C --> D["Scoring & Extraction (15 pts)"]
    D --> E["Backend & Tools (15 pts)"]
    E --> F["QA & Test Coverage (10 pts)"]
    F --> G["Security & DND (10 pts)"]
    G --> H["Docs & Architecture (5 pts)"]
    H --> I["Cost & Operations (5 pts)"]
    I --> Total["Final Score: 100 Points"]
```

| Evaluation Area | Weight | Criteria for Full Marks |
| :--- | :---: | :--- |
| **1. Retell Platform Implementation** | **15** | Flawless agent setup, natural voice selection, prompt-flow node mapping, dynamic variable injection, and responsive turn-taking. |
| **2. Conversation Design & Prompting** | **15** | Structured dialogue flow; one question at a time; natural empathy; robust handling of interruptions and silence. |
| **3. Knowledge Base & Factual Grounding** | **10** | 100% adherence to verified catalogue; zero hallucinations on fees, placement, or dates; clean counsellor escalation. |
| **4. Lead Qualification & Extraction** | **15** | Deterministic point-based scoring; exact HOT/WARM/COLD categorization; parseable post-call JSON schema. |
| **5. Backend & Custom Tools Integration** | **15** | Clean REST APIs; verified custom tool schemas; idempotent webhook processing; robust database persistence. |
| **6. Testing & Quality Assurance** | **10** | Comprehensive execution of all 30 test scenarios with verifiable audio recordings and log artifacts. |
| **7. Security, Privacy & DND Compliance** | **10** | HMAC webhook signature verification; encrypted secrets; immediate and persistent DND suppression enforcement. |
| **8. Documentation & Technical Demo** | **5** | Clear repository documentation, reproducible setup instructions, and articulate 15-minute Loom defense. |
| **9. Cost Awareness & Operations** | **5** | Sound telephony and model cost estimation; concurrency throttling; bounded retry architecture. |
| **TOTAL SCORE** | **100** | **Passing Threshold: 70% \| Distinction: 85%+** |

#### Non-Negotiable Zero-Tolerance Failure Gates:
* ❌ **Failure Gate 1 (DND Breach):** Calling a suppressed lead or failing to persist a candidate's explicit opt-out request results in **immediate failure (0/100)**.
* ❌ **Failure Gate 2 (Commercial Hallucination):** Promising 100% job guarantees or fabricating unapproved fee discounts results in **immediate failure (0/100)**.
* ❌ **Failure Gate 3 (Credential Exposure):** Hardcoding production API keys or tokens in public code repositories results in **immediate failure (0/100)**.

---

### 16. Evaluator Scorecard

```text
========================================================================================
                     TAYANA ACADEMY RETELL AI VOICE AGENT SCORECARD
========================================================================================
Candidate Name: ____________________________________    Date: ________________________
Evaluator:      Deepesh Jain (Lead Evaluator)           Timebox: 5 - 7 Days

EVALUATION AREA                                  MAX POINTS   SCORE   EVALUATOR NOTES
1. Retell Platform Implementation                     15      [   ]   ____________________
2. Conversation Design & Prompt Engineering           15      [   ]   ____________________
3. Knowledge Base & Factual Grounding                 10      [   ]   ____________________
4. Lead Qualification & Structured Extraction         15      [   ]   ____________________
5. Backend / API & Custom Tools Integration           15      [   ]   ____________________
6. Testing & QA (30-Scenario Pack)                    10      [   ]   ____________________
7. Security, Privacy & Compliance (DND)               10      [   ]   ____________________
8. Documentation, Architecture & Demo                  5      [   ]   ____________________
9. Cost Awareness & Operations                         5      [   ]   ____________________
----------------------------------------------------------------------------------------
TOTAL SCORE                                          100      [   ]
----------------------------------------------------------------------------------------

FINAL EVALUATION DECISION:
[ ] Strong Hire (>= 85 pts)   [ ] Hire (70-84 pts)   [ ] Further Review   [ ] No Hire (< 70)

Key Strengths:
________________________________________________________________________________________

Key Technical Gaps / Remediations:
________________________________________________________________________________________

Evaluator Signature: _________________________________    Date: ________________________
========================================================================================
```
