# Requirement Document: Custom GPT Design Course
## Topic 2: Understanding GPT Instructions (System Prompting) — Instruction Drafting

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2: Understanding GPT Instructions (System Prompting) — Instruction Drafting |
| **Course** | Custom GPT Design Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective

The main objective of this learning module is to guide trainees through writing precise GPT instructions that control Role, Scope, Tone, and Output Format, and validating behavioral consistency through structured testing.

#### 2.2 Learning Scope

* **In Scope:**
  * Drafting Role, Scope, Tone, and Output Format definitions.
  * Writing at least 3 explicit behavioral constraints.
  * Loading instructions into a working Custom GPT.
  * Testing behavior consistency across 5 varied user queries.
* **Out of Scope:**
  * Persona design (covered in Topic 3).
  * Knowledge file integration (covered in Topic 5).
  * Tool configuration (covered in Topic 6).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees must have:

* Access to a web browser (Chrome, Firefox, or Edge).
* A free OpenAI account (or equivalent) to build a Custom GPT.
* Completed the Topic 1 use case document.
* Basic understanding of what constitutes clear, unambiguous instructions.

---

### 4. Functional Requirements


| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| REQ-001 | Role Definition | The trainee shall define a clear GPT Role aligned with the Topic 1 use case. | High |
| REQ-002 | Scope Definition | The trainee shall define explicit boundaries of what the GPT can and cannot do. | High |
| REQ-003 | Tone Definition | The trainee shall define a consistent tone appropriate to the target audience. | Medium |
| REQ-004 | Output Format | The trainee shall define a specific output structure (e.g., bullet points, format rules). | Medium |
| REQ-005 | Constraints | The trainee shall define at least 3 explicit behavioral constraints. | High |
| REQ-006 | Testing | The trainee shall test the GPT against 5 varied queries and document consistency. | High |



---

### 5. Technical Requirements


| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| TR-001 | Instruction Loading | The instruction block must be correctly loaded into the GPT builder's system instructions field. |
| TR-002 | Test Coverage | Test queries must include at least one in-scope, one out-of-scope, one casual/informal, and one format-specific query. |
| TR-003 | Result Logging | Test results must be logged with Query, Expected Behavior, Observed Behavior, and Consistency status. |



---

### 6. Stakeholders and Personas


| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| Trainee / Prompt Engineer | Student | Needs to learn how to write precise, testable instructions that produce consistent GPT behavior. |
| Course Instructor | Evaluator | Needs to assess precision of instructions and behavior consistency across test cases. |



---

### 7. Assumptions & Constraints

* Assumption 1 (ASM-001): The trainee has a working GPT builder platform available for configuration.
* Assumption 2 (ASM-002): The Topic 1 use case document is finalized before instructions are drafted.
* Constraint 1 (CON-001): Instructions must remain within the character/token limits of the GPT builder platform.
* Constraint 2 (CON-002): Testing is limited to manual query submission (no automated test suite required).