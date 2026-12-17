# Requirement Document: Custom GPT Design Course
## Topic 10: Capstone – End-to-End Custom GPT Design — Build & Present a Custom GPT

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_10/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_10/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_10/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10: Capstone – End-to-End Custom GPT Design — Build & Present a Custom GPT |
| **Course** | Custom GPT Design Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective

The main objective of this learning module is to guide trainees through consolidating all prior course concepts — use case, instructions, persona, flow, knowledge, tools, guardrails, testing, and evaluation — into one complete, working Custom GPT, and presenting it via a live demo with clear design rationale.

#### 2.2 Learning Scope

* **In Scope:**
  * Consolidating deliverables from Topics 1–9.
  * Building a complete Custom GPT with instructions, persona, knowledge/tools, and guardrails.
  * Running end-to-end testing across normal, edge-case, and guardrail scenarios.
  * Preparing and recording a demo presentation.
* **Out of Scope:**
  * Public deployment/publishing (covered in Topic 12).
  * Multi-GPT orchestration (covered in Topic 13).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees must have:

* Access to a web browser (Chrome, Firefox, or Edge).
* Completed all deliverables from Topics 1–9.
* A free OpenAI account (or equivalent) and a free Loom account (or any screen recorder).

---

### 4. Functional Requirements


| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| REQ-001 | Deliverable Consolidation | The trainee shall consolidate all deliverables from Topics 1–9. | High |
| REQ-002 | Complete GPT Build | The trainee shall build a single GPT combining instructions, persona, knowledge/tools, and guardrails. | High |
| REQ-003 | End-to-End Testing | The trainee shall test a normal request, an edge case, and a guardrail scenario. | High |
| REQ-004 | Demo Script | The trainee shall prepare a demo script covering problem, users, and design rationale. | Medium |
| REQ-005 | Demo Recording | The trainee shall record a 4–6 minute demo video of the working GPT. | High |



---

### 5. Technical Requirements


| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| TR-001 | Combined Instruction Block | The final GPT must include a single, non-conflicting instruction set covering all prior components. |
| TR-002 | Test Log | End-to-end test results must be logged in capstone_test_log.md. |
| TR-003 | Video Accessibility | The demo video sharing must be set to "Anyone with the link can view." |



---

### 6. Stakeholders and Personas


| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| Trainee / Custom GPT Architect | Student | Needs to demonstrate end-to-end mastery by building and presenting a complete, working Custom GPT. |
| Course Instructor | Evaluator | Needs to assess end-to-end completeness, real-world usefulness, and design rationale. |



---

### 7. Assumptions & Constraints

* Assumption 1 (ASM-001): All Topic 1–9 deliverables are finalized and consistent with one another before consolidation.
* Assumption 2 (ASM-002): The trainee has access to a screen recording tool for the demo.
* Constraint 1 (CON-001): The demo video must be time-boxed to 4–6 minutes.
* Constraint 2 (CON-002): Conflicting rules introduced during consolidation must be resolved and retested before final submission.