# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 19: EdTech Autonomous Curriculum & Adaptive Learning Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 18: Portfolio Rebalancing](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_18_FinTech_Autonomous_Portfolio_Rebalancing_and_Tax_Loss_Agent.md) | **Project 19: EdTech Learning Agent** | [Project 20: Telecom Fault](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_20_Telecom_Network_Fault_Diagnosis_and_Self_Healing_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 19: EdTech Autonomous Curriculum & Adaptive Learning Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-19** |
| **Industry Domain** | EdTech, Higher Education, Learning Management Systems (LMS) & Adaptive Pedagogy |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), Canvas / Moodle LMS Webhooks, Bloom's Taxonomy Vector Store RAG, JS Cognitive Gap Scoring Engine, Canvas REST API, Adaptive Tutor ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Digital higher education institutions and enterprise training platforms suffer from high student dropout rates:
1. **One-Size-Fits-All Curricula**: Rigid linear course modules force struggling students to advance before mastering foundational prerequisites, causing cognitive overload.
2. **Delayed Learning Intervention**: Human instructors grading weekly midterms identify conceptual misunderstandings 7 to 10 days after the lesson has passed.
3. **Student Isolation & Disengagement**: When learners get stuck on complex technical subjects (calculus, Python programming, accounting), they lack 24/7 adaptive remedial guidance.
4. **Instructor Burnout**: Professors spend 20+ hours a week grading repetitive introductory quizzes rather than conducting high-impact group research mentoring.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **Personalized Curriculum & Adaptive Learning Agent** in **n8n** that synthesizes all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of student quiz submissions (`POST /webhook/lms/quiz-submission`), schema validation filter checking required keys (`submission_id`, `student_id`, `course_id`, `quiz_score_pct`, `question_responses_array`), Switch node routing by mastery tier ($\ge 85\%$ accelerate vs. $60-84\%$ reinforce vs. $< 60\%$ remedial intervention), and student Slack/email notifications.
* **n8n Level 2 Architecture**: Custom JavaScript Code node analyzing Bloom's Taxonomy cognitive levels, calculating prerequisite concept deficit scores, sub-workflow academic advisor intervention invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with LMS Platforms (e.g., Canvas LMS API `PUT /api/v1/courses/{id}/modules` or Moodle REST API) with Bearer token authentication, path parameterization, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.15$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **Course Prerequisite Knowledge Graph & Remediation Lesson Library**, an **LMS Module Assignment Sub-Workflow tool**, and a strict typed JSON Output Parser emitting personalized study paths and custom practice exercises.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Validation (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/lms/quiz-submission"] --> FilterVal{"Filter Node<br>Validate Quiz Submission"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchTier{"Switch Node<br>Mastery Tier Routing"}
        SwitchTier -- "Score < 60% (At Risk)" --> SlackAdvisor["Slack Advisor Card<br>#academic-success"]
        SwitchTier -- "Score >= 60%" --> JSCognitiveEngine
        SlackAdvisor --> JSCognitiveEngine
    end

    subgraph PreProc ["Phase 2: Bloom's Taxonomy Cognitive Gap Engine (n8n Level 2)"]
        JSCognitiveEngine["JavaScript Code Node<br>- Map Missed Questions to Bloom's Level<br>- Identify Prerequisite Deficiencies<br>- Calculate Remedial Complexity Score"]
    end

    subgraph AgentCore ["Phase 3: Adaptive Pedagogy AI Agent (AI Agent Container)"]
        JSCognitiveEngine --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.15 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>Prerequisite Knowledge Graph & Lessons<br>(Similarity >= 0.78)"]
        AIAgent <--> AssignTool["Sub-Workflow Tool<br>Assign Dynamic LMS Learning Module"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict Adaptive Curriculum JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Canvas LMS REST API Integration (API Integration)"]
        JSONParser --> CanvasAPI["HTTP Request Node<br>Canvas LMS REST API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#edtech-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/lms/quiz-submission` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `submission_id`, `student_id`, `course_id`, `quiz_score_pct`, and `question_responses`. Reject malformed records with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by score: Output 0 (`ADVANCED_MASTERY_GT_85`), Output 1 (`COMPETENT_60_TO_84`), Output 2 (`AT_RISK_LT_60`).
* **Task 1.4: Notification**: Post alert to Slack `#academic-success` for at-risk students scoring $< 60\%$.

#### Phase 2: Cognitive Gap & Bloom's Taxonomy Analysis (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Evaluate concept gaps across cognitive difficulty levels:

```javascript
// n8n Level 2 Code Node: Bloom's Taxonomy Cognitive Gap Analyzer
const item = $input.first().json;

const responses = item.question_responses || [];
const missedConcepts = [];
let totalPointsPossible = 0;
let pointsEarned = 0;

responses.forEach(q => {
  totalPointsPossible += q.points_possible || 1;
  pointsEarned += q.points_earned || 0;
  if (q.points_earned < q.points_possible) {
    missedConcepts.push({
      concept_id: q.concept_id,
      concept_name: q.concept_name,
      blooms_level: q.blooms_taxonomy_level || 'UNDERSTANDING', // REMEMBERING, UNDERSTANDING, APPLYING, ANALYZING
      prerequisite_id: q.prerequisite_concept_id || 'PREREQ-BASE'
    });
  }
});

const calculatedScore = totalPointsPossible > 0 ? (pointsEarned / totalPointsPossible) * 100 : 0;
const requiresIntervention = calculatedScore < 60 || missedConcepts.some(c => c.blooms_level === 'APPLYING');

return [{
  json: {
    submission_id: item.submission_id,
    student_id: item.student_id,
    course_id: item.course_id,
    score_pct: Math.round(calculatedScore),
    missed_concepts_count: missedConcepts.length,
    missed_concepts: missedConcepts,
    requires_human_tutor: calculatedScore < 50,
    requires_adaptive_assignment: requiresIntervention
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_Human_Tutor_Escalation.json` when `requires_human_tutor` is true.

#### Phase 3: Canvas LMS REST API Integration (API Integration)
* **Task 3.1: RESTful Module Assignment**: Call Canvas LMS API (`PUT /api/v1/courses/{id}/modules/{module_id}/items`) with Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff).

#### Phase 4: Autonomous Adaptive Pedagogy AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.15$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.student_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **Course Prerequisite Knowledge Graphs, Pedagogical Explanations & Socratic Hints** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "student_id": { "type": "string" },
    "pedagogical_diagnosis": {
      "type": "string",
      "enum": ["READY_FOR_ADVANCED_EXTENSION", "REINFORCE_CORE_CONCEPTS", "URGENT_PREREQUISITE_REMEDIATION"]
    },
    "root_cause_conceptual_gap": { "type": "string" },
    "personalized_remedial_plan": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "step_number": { "type": "number" },
          "lesson_title": { "type": "string" },
          "resource_url": { "type": "string" },
          "estimated_study_minutes": { "type": "number" }
        },
        "required": ["step_number", "lesson_title", "estimated_study_minutes"]
      }
    },
    "custom_socratic_practice_question": { "type": "string" },
    "student_encouragement_feedback": { "type": "string" }
  },
  "required": [
    "student_id",
    "pedagogical_diagnosis",
    "root_cause_conceptual_gap",
    "personalized_remedial_plan",
    "custom_socratic_practice_question",
    "student_encouragement_feedback"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Python Recursion Diagnostic Deficit
```bash
curl -X POST "http://localhost:5678/webhook/lms/quiz-submission" \
  -H "Content-Type: application/json" \
  -d '{
    "submission_id": "SUB-CS101-9921",
    "student_id": "STU-88210",
    "course_id": "CS101_PYTHON",
    "question_responses": [
      {
        "concept_id": "CS-REC-01",
        "concept_name": "Base Case Identification in Recursion",
        "blooms_taxonomy_level": "APPLYING",
        "points_possible": 10,
        "points_earned": 2,
        "prerequisite_concept_id": "CS-STACK-FRAME"
      },
      {
        "concept_id": "CS-CALL-02",
        "concept_name": "Call Stack Memory Execution",
        "blooms_taxonomy_level": "UNDERSTANDING",
        "points_possible": 10,
        "points_earned": 3,
        "prerequisite_concept_id": "CS-MEM-01"
      }
    ]
  }'
```
* **Expected Outcome**: Filter passes; JavaScript calculates score = 25%; flags recursion and call stack deficits; AI Agent consults CS101 Knowledge Graph; diagnoses call stack misunderstanding; dynamically unlocks remedial module in Canvas.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 19: EDTECH ADAPTIVE LEARNING AGENT - GRADED RUBRIC                                        |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed submissions with HTTP 400       | [5 pts]             |
|    - Switch node routing by mastery tier + Slack advisor notification       | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node executing Bloom's cognitive gap analysis   | [8 pts]             |
|    - Prerequisite deficit scoring and human tutor escalation logic          | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (Tutor Escalation)      | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific Adaptive Pedagogical Tutor prompt| [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.15)                 | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - Course Prerequisite Knowledge Graph Vector RAG tool (threshold >= 0.78)| [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling LMS module unlock         | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling Canvas LMS API with Bearer Auth      | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #edtech-dlq                   | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: Canvas LMS API credentials must use n8n Credentials or `$env.CANVAS_TOKEN`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Student Privacy Leaks - FERPA)**: Personally identifiable student exam records must not be shared with unauthorized third-party services.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

