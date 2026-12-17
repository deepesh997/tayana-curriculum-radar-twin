# Requirement Document: Prompt Engineering Hands-On Course
## Topic 6: AI-Driven Software Development Lifecycle (SDLC) Prompting

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - AI-Driven Software Development Lifecycle (SDLC) Prompting |
| **Course** | Project 5 - Prompt Engineering Hands-On Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 1, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide learners through using **ChatGPT** as a Virtual Software Developer. Learners will apply advanced technical prompting techniques—including Least-to-Most partitioning, logic reflection loops, and the **CRISPE** framework—to support the complete software development lifecycle, from user stories to working database schemas, secure API code (Python/JavaScript), Swagger documentation, and unit tests.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Designing advanced **development prompt templates** using the **CRISPE framework**:
        1. **Least-to-Most Decomposition Prompt:** Instructs ChatGPT to outline the development steps of a REST Web application first before generating code.
        2. **SQL Schema Prompt:** Generates database schemas (with correct keys, indexes, and constraints).
        3. **Controller Coding Prompt:** Generates CRUD endpoint controllers in Python (Flask/FastAPI) or JavaScript (Node.js/Express) following clean code guidelines.
        4. **Secure Reflection Prompt:** Commands ChatGPT to audit its own code for injections, null values, and parameter validation gaps, refactoring the output.
        5. **API Documentation Prompt:** Generates structured Swagger/OpenAPI documentation.
        6. **Unit Test Prompt:** Generates mock inputs and test code.
    *   Creating a **Software Requirement Document (SRD)** detailing schemas, architectures, and user stories.
    *   Compiling all prompt templates with parameter variables into a **Prompt Library**.
    *   Recording a **Loom video walkthrough** (minimum 3 minutes) presenting the prompt chain and showing a live run of the code review reflection in ChatGPT.
    *   Publishing all deliverables to a structured public **GitHub Repository**.
*   **Out of Scope:**
    *   Setting up live web server hosting or continuous integration (CI/CD) pipelines.
    *   Creating front-end user interfaces (HTML/CSS/JS layouts) or dashboards.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this project, learners must have:
*   An active internet connection and access to a web browser.
*   A free OpenAI account to access ChatGPT.
*   A free GitHub account.
*   A free Loom account (or screen recorder).
*   Completed Lessons 1 through 5 of the Prompt Engineering course.
*   Basic coding familiarity with Python or JavaScript and SQL query structure.

---

### 4. Functional Requirements

Below are the key functional requirements that the learner's project submission must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | SDLC Decomposition | The system (prompt) shall partition application development from database creation to router setups and unit testing. | High |
| **REQ-002** | CRISPE Syntax | The system (prompt) shall write coding queries using the CRISPE structure, setting clear style and parameters. | High |
| **REQ-003** | Schema Generation | The system (prompt) shall output SQL table scripts containing foreign/primary key bounds and constraints. | High |
| **REQ-004** | API Implementation | The system (prompt) shall generate backend route controllers handling CRUD endpoints. | High |
| **REQ-005** | Logic Auditing | The system (prompt) shall self-review drafted scripts for security exploits (SQL injection, XSS) and refactor code. | High |
| **REQ-006** | Test Suit Creation | The system (prompt) shall output unit test scripts matching controller configurations. | High |
| **REQ-007** | GitHub Submission | The learner shall upload the SRD, API docs, code repository, test cases, and Prompt Library to a public repository. | High |
| **REQ-008** | Loom Presentation | The learner shall record a Loom video showing a live demonstration of the secure reflection code reviews in ChatGPT. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Repository Structure | The GitHub repository must be named `prompt-engineering-developer` and contain: `README.md`, `software_requirement_document.md`, `api_documentation.md`, `code_repository/` (containing SQL and controller scripts), `test_cases.md`, and `prompt_library.md`. |
| **TR-002** | Code Standards | Generated code must follow DRY and SOLID principles and include docstrings detailing inputs, outputs, and parameters. |
| **TR-003** | Security Compliance | The reflection review prompt must scan for: SQL Injection, Cross-Site Scripting (XSS), and Unhandled Exception crashes. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Learner / Trainee** | Student | Needs a rigorous, hands-on coding task to learn automated schema design, secure code reviewing, and test case generation. |
| **Lead Developer** | Code Assessor | Needs to ensure AI-generated code is structured, safe to merge, and accompanied by OpenAPI documentation and unit tests. |

---

### 7. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a backend developer, I want to use Least-to-Most prompting, so that I can draft data models and database tables before writing controller endpoints. | **Given** a web app requirements list, **When** I run the Least-to-Most prompt, **Then** ChatGPT outlines the database tables first and gets approval before writing route logic. | High | `REQ-001`, `REQ-003` |
| **US-002** | As a lead developer, I want the bot to run secure reflection checks on its code, so that we block SQL injections and unhandled runtime errors. | **Given** a draft SQL search query controller, **When** I trigger reflection, **Then** ChatGPT refactors the code to use parameterized queries and try/catch error traps. | High | `REQ-005` |
| **US-003** | As a QA engineer, I want the bot to output Jest/PyTest unit tests, so that we can validate endpoint responses automatically. | **Given** an API router file, **When** I run the test generation prompt, **Then** ChatGPT outputs testing scripts with mock assert checks for 200 and 400 response codes. | High | `REQ-006` |

---

### 8. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The user's mock application uses standard relational SQL database schemas (e.g. SQLite, PostgreSQL) that ChatGPT understands.
*   **Constraint 1 (CON-001):** ChatGPT might truncate code if output sizes exceed boundaries. Prompt plans must instruct the model to write controllers file-by-file.
*   **Constraint 2 (CON-002):** The code repository contains working scripts. The student must verify compilation locally before git push.
*   **Constraint 3 (CON-003):** The GitHub repository must contain the prompt templates in raw text format so that assessors can test them.
