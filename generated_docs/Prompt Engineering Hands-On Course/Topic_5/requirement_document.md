# Requirement Document: Prompt Engineering Hands-On Course
## Topic 5: AI-Assisted Research & Knowledge Verification Architectures

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - AI-Assisted Research & Knowledge Verification Architectures |
| **Course** | Project 4 - Prompt Engineering Hands-On Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 1, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide learners through using **ChatGPT** as a secure, factual research partner. Learners will apply advanced knowledge-grounding and self-correcting techniques—such as Generated Knowledge Prompting, the Chain of Verification (CoVe), and the **ERA** framework—to analyze competing technologies, identify latent biases, and draft structured executive research reports.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Designing advanced **research prompt templates** utilizing:
        1. **Generated Knowledge Prompting:** Commands ChatGPT to act as a Research Librarian, gathering baseline historical facts and tech specifications prior to drafting.
        2. **ERA Research Prompt:** Structures the technical analysis request using the **Expectation, Role, Action** framework.
        3. **Chain of Verification (CoVe) Prompts:** Enforces a 4-step auditing cycle (Drafting, Verification Question formulation, independent Question-answering, and Final Correction compilation).
        4. **Assumption Audit Prompt:** Prompts ChatGPT to identify 3 latent assumptions in the technology comparison.
    *   Creating a **Research Report** detailing container hosting options (e.g. Docker, Kubernetes, AWS Fargate).
    *   Creating an **Executive Summary** synthesizing the core recommendations for stakeholders.
    *   Creating a **Comparison Matrix** (Markdown table) comparing technologies across standardized categories (Cost, Scalability, Operations, Support).
    *   Compiling all prompt templates with parameter variables into **Prompt Documentation**.
    *   Recording a **Loom video walkthrough** (minimum 3 minutes) presenting the research and running a live CoVe loop in ChatGPT.
    *   Publishing all deliverables to a structured public **GitHub Repository**.
*   **Out of Scope:**
    *   Writing backend software code or automated scraping scripts.
    *   Deploying real container networks or managing cloud hosting infrastructure.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this project, learners must have:
*   An active internet connection and access to a web browser.
*   A free OpenAI account to access ChatGPT.
*   A free GitHub account.
*   A free Loom account (or screen recorder).
*   Completed Lessons 1 through 4 of the Prompt Engineering course.

---

### 4. Functional Requirements

Below are the key functional requirements that the learner's project submission must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Knowledge Grounding | The system (prompt) shall generate verified background facts about a technology topic before drafting reports. | High |
| **REQ-002** | ERA Prompting | The system (prompt) shall format tech comparison queries using the ERA framework. | High |
| **REQ-003** | Fact Verification | The system (prompt) shall execute the CoVe cycle: drafting, creating auditing questions, answering, and correcting the text. | High |
| **REQ-004** | Bias Identification | The system (prompt) shall analyze comparison texts to list 3 hidden assumptions. | High |
| **REQ-005** | Matrix Comparison | The learner shall construct a markdown table comparing technologies across uniform parameters. | High |
| **REQ-006** | GitHub Submission | The learner shall upload the Research Report, Executive Summary, Matrix, and Prompt Documentation to a public repository. | High |
| **REQ-007** | Loom Presentation | The learner shall record a Loom video showing a live demonstration of the CoVe process in ChatGPT. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Repository Structure | The GitHub repository must be named `prompt-engineering-researcher` and contain: `README.md`, `research_report.md`, `executive_summary.md`, `comparison_matrix.md`, and `prompt_documentation.md`. |
| **TR-002** | CoVe Audit Trail | The `research_report.md` file must detail the exact verification questions formulated during the CoVe cycle and the corresponding corrected statements. |
| **TR-003** | Standardized Matrix | The comparison matrix must compare technologies across at least 4 uniform columns: Technology, Scalability, Setup Complexity, and Cost Model. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Learner / Trainee** | Student | Needs to learn how to mitigate AI hallucinations, cross-check metrics, and verify data sources programmatically. |
| **Research Analyst** | Technology Advisor | Needs to compile reports comparing technical stacks without introducing errors or bias. |
| **Grading Assessor** | Course Instructor | Needs to verify the student's audit trail, including verification questions and correct answers. |

---

### 7. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a research analyst, I want to use Generated Knowledge prompting, so that the AI's final report is grounded in compiled facts rather than statistical guesses. | **Given** a tech comparison query, **When** I first prompt for background specs, **Then** ChatGPT generates a fact sheet that is referenced in the final report. | High | `REQ-001` |
| **US-002** | As a grading assessor, I want to see the CoVe audit steps, so that I can confirm the student knows how to write self-correcting prompt loops. | **Given** the research report, **When** I look at the verification section, **Then** I see the baseline draft, the verification questions, the verified facts, and the final edit. | High | `REQ-003` |
| **US-003** | As a technology advisor, I want the bot to identify hidden assumptions in the report, so that our strategic recommendations remain unbiased. | **Given** a drafted comparison, **When** I run the assumption prompt, **Then** ChatGPT lists 3 hidden assumptions and explains their potential impact. | High | `REQ-004` |

---

### 8. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The technology topic selected by the learner has ample documentation available in ChatGPT's pre-trained knowledge base.
*   **Constraint 1 (CON-001):** Since ChatGPT's training data has a knowledge cutoff, the research report must explicitly state the timeline boundaries of the data (e.g. "As of 2026...").
*   **Constraint 2 (CON-002):** The verification questions must be written by the model to demonstrate autonomous logic auditing.
*   **Constraint 3 (CON-003):** All repository files must use clean markdown structures to allow clear viewing on GitHub.
