# Requirement Document: Custom GPT Design Course
## Topic 11: Internal Knowledge Assistant GPT

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 11: Internal Knowledge Assistant GPT |
| **Course** | Custom GPT Design Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective

The main objective of this learning module is to guide trainees through building a Custom GPT that provides accurate, reliable answers strictly based on internal documentation, reducing dependency on HR/Operations teams while maintaining compliance.

#### 2.2 Learning Scope

* **In Scope:**
  * Gathering at least 2 knowledge files (policy document, FAQ/process guide).
  * Building an instruction block enforcing strict document-grounding.
  * Adding refusal and source-citation rules.
  * Testing fully covered, partially covered, and uncovered scenarios.
* **Out of Scope:**
  * Live HR system integration or ticketing automation.
  * Multi-department routing (covered conceptually in Topic 13).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees must have:

* Access to a web browser (Chrome, Firefox, or Edge).
* A free OpenAI account (or equivalent) to build a Custom GPT.
* At least one policy document and one FAQ/process guide available for upload.
* Completed Topics 1–10 of the course.

---

### 4. Functional Requirements


| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| REQ-001 | Knowledge File Preparation | The trainee shall gather and clean at least 2 knowledge files. | High |
| REQ-002 | Role & Scope Definition | The agent shall be scoped as an Internal Company Knowledge Assistant answering only from uploaded documents. | High |
| REQ-003 | Refusal Behavior | The agent shall refuse politely for unknown or out-of-scope topics. | High |
| REQ-004 | Source Referencing | The agent shall reference document sections in bold where applicable. | Medium |
| REQ-005 | Coverage Testing | The trainee shall test fully covered, partially covered, and uncovered questions. | High |



---

### 5. Technical Requirements


| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| TR-001 | Document Structure | Knowledge files must be clearly sectioned with headings for reliable retrieval. |
| TR-002 | Constraint Enforcement | No personal opinions, no external knowledge, no speculative answers must be enforced in instructions. |
| TR-003 | Test Logging | Test results must be recorded in test_results.md. |



---

### 6. Stakeholders and Personas


| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| Trainee / GPT Builder | Student | Needs to learn how to build a strictly document-grounded assistant for internal use. |
| Employees (End Users) | Business User | Need fast, accurate answers to policy and process questions without contacting HR/Operations directly. |



---

### 7. Assumptions & Constraints

* Assumption 1 (ASM-001): Uploaded policy documents represent the current, approved version of company policy.
* Assumption 2 (ASM-002): The trainee has access to representative internal-style documents for testing purposes.
* Constraint 1 (CON-001): The GPT must never use external/general knowledge to answer policy questions.
* Constraint 2 (CON-002): Refusal responses must remain polite and consistent across all out-of-scope tests.