# Requirement Document: Prompt Engineering Hands-On Course
## Topic 7: Capstone: AI-Powered Business Automation & Decision Systems

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Capstone: AI-Powered Business Automation & Decision Systems |
| **Course** | Project 6 - Prompt Engineering Hands-On Course (Capstone) |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 1, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this Capstone module is to challenge learners to integrate all prompt engineering frameworks (RGCCO, CARE, ERA, CO-STAR, ToT, Q-GoT, Meta-Prompting) to automate strategic decision-making. Learners will construct a virtual decision agent, evaluate three Customer Relationship Management (CRM) vendors (Salesforce, HubSpot, and Zoho), run cost-benefit analyses, build roadmaps, design slide decks, and compile a lessons learned report.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Designing advanced **capstone prompt templates** using:
        1. **CO-STAR Framework:** Queries formatted with explicit Context, Objective, Style, Tone, Audience, and Response settings.
        2. **Meta-Prompting:** Prompts ChatGPT to act as a Prompt Engineer to generate specialized research agent prompts.
        3. **Quantitative Graph of Thoughts (Q-GoT):** Commands ChatGPT to run non-linear calculations comparing licensing costs and implementation durations, checking math steps.
    *   Creating a B2B **Business Proposal** analyzing CRM vendor alternatives (Salesforce, HubSpot, Zoho).
    *   Creating a **Decision Matrix** (Markdown table) scoring vendors against weighted business criteria.
    *   Creating a phased **Implementation Plan** containing a Markdown-compatible Gantt chart or timeline calendar.
    *   Creating an **Executive Presentation** in Markdown, formatted as slides separated by horizontal rules (`---`).
    *   Creating a **Lessons Learned Report** reflecting on LLM limits (hallucination, context drift, model degradation).
    *   Compiling all prompt templates with parameter variables into a **Prompt Portfolio**.
    *   Recording a **Loom video walkthrough** (minimum 4 minutes) explaining the portfolio architecture, showing slide decks, and executing a live prompt run.
    *   Publishing all deliverables to a public **GitHub Repository**.
*   **Out of Scope:**
    *   Purchasing, registering, or configuring real Salesforce, HubSpot, or Zoho licenses.
    *   Integrating live databases, software code, or server pipelines.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this project, learners must have:
*   An active internet connection and access to a web browser.
*   A free OpenAI account to access ChatGPT.
*   A free GitHub account.
*   A free Loom account (or screen recorder).
*   Completed Lessons 1 through 6 of the Prompt Engineering course.

---

### 4. Functional Requirements

Below are the key functional requirements that the learner's project submission must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Prompt Design | The learner shall apply the CO-STAR framework for all primary decision support templates. | High |
| **REQ-002** | Vendor Evaluation | The system (prompt) shall compare Salesforce, HubSpot, and Zoho CRM software across cost, scale, and timelines. | High |
| **REQ-003** | Auto Prompting | The system (prompt) shall execute Meta-Prompting to generate specialized sub-prompts. | High |
| **REQ-004** | Gantt Scheduling | The system (prompt) shall output a Markdown-compatible implementation calendar or Gantt timeline. | High |
| **REQ-005** | Slide Layout | The learner shall create an executive presentation where slides are structured using Markdown dividers (`---`). | High |
| **REQ-006** | Lessons Learned | The learner shall write a post-mortem report detailing context boundaries and degradation. | High |
| **REQ-007** | GitHub Submission | The learner shall upload the Portfolio, Decision Matrix, Proposal, Plan, Presentation, and Lessons Learned Report. | High |
| **REQ-008** | Loom Presentation | The learner shall record a Loom video showing a live demonstration of Q-GoT/Meta-prompting in ChatGPT. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Repository Structure | The GitHub repository must be named `prompt-engineering-capstone` and contain: `README.md`, `prompt_portfolio.md`, `decision_matrix.md`, `business_proposal.md`, `implementation_plan.md`, `executive_presentation.md`, and `lessons_learned_report.md`. |
| **TR-002** | Q-GoT Math | The Decision Matrix calculations must sum weights to 1.0 (100%). Scores must be mathematically verified in the chat thread. |
| **TR-003** | Slide Delimiters | The `executive_presentation.md` file must separate slides using standard markdown horizontal dividers (`---`). |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Learner / Trainee** | Student | Needs a comprehensive capstone challenge to integrate all structured prompting frameworks (CO-STAR, CARE, RGCCO, ERA, Q-GoT). |
| **Chief Executive Officer** | Enterprise Leader | Needs clear, risk-audited CRM recommendations and structured Gantt charts to approve budgets. |
| **Grading Assessor** | Course Instructor | Needs complete portfolios, math-audited decision matrices, and a walkthrough video to grade capstone capabilities. |

---

### 7. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a business analyst, I want to use CO-STAR prompting, so that I can draft professional business proposals that align with executive styles. | **Given** vendor requirements, **When** I run the CO-STAR proposal prompt, **Then** ChatGPT outputs a structured B2B proposal styled for a CEO. | High | `REQ-001`, `REQ-002` |
| **US-002** | As an operations lead, I want a Markdown-compatible Gantt chart, so that we can visualize project milestones clearly. | **Given** vendor setup times, **When** I run the Gantt prompt, **Then** ChatGPT outputs a markdown text chart representing tasks, phases, and milestones. | High | `REQ-004` |
| **US-003** | As an assessor, I want to check the slide formatting, so that I can verify the student can write presentations directly inside markdown. | **Given** `executive_presentation.md`, **When** I inspect the file, **Then** I find slide headers separated by standard `---` lines. | High | `REQ-005` |

---

### 8. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The learner uses a mock enterprise scenario (e.g. a B2B SaaS startup scaling to 150 sales agents) to justify the CRM licensing evaluations.
*   **Constraint 1 (CON-001):** Quantitative evaluations are subject to LLM math hallucinations. The Q-GoT prompt must instruct ChatGPT to print its step-by-step arithmetic verification.
*   **Constraint 2 (CON-002):** The Lessons Learned Report must cover attention limits (explaining how context length degradations affect prompt retention).
