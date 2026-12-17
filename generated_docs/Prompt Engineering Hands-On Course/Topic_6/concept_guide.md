# Concept Guide: Prompt Engineering Hands-On Course
## Topic 6: AI-Driven Software Development Lifecycle (SDLC) Prompting

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/test_plan.md)

---

### Overview

Large Language Models (LLMs) have become core productivity partners in software engineering. When guided by structured prompts, tools like ChatGPT can generate code, write SQL queries, debug logic failures, document APIs, and draft test cases. However, writing code using naive, unstructured prompts (e.g., "write an API for a task manager") often generates buggy, insecure, or hard-to-maintain files.

To use ChatGPT as an advanced **AI Software Development Assistant**, prompt engineers must master structured SDLC prompt architectures. This concept guide explains advanced prompting frameworks—including Least-to-Most decomposition, code reflection, logic verification, and the **CRISPE** framework—required to generate clean, secure, and production-ready software deliverables.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Apply** Least-to-Most prompting to break down complex code architectures.
2. **Deconstruct** and design prompts using the B2B **CRISPE** framework.
3. **Execute** Code Reflection prompting to diagnose security vulnerabilities and optimize logic.
4. **Structure** prompt chains to automatically write matching SQL tables, API controllers, and test assertions.
5. **Formulate** standard B2B developer assets: Software Requirement Documents (SRDs), API specs, and QA test cases.

---

### 1. The LLM Software Assistant Architecture

LLMs are highly proficient at code generation because programming languages have strict syntax rules and structural patterns. However, standard LLMs generate code linearly, which can lead to logical drift or structural compilation failures if the task is too broad.
- **Decomposition is Key:** Rather than asking the model to write a full application at once, prompt engineers treat the model as a sequential development partner, breaking the project into phases corresponding to the standard Software Development Lifecycle (SDLC):

```mermaid
graph TD
    Gather[1. Gather Requirements] --> UserStories[2. Generate User Stories]
    UserStories --> DBDesign[3. Design Database SQL Schemas]
    DBDesign --> Endpoints[4. Design API Endpoint Specs]
    Endpoints --> CodeGen[5. Generate Controller Code]
    CodeGen --> Audit[6. Code Review & Refactor]
    Audit --> TestGen[7. Generate Unit Test Cases]
```

---

### 2. Advanced Software Prompting Techniques

Trainees must master four primary prompt engineering techniques designed specifically for software engineering workflows.

#### 2.1 Least-to-Most Prompting
Least-to-Most prompting is a technique where a complex problem is first broken down into a series of simpler sub-problems, and then those sub-problems are solved sequentially, starting from the least complex to the most complex. The solution of the previous sub-problem is fed as input context for the next prompt.
*   **Why it works:** It prevents the model's output buffer from running out of tokens and ensures each component of the software (e.g., the database model, the routing file, the controller logic) receives maximum attention.

#### 2.2 The CRISPE Framework
The **CRISPE** framework is a comprehensive prompt layout optimized for technical and software development tasks:

| Component | Description | Application in Coding |
| :--- | :--- | :--- |
| **C**apacity & Role | The expert persona or role the AI should adopt. | "Act as a Senior Backend Engineer specializing in Node.js." |
| **R**ecipient | The target audience who will read or evaluate the output. | "The output is for a junior developer to study." |
| **I**nstruction | The core task the AI must execute. | "Write a REST API controller using Express to update user profiles." |
| **S**tyle | The tone, style guidelines, or patterns to apply. | "Follow SOLID and DRY design principles. Use ES6 syntax." |
| **P**arameter | Strict technical constraints (e.g. frameworks, database keys, inputs). | "Provide code in JavaScript. Restrict inputs to JSON. Keep under 100 lines." |
| **E**valuation | Requesting alternative paths or feedback mechanisms. | "Suggest 2 alternative ways to handle database connections." |

#### 2.3 Code Reflection and Logic Auditing
AI-generated code regularly contains minor logic errors or security flaws (e.g. SQL injection, unhandled null values). **Reflection prompting** instructs the model to inspect its own draft code and generate a corrected version.
*   **Example Prompt:** *"Review the Node.js controller below. Identify 2 security flaws (such as SQL injection risks) and output a refactored, secure version."*

#### 2.4 Prompt Chaining for Database and API Integration
By chaining prompts, the output variables of one design phase automatically construct the next phase. For example:
- **Prompt 1:** Generate database SQL schemas.
- **Prompt 2:** Take the SQL schemas from Prompt 1 and write the corresponding REST API endpoint controller logic.
- **Prompt 3:** Take the controller logic from Prompt 2 and generate a list of Jest unit tests.

---

### 3. SDLC Deliverables

Trainees compile five core software engineering deliverables:

1.  **Software Requirement Document (SRD):** A markdown document outlining the system overview, user scope, database models, and target functional user stories.
2.  **API Documentation:** A detailed specification sheet outlining endpoints (e.g. `POST /api/v1/tasks`), request payloads, response bodies, and error codes.
3.  **Code Repository Portfolio:** Clean Python or JavaScript code implementing the REST controllers and SQL schema generation scripts.
4.  **Test Cases Document:** A structured QA matrix detailing test case descriptions, input mock payloads, execution steps, and assertion checkpoints.
5.  **Prompt Library:** The collection of CRISPE and Least-to-Most prompt templates utilized.

---

### 4. Glossary of Software Prompting Terms

| Term | Definition |
| :--- | :--- |
| **Least-to-Most** | Breaking a complex programming problem into simpler sub-tasks and executing sequentially. |
| **CRISPE** | Prompting structure mapping **C**apacity, **R**ecipient, **I**nstruction, **S**tyle, **P**arameter, and **E**valuation. |
| **SQL Injection** | A code injection vulnerability where malicious SQL statements are executed in a database entry field. |
| **DRY Principle** | "Don't Repeat Yourself" - a software development principle aiming to reduce repetition of patterns. |
| **SOLID Principles** | Five design principles of object-oriented programming to make software designs understandable and maintainable. |
| **RACI Matrix** | Responsibility assignment matrix mapping who is **R**esponsible, **A**ccountable, **C**onsulted, and **I**nformed. |

---

### 5. References
*   [Least-to-Most Prompting Enables Complex Reasoning (Google Research)](https://arxiv.org/abs/2205.10625)
*   [OpenAI Developer Guide: Prompt Engineering for Code Generation](https://platform.openai.com/docs/guides/prompt-engineering)
*   [SOLID Principles and Clean Code Guidelines](https://clean-code-developer.com/)
*   [RESTful API Design Standards and Best Practices](https://swagger.io/resources/open-api/)
