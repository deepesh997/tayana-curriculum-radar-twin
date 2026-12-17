# Requirement Document: Prompt Engineering Hands-On Course
## Topic 4: Business Consultation Prompting & Analytical Reasoning Frameworks

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - Business Consultation Prompting & Analytical Reasoning Frameworks |
| **Course** | Project 3 - Prompt Engineering Hands-On Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 1, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide learners through using **ChatGPT** as a Virtual Business Consultant to diagnose complex corporate bottlenecks, evaluate strategic alternatives, and draft actionable execution plans. Learners will apply advanced reasoning techniques—such as Chain of Thought (CoT), Tree of Thoughts (ToT), Graph of Thoughts (GoT), Self-Consistency, and the **APEX** framework—delivering their project via a public GitHub repository and a recorded walkthrough presentation.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Designing advanced **analytical prompt templates** based on the **APEX framework**:
        1. **Assess & Pinpoint Prompt:** Prompts ChatGPT to act as a Senior B2B Consultant, performing SWOT/root-cause analysis using **Chain of Thought** to diagnose a business case bottleneck.
        2. **Evaluate (ToT) Prompt:** Prompts ChatGPT to generate **3 competitive strategic options**, evaluate them, and support backtracking to find the optimal solution.
        3. **Execute (Roadmap & Risks) Prompt:** Prompts ChatGPT to build a 12-month implementation timeline and a risk mitigation registry.
    *   Creating a **Business Analysis Report** documenting requirements, baseline metrics, problem diagnoses, and final strategic recommendations.
    *   Creating a **Weighted Decision Matrix** (Markdown table) evaluating solutions against criteria (e.g. Cost, Speed, Impact) where weights sum to 100% or 1.0.
    *   Compiling all prompt templates with parameter variables into a **Prompt Collection**.
    *   Recording a **Loom video walkthrough** (minimum 3 minutes) presenting the case study diagnostics and demonstrating a live ToT or GoT evaluation in ChatGPT.
    *   Publishing all deliverables to a structured public **GitHub Repository**.
*   **Out of Scope:**
    *   Writing backend software code or database connectors.
    *   Creating actual financial balance sheets, tax audits, or corporate budgets.
    *   Executing operational management or HR hiring for the target case study company.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this project, learners must have:
*   An active internet connection and access to a web browser.
*   A free OpenAI account to access ChatGPT.
*   A free GitHub account.
*   A free Loom account (or screen recorder).
*   Completed Lesson 1, Lesson 2, and Lesson 3 of the Prompt Engineering course.

---

### 4. Functional Requirements

Below are the key functional requirements that the learner's project submission must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Diagnostic Prompting | The system (prompt) shall perform root-cause analysis ( SWOT/Fishbone) on a business case study using CoT. | High |
| **REQ-002** | Alternative Solution | The system (prompt) shall generate exactly 3 competitive strategic solutions using Tree of Thoughts (ToT). | High |
| **REQ-003** | Strategic Evaluation | The system (prompt) shall score alternatives in a decision matrix with weighted criteria scoring. | High |
| **REQ-004** | Execution Roadmap | The system (prompt) shall construct a phased 12-month timeline detailing milestones and risk logs. | High |
| **REQ-005** | Prompt Collection | The learner shall register all prompt templates as parameter-driven templates in a collection. | High |
| **REQ-006** | GitHub Submission | The learner shall organize the Business Report, Prompt Collection, Decision Matrix, and Roadmap in a public GitHub repository. | High |
| **REQ-007** | Loom Presentation | The learner shall submit a Loom video showing a live run of the decision-making prompts in ChatGPT. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Repository Structure | The GitHub repository must be named `prompt-engineering-consultant` and contain: `README.md`, `business_analysis_report.md`, `prompt_collection.md`, `decision_matrix.md`, and `implementation_roadmap.md`. |
| **TR-002** | Matrix Formula | The weighted score formula inside the decision matrix must be mathematically sound: `Weighted Score = Raw Score (1-10) * Criteria Weight (%)`. |
| **TR-003** | Planning Prompting | The Roadmap generation prompt must use a planning structure: forcing the model to outline task phases before writing descriptions. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Learner / Trainee** | Student | Needs an advanced case study to master non-linear reasoning frameworks (ToT, GoT, Self-Consistency) to solve unstructured business problems. |
| **Management Consultant** | Advisor | Needs to automate requirement synthesis, diagnostic modeling, and roadmap generation to increase project delivery speeds. |
| **Grading Assessor** | Course Instructor | Needs complete decision logs and a walkthrough video to grade analytical prompting structure, logic validation, and reasoning constraints. |

---

### 7. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a business consultant, I want to use Tree of Thoughts prompts, so that I can generate three separate strategic paths and systematically evaluate their trade-offs. | **Given** a retail scaling problem, **When** I run the ToT prompt, **Then** ChatGPT outputs 3 distinct paths (e.g. e-commerce focus, store expansion, franchise model) and scores their pros and cons. | High | `REQ-002` |
| **US-002** | As an operations advisor, I want the bot to format a risk registry, so that our management team can see probability, impact, and mitigation steps for the roadmap. | **Given** the recommended solution, **When** I run the risk prompt, **Then** ChatGPT outputs a table containing Risk Event, Probability (Low/Med/High), Impact, and Mitigation. | High | `REQ-004` |
| **US-003** | As an assessor, I want to verify the logic of the weighted decision matrix, so that I can confirm the student is using the AI to perform correct mathematics. | **Given** the `decision_matrix.md` file, **When** I review the weights column, **Then** the sum of all weights equals exactly 100% (or 1.0). | High | `REQ-003` |

---

### 8. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The business case study used by the learner provides sufficient baseline quantitative data (e.g. revenues, conversion rates, customer retention) to allow mathematical analysis.
*   **Constraint 1 (CON-001):** ChatGPT's default output token limits might truncate long reports. The implementation guide must instruct learners on "planning prompts" to generate the report section-by-section.
*   **Constraint 2 (CON-002):** The decision matrix must use standardized criteria (e.g. ROI, Risk, Execution Speed, Capital Required) to ensure consistent comparison.
