# Requirement Document: Prompt Engineering Hands-On Course
## Topic 2: Prompt Engineering Foundations & Structured Frameworks

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Prompt Engineering Foundations & Structured Frameworks |
| **Course** | Project 1 - Prompt Engineering Hands-On Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide learners through designing, testing, and refining a library of high-quality marketing prompt templates using **ChatGPT**. Learners will apply structured prompt engineering techniques to generate standard marketing copy, evaluate output quality, and deliver their project via a public GitHub repository and a recorded video presentation.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Setting up an account on the free tier of ChatGPT.
    *   Designing and testing prompt templates for **6 distinct content types**:
        1. Blog Posts
        2. LinkedIn Posts
        3. Email Campaigns
        4. Instagram Captions
        5. YouTube Video Scripts
        6. Product Descriptions
    *   Applying **6 distinct prompt engineering techniques**:
        1. Zero-Shot
        2. One-Shot
        3. Few-Shot
        4. Role Prompting
        5. Style Transfer
        6. RGCCO Framework (Role, Goal, Context, Constraints, Output)
    *   Creating a **Prompt Library** containing the optimized prompt templates (with parameterized variables in brackets, e.g., `[Insert Topic]`).
    *   Creating a **Generated Content Portfolio** containing the final raw outputs from ChatGPT.
    *   Creating a **Before vs After Quality Comparison** table comparing un-optimized ("before") and optimized ("after") prompt outputs based on relevance, tone, formatting, and length.
    *   Creating a **Prompt Improvement Report** documenting the optimization steps and lessons learned.
    *   Recording a **Loom video walkthrough** (minimum 3 minutes) demonstrating prompt execution and explaining the prompt engineering rationale.
    *   Publishing all deliverables to a structured public **GitHub Repository**.
*   **Out of Scope:**
    *   Programming custom scripts or using paid developer APIs (e.g., Python OpenAI SDK, langchain).
    *   Fine-tuning models on proprietary datasets.
    *   Using local LLMs or open-source local hosting software (e.g., Ollama, Llama.cpp).

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this project, learners must have:
*   An active internet connection and access to a web browser.
*   A free OpenAI account to access ChatGPT.
*   A free GitHub account to publish the assignment.
*   A free Loom account (or alternative screen recorder) to create the project walkthrough video.

---

### 4. Functional Requirements

Below are the key functional requirements that the learner's project submission must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | ChatGPT Setup | The learner shall register and access the ChatGPT web interface for prompt execution. | High |
| **REQ-002** | Prompt Engineering | The learner shall design, execute, and refine prompts for the 6 target content types using the 6 designated techniques. | High |
| **REQ-003** | Prompt Library | The learner shall document the optimized prompts as reusable templates with variables highlighted in brackets. | High |
| **REQ-004** | Output Portfolio | The learner shall compile the final generated text outputs corresponding to the optimized prompts. | High |
| **REQ-005** | Quality Comparison | The learner shall create a comparison matrix evaluating outputs before and after prompt optimization (scale 1-5). | High |
| **REQ-006** | Improvement Report | The learner shall write a report explaining the optimization rationale, target techniques used, and outcomes for each content type. | High |
| **REQ-007** | GitHub Publication | The learner shall push all markdown files and documentation to a public GitHub repository. | High |
| **REQ-008** | Loom Presentation | The learner shall record and submit a Loom video explaining the prompt design and demonstrating a live run in ChatGPT. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Repository Structure | The GitHub repository must have a clean folder layout, including a root `README.md`, `prompt_library.md`, `generated_content.md`, and `improvement_report.md`. |
| **TR-002** | Markdown Standards | All documentation files must use GitHub Flavored Markdown (GFM) including headers, tables for comparison matrices, and code blocks for prompt text. |
| **TR-003** | Variable Syntax | Reusable prompt templates in the library must use bracketed text variables, e.g., `[Insert Keyword]` or `[Insert Brand Voice]`, to indicate placeholders. |
| **TR-004** | Video Accessibility | The submitted Loom link must be set to public or shared-access to allow course assessors to view the walkthrough without requiring login credentials. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Learner / Trainee** | Student | Needs a clear, actionable pathway to learn and demonstrate prompt engineering skills, validating their competence through a tangible portfolio. |
| **Grading Instructor** | Assessor | Needs structured, standardized deliverables (GitHub repository, comparison tables, Loom explanation) to efficiently and objectively grade the learner's performance. |
| **Marketing Manager** | Industry Employer | Needs reassurance that the learner can use AI tools constructively to write structured, on-brand B2B/B2C copy, avoiding generic outputs. |

---

### 7. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a marketing student, I want to learn prompt engineering frameworks like RGCCO, so that I can generate professional-grade marketing copy instead of generic outputs. | **Given** a content generation task, **When** I apply the RGCCO framework in ChatGPT, **Then** the output matches my target brand, constraints, and format. | High | `REQ-002`, `REQ-003` |
| **US-002** | As a grading instructor, I want to see a clear before-and-after quality comparison, so that I can measure the learner's actual prompt optimization skills. | **Given** the final submission files, **When** I open the comparison report, **Then** I see a structured evaluation table grading relevance, tone, formatting, and length on a 1-5 scale. | High | `REQ-005`, `REQ-006` |
| **US-003** | As an assessor, I want a Loom video walkthrough showing a live run, so that I can confirm the learner's practical understanding of ChatGPT prompt manipulation. | **Given** a student submission, **When** I play the Loom video, **Then** I see the learner explaining their prompt templates and running them live in the ChatGPT UI. | High | `REQ-008` |

---

### 8. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The free web tier of ChatGPT remains operational and accessible during the timeline of the course.
*   **Constraint 1 (CON-001):** Large Language Models are non-deterministic, meaning identical inputs can produce slightly different wording. Grading criteria must focus on prompt design structure and text quality metrics rather than exact phrase matches.
*   **Constraint 2 (CON-002):** Free Loom accounts limit recordings to 5 minutes. The learner must pace their video explanation to fit within this duration while still showing a live run and explaining key parameters.
*   **Constraint 3 (CON-003):** The GitHub repository must remain public so that course supervisors and external grading systems can access the markdown pages.
