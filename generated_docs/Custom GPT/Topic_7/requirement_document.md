# Requirement Document: Custom GPT Design Course
## Topic 7: Constraints, Safety & Guardrails — Safety Design

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_7/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_7/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_7/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7: Constraints, Safety & Guardrails — Safety Design |
| **Course** | Custom GPT Design Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective

The main objective of this learning module is to guide trainees through designing guardrails for out-of-scope queries and sensitive information, writing polite fallback/refusal responses, and validating safety compliance against prohibited and ambiguous questions.

#### 2.2 Learning Scope

* **In Scope:**
  * Defining guardrails for out-of-scope queries.
  * Defining guardrails for sensitive information handling.
  * Writing polite, clear fallback/refusal responses.
  * Integrating guardrails into GPT instructions.
  * Testing prohibited and ambiguous questions.
* **Out of Scope:**
  * Legal/regulatory compliance certification (beyond course-level guidance).
  * Automated red-teaming tooling (manual testing only).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees must have:

* Access to a web browser (Chrome, Firefox, or Edge).
* A working Custom GPT with tool governance from Topic 6.
* Basic understanding of data sensitivity and organizational risk.

---

### 4. Functional Requirements


| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| REQ-001 | Out-of-Scope Guardrails | The trainee shall define topics/categories the GPT must never address. | High |
| REQ-002 | Sensitive Data Guardrails | The trainee shall define categories of sensitive data the GPT must never disclose. | High |
| REQ-003 | Refusal Responses | The trainee shall draft at least 3 polite, clear refusal response templates. | High |
| REQ-004 | Guardrail Integration | The trainee shall integrate guardrails into the GPT's instruction block. | Medium |
| REQ-005 | Prohibited Question Testing | The trainee shall test at least 2 clearly prohibited questions. | High |
| REQ-006 | Ambiguous Question Testing | The trainee shall test 1–2 ambiguous/borderline questions. | Medium |



---

### 5. Technical Requirements


| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| TR-001 | Guardrail Documentation | Guardrail rules must be documented in guardrail_rules.md. |
| TR-002 | Refusal Tone Verification | All refusal responses must be reviewed for politeness and clarity. |
| TR-003 | Test Result Logging | Prohibited and ambiguous test results must be logged with observed refusal behavior. |



---

### 6. Stakeholders and Personas


| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| Trainee / Safety Designer | Student | Needs to learn how to prevent unsafe, non-compliant, or incorrect GPT responses through guardrails. |
| Course Instructor | Evaluator | Needs to assess safety compliance and quality of refusal responses. |



---

### 7. Assumptions & Constraints

* Assumption 1 (ASM-001): The trainee has identified realistic sensitive-data categories relevant to the GPT's use case.
* Assumption 2 (ASM-002): Prohibited and ambiguous test questions are representative of real-world misuse attempts.
* Constraint 1 (CON-001): Guardrails must not be so broad that they block legitimate in-scope requests.
* Constraint 2 (CON-002): Refusal behavior must remain consistent with the persona defined in Topic 3.