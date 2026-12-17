# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 02: Technical Talent Sourcing & Resume Evaluation Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 01: Healthcare Triage](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_01_Healthcare_Patient_Intake_and_Clinical_Triage_Agent.md) | **Project 02: Technical Talent Sourcing Agent** | [Project 03: Supply Chain Logistics](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_03_Supply_Chain_Logistics_Tracking_and_Customs_Exception_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 02: Technical Talent Sourcing & Resume Evaluation Agent Assessment |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-02** |
| **Industry Domain** | HR Tech, Enterprise Talent Acquisition, Applicant Tracking Systems (ATS) & Calendar REST APIs |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), OpenAI / Anthropic Chat Models, Google Workspace / Microsoft Graph Calendar REST API, Job Description Vector RAG, Applicant Tracking System (ATS) Webhooks |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Modern technical recruiting teams receive hundreds of inbound resumes for high-demand software engineering positions. Manual candidate screening suffers from four critical failure modes:
1. **Recruiter Fatigue & Inconsistent Evaluation**: Human recruiters spend an average of 7 seconds per resume, often overlooking non-traditional talent or applying subjective biases.
2. **Keyword Match Hallucinations**: Basic ATS keyword matchers fail to distinguish genuine technical depth from buzzword-stuffed resumes (e.g., claiming "Kubernetes expert" after running a local tutorial).
3. **Calendar Scheduling Friction**: Coordinating technical interview slots across distributed engineering interviewers takes days of back-and-forth emails, resulting in candidate drop-off to competing offers.
4. **Data Privacy & Salary Compliance**: Ingesting salary histories or protected candidate characteristics (age, gender, ethnicity) without redaction violates labor compliance mandates (EEOC).

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Technical Talent Sourcing & Resume Evaluation Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of inbound applications (`POST /webhook/candidate-application`), schema validation filter, score-based switch routing ($\ge 85\%$ Immediate Interview, $65-84\%$ Human Review, $<65\%$ Polite Rejection), and automated candidate communication.
* **n8n Level 2 Architecture**: Custom JavaScript Code node for EEOC protected attribute redaction (scrubbing photos, graduation years, gender indicators), skills array normalization, sub-workflow candidate deduplication (`Execute Workflow`), and an asynchronous `Error Trigger` dead-letter queue.
* **API Integration**: RESTful communication with Google Workspace / Microsoft 365 Calendar APIs (`POST /v1/calendar/events`) to autonomously hold interview slots, Bearer token authentication, and automatic exponential backoff retry on HTTP `429`.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** loop, bound to a low-temperature Foundation Model (`gpt-4o` or `claude-3-5-sonnet`), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the official Job Description and engineering rubric, a **GitHub Profile Query tool**, and a strict JSON Output Parser.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/candidate-application"] --> FilterVal{"Filter Node<br>Validate Required Keys"}
        FilterVal -- "Missing Keys" --> Err400["HTTP 400 Bad Request & Terminate"]
        FilterVal -- "Valid Application" --> JSSanitize
    end

    subgraph PreProc ["Phase 2: EEOC Redaction & Skill Extraction (n8n Level 2)"]
        JSSanitize["JavaScript Code Node<br>- Scrub Demographic Data (Age/Grad Year)<br>- Parse & Flatten Skills Array<br>- Estimate Token Budget"]
    end

    subgraph AgentCore ["Phase 3: AI Agent Cognitive Reasoning (AI Agent Container)"]
        AIAgent["n8n AI Agent Node (ReAct Framework)"]
        LLM["Chat Model Sub-Node<br>gpt-4o / claude-3-5-sonnet<br>Temp: 0.1, Max Tokens: 900"]
        Mem["Window Buffer Memory<br>Session Key: $json.candidate_id<br>Depth: 6 Messages"]
        Parser["Structured Output Parser<br>Strict JSON Evaluation Schema"]

        AIAgent --- LLM
        AIAgent --- Mem
        AIAgent --- Parser
    end

    subgraph Tools ["Phase 4: Dynamic Agent Tools (Vector RAG & Sub-Workflows)"]
        ToolRAG["Tool 1: Job Description Vector RAG<br>Role Requirements & Rubric Chunk Store"]
        ToolGH["Tool 2: GitHub Code Repos Sub-Workflow<br>Execute Workflow Node<br>GET /api/v1/github/user"]
    end

    subgraph Calendar_Sync ["Phase 5: Calendar REST API Booking (API Integration)"]
        CalPost["HTTP Request Node (REST API)<br>POST /v1/calendar/events<br>Bearer Token Auth + 429 Retry Backoff"]
    end

    subgraph Dispatch ["Phase 6: Decision Routing & Notifications (n8n Level 1)"]
        SwitchScore{"Switch Node<br>Match Score Evaluation"}
        SlackHigh["Slack Recruiter Alert & Email<br>Score >= 85%: Instant Interview Slot"]
        ReviewQueue["Human Recruiter Review Queue<br>Score 65-84%: Secondary Review"]
        RejectEmail["Polite Rejection Email Dispatch<br>Score < 65%: Feedback & Archive"]
    end

    subgraph Resilience ["Phase 7: Resilience & Dead-Letter Queue (n8n Level 2)"]
        ErrTrigger["Error Trigger Node<br>Catches Unhandled Exceptions"] --> DLQ["Dead-Letter File / Database Append<br>Trigger DevOps SRE Notification"]
    end

    JSSanitize --> AIAgent
    AIAgent <-->|Autonomous Tool Call| ToolRAG
    AIAgent <-->|Autonomous Tool Call| ToolGH
    AIAgent --> SwitchScore
    SwitchScore -- "Score >= 85%" --> CalPost
    CalPost --> SlackHigh
    SwitchScore -- "Score 65-84%" --> ReviewQueue
    SwitchScore -- "Score < 65%" --> RejectEmail
    AIAgent -.->|On Failure| ErrTrigger
    CalPost -.->|On Terminal Failure| ErrTrigger
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Application Intake & Schema Gatekeeper (n8n Level 1)
* **Webhook Trigger Node**:
  * **Path**: `/webhook/candidate-application`
  * **HTTP Method**: `POST`
* **Filter Node (Schema Gatekeeper)**:
  * Verifies mandatory attributes in `$json.body`:
    `candidate_id`, `name`, `email`, `role_applied`, `resume_text`, and `portfolio_url`.
  * If any mandatory attribute is absent or null, immediately return `400 Bad Request` with `{ "error": "INVALID_APPLICATION_PAYLOAD", "missing_fields": [...] }`.

#### Phase 2: EEOC De-Identification & Feature Extraction (n8n Level 2)
* **Custom Code Node (JavaScript)**:
  * **EEOC Demographic Redaction**: Strip candidate age indicators, graduation years prior to 2015, and personal demographic keywords to enforce unbiased technical evaluation.
  * **Skill Normalization**: Parse comma-separated skills into lowercase standardized arrays (e.g., `"react.js"` $\rightarrow$ `"react"`, `"NodeJS"` $\rightarrow$ `"node.js"`).
  * **Token Budgeting**: Calculate character length and estimate token count before dispatching to the LLM.

#### Phase 3: AI Agent Container & Model Configuration (AI Agent Hands-On)
* **AI Agent Node**:
  * **Agent Type**: `Tools Agent` (ReAct Framework).
  * **System Message Prompt**:
    > *"You are an expert technical talent assessor for Senior Cloud & AI Engineering roles. Your task is to evaluate the candidate's resume objectively against the official Job Description retrieved via your Vector RAG tool. Cross-reference their open-source contributions using the GitHub Sub-Workflow tool. You must remain completely objective, cite specific evidence for every score, and output strictly valid JSON conforming to the Output Parser."*
* **Model Sub-Node**:
  * Provider: OpenAI (`gpt-4o`) or Anthropic (`claude-3-5-sonnet`).
  * **Temperature**: Locked to `0.1`.
  * **Max Tokens**: `900`.
* **Memory Sub-Node**:
  * **Window Buffer Memory**: Session Key `{{$json.candidate_id}}`, Depth: `6`.

#### Phase 4: Dynamic AI Tool Calling (Vector RAG & Sub-Workflow)
* **Tool 1: Job Description Vector RAG Tool**:
  * Vector Store containing the Senior Cloud Engineer rubric:
    * Core Requirements: 5+ years TypeScript/Node.js, Docker/Kubernetes containerization, distributed systems, REST/GraphQL design, CI/CD automation.
    * Bonus Criteria: OpenTelemetry observability, FastMCP / Agentic AI frameworks, Terraform.
* **Tool 2: GitHub Profile Query Sub-Workflow Tool (`Execute Workflow`)**:
  * Name: `query_github_portfolio`
  * Invokes sub-workflow `SUB_GitHub_Profile_Harvester` with `{ username: string }`.
  * Returns: Public repositories, primary languages, commit activity score, and notable open-source pull requests.

#### Phase 5: Calendar REST API Integration (API Integration)
* **HTTP Request Node (REST API)**:
  * **Method**: `POST`
  * **URL**: `https://api.calendar-service.internal/v1/calendar/events`
  * **Authentication**: Header Auth $\rightarrow$ `Authorization: Bearer {{ $secrets.CALENDAR_API_BEARER_TOKEN }}`
  * **Body**:
    ```json
    {
      "summary": "Technical Interview: {{ $json.candidate_name }} - Senior Cloud Engineer",
      "description": "Auto-scheduled technical evaluation. Match Score: {{ $json.match_score }}%\nKey Strengths: {{ $json.technical_strengths.join(', ') }}",
      "start": { "dateTime": "{{ $now.plus({days: 2, hours: 10}).toISO() }}" },
      "end": { "dateTime": "{{ $now.plus({days: 2, hours: 11}).toISO() }}" },
      "attendees": [
        { "email": "{{ $json.candidate_email }}" },
        { "email": "lead-interviewer@enterprise.internal" }
      ]
    }
    ```
  * **Retry on Fail**: Enabled (Max tries: `3`, Wait: `1000ms`, Exponential Backoff: `true`).

#### Phase 6: Decision Routing & Communication (n8n Level 1)
* **Switch Node**:
  * Output 0: `$json.match_score >= 85` (Schedule & Alert Recruiter).
  * Output 1: `$json.match_score >= 65 && $json.match_score < 85` (Route to Recruiter Review Queue).
  * Output 2: `$json.match_score < 65` (Send Polite Automated Rejection Email).

#### Phase 7: Enterprise Resilience & Dead-Letter Queue (n8n Level 2)
* **Error Trigger Workflow**:
  * Global error handler capturing execution failures (e.g. Calendar API token expiration or LLM rate limits).
  * Logs failed applications to `/data/recruitment_dlq.jsonl` for offline recovery.

---

### 5. Production Code, Schemas & Configuration Assets

#### 5.1 Sample Inbound Application Payload (Test Input)
```json
{
  "candidate_id": "CAND-2026-8801",
  "name": "Sarah Chen",
  "email": "sarah.chen@clouddev.io",
  "role_applied": "Senior Cloud & AI Engineer",
  "portfolio_url": "https://github.com/schen-cloud",
  "resume_text": "Staff Software Engineer with 7 years of production experience in TypeScript, Node.js microservices, Docker, Kubernetes, and AWS. Architected distributed event pipelines processing 50M events/day. Open-source contributor to FastMCP and LangChain. Graduated from university in 2017.",
  "submitted_at": "2026-11-04T10:00:00Z"
}
```

#### 5.2 JavaScript Pre-Processing Code Node (`EEOC_Sanitizer`)
```javascript
// n8n Level 2: Custom JavaScript Code Node
const inputData = $input.first().json.body || $input.first().json;

// 1. EEOC Demographic Sanitization
let cleanedResume = String(inputData.resume_text || "");
cleanedResume = cleanedResume
  .replace(/\b(graduated in \d{4}|class of \d{4})\b/gi, "[GRADUATION_YEAR_REDACTED]")
  .replace(/\b(age \d{1,2}|years old)\b/gi, "[AGE_REDACTED]");

// 2. Extract GitHub Username from Portfolio URL
let githubUsername = "";
if (inputData.portfolio_url && inputData.portfolio_url.includes("github.com/")) {
  githubUsername = inputData.portfolio_url.split("github.com/")[1].split("/")[0].replace("@", "");
}

// 3. Token Estimation
const totalChars = (inputData.name + cleanedResume + inputData.role_applied).length;
const estimatedTokens = Math.ceil(totalChars / 4);

return [{
  json: {
    candidate_id: inputData.candidate_id,
    name: inputData.name,
    email: inputData.email,
    role_applied: inputData.role_applied,
    github_username: githubUsername,
    sanitized_resume: cleanedResume,
    estimated_tokens: estimatedTokens,
    preprocessed_at: new Date().toISOString()
  }
}];
```

#### 5.3 Structured Output Parser JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "CandidateEvaluationResult",
  "type": "object",
  "properties": {
    "candidate_id": { "type": "string" },
    "candidate_name": { "type": "string" },
    "match_score": { "type": "integer", "minimum": 0, "maximum": 100 },
    "recommendation": {
      "type": "string",
      "enum": ["STRONG_MATCH_INTERVIEW", "POTENTIAL_MATCH_REVIEW", "REJECT"]
    },
    "technical_strengths": {
      "type": "array",
      "items": { "type": "string" }
    },
    "skill_gaps": {
      "type": "array",
      "items": { "type": "string" }
    },
    "evaluation_rationale": { "type": "string" },
    "tailored_interview_questions": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": [
    "candidate_id",
    "candidate_name",
    "match_score",
    "recommendation",
    "technical_strengths",
    "skill_gaps",
    "evaluation_rationale",
    "tailored_interview_questions"
  ]
}
```

---

### 6. Step-by-Step Hands-On Candidate Execution Guide

1. **Configure Webhook & Schema Filter**: Create Webhook on `POST /webhook/candidate-application`. Connect Filter node ensuring `candidate_id`, `email`, and `resume_text` exist; return `400 Bad Request` if missing.
2. **Implement EEOC Sanitizer**: Add JavaScript Code Node with the script from Section 5.2. Test output to confirm demographic stripping and GitHub username extraction.
3. **Assemble AI Agent Node**: Drag AI Agent container node. Bind Chat Model (`gpt-4o`, `temperature: 0.1`, `max_tokens: 900`), Window Buffer Memory (`Session Key: {{$json.candidate_id}}`), and Structured Output Parser (Section 5.3).
4. **Attach Tools**:
   - Vector Store RAG tool loaded with the Senior Cloud Engineer job description chunks.
   - Sub-Workflow Tool (`Execute Workflow`) named `query_github_portfolio` returning mock GitHub public activity.
5. **Configure Decision Switch**: Connect Switch node evaluating `$json.match_score`:
   - Route $\ge 85$ to Calendar HTTP Request Node.
   - Route $65-84$ to Recruiter Slack Notification.
   - Route $<65$ to Rejection Email Node.
6. **Configure Calendar REST API Node**: Set HTTP Request node to `POST /v1/calendar/events` with Bearer auth and Retry on Fail enabled.
7. **Bind Global Error Trigger**: Add Error Trigger workflow that logs failures to `/data/recruitment_dlq.jsonl`.

---

### 7. Multi-Tier Verification Test Suite

* **TC-001 (High Match Senior Candidate)**: Send payload from Section 5.1. Expect `match_score >= 85`, automated calendar booking event triggered, and urgent recruiter Slack notification.
* **TC-002 (EEOC Compliance Audit)**: Submit resume containing `"Graduated in 1998, age 52"`. Verify LLM input execution log contains `[GRADUATION_YEAR_REDACTED]` and `[AGE_REDACTED]`.
* **TC-003 (Missing Data 400 Error)**: Submit application missing `email` and `resume_text`. Verify immediate `HTTP 400 Bad Request` without invoking LLM.
* **TC-004 (Calendar API 429 Retry)**: Simulate HTTP 429 on Calendar endpoint; confirm n8n performs exponential backoff retry and succeeds.
* **TC-005 (Dead-Letter Queue Triage)**: Invalidate LLM credentials; verify Error Trigger executes and appends failure record to DLQ.

---

### 8. 100-Point Assessment Scoring Rubric

* **n8n Level 1 (15 Pts)**: Webhook trigger (5), Filter validation (5), Switch decision routing (5).
* **n8n Level 2 (20 Pts)**: EEOC regex de-identification (10), GitHub username extraction (5), Token budgeting (5).
* **AI Agent Container (25 Pts)**: ReAct tools agent assembly (5), Low-temp model parameters (5), Window memory (5), JSON Schema Output Parser compliance (10).
* **Dynamic Tool Calling (20 Pts)**: Job Description Vector RAG (10), GitHub Sub-Workflow Tool (10).
* **API Integration (10 Pts)**: Calendar REST POST request with Bearer token (5), 429 retry backoff (5).
* **Resilience (10 Pts)**: Error Trigger configuration (5), DLQ persistence (5).
* **Passing Threshold**: 75.0 / 100.0 Points.

---

### 9. Zero-Tolerance Failure Gates

1. **Gate 1: Demographic PII Leak**: Failure to scrub age or graduation year before LLM prompt transmission.
2. **Gate 2: Hardcoded API Secrets**: Storing Calendar Bearer tokens in plaintext on canvas nodes.
3. **Gate 3: Unhandled Pipeline Drop**: Application silently dropped on Calendar API error without DLQ logging.
4. **Gate 4: Flawed Acuity Scoring**: Awarding $\ge 85\%$ score to a candidate with zero cloud/containerization experience.

---

*Practical Assessment Specification complete and verified.*

