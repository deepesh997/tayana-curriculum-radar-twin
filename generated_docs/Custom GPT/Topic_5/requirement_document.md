# Requirement Document: Custom GPT Design Course
## Topic 5: Using Knowledge Files (RAG Basics) — Knowledge Integration

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5: Using Knowledge Files (RAG Basics) — Knowledge Integration |
| **Course** | Custom GPT Design Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective

The main objective of this learning module is to guide trainees through integrating knowledge files into a Custom GPT, configuring instructions to prioritize file content over general knowledge, and validating accuracy against factual and misleading questions.

#### 2.2 Learning Scope

* **In Scope:**
  * Preparing and uploading at least one knowledge file.
  * Modifying instructions to prioritize knowledge file content.
  * Adding anti-hallucination and source-citation rules.
  * Testing fully covered, partially covered, uncovered, and misleading questions.
* **Out of Scope:**
  * Tool-based data retrieval (covered in Topic 6).
  * Multi-document conflict resolution processes beyond basic cleanup.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees must have:

* Access to a web browser (Chrome, Firefox, or Edge).
* A working Custom GPT with flow design from Topic 4.
* At least one source document (policy, FAQ, or process guide) available for upload.

---

### 4. Functional Requirements


| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| REQ-001 | File Preparation | The trainee shall prepare a clean, well-structured knowledge file. | High |
| REQ-002 | File Upload | The trainee shall upload the knowledge file to the GPT's Knowledge section. | High |
| REQ-003 | Priority Instruction | The trainee shall add an instruction prioritizing knowledge file content over general knowledge. | High |
| REQ-004 | Anti-Hallucination Rule | The trainee shall add a rule preventing fabrication of unsupported facts. | High |
| REQ-005 | Source Citation | The trainee shall add a rule requiring source referencing in responses. | Medium |
| REQ-006 | Coverage Testing | The trainee shall test fully covered, partially covered, uncovered, and misleading questions. | High |



---

### 5. Technical Requirements


| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| TR-001 | File Format | Knowledge files must be clean, sectioned, and free of scanned-image-only content. |
| TR-002 | Retrieval Verification | Responses to covered questions must be verified against the actual source document. |
| TR-003 | Q&A Logging | Test results must be logged in test_qa_results.md with Question, Expected Answer, Actual Answer, Source Referenced. |



---

### 6. Stakeholders and Personas


| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| Trainee / Knowledge Engineer | Student | Needs to learn how to ground GPT responses in authoritative source material using RAG principles. |
| Course Instructor | Evaluator | Needs to assess accuracy of responses and correct use of source content. |



---

### 7. Assumptions & Constraints

* Assumption 1 (ASM-001): The trainee has access to at least one legitimate source document relevant to the use case.
* Assumption 2 (ASM-002): The GPT builder platform supports file upload and retrieval-based grounding.
* Constraint 1 (CON-001): Knowledge files must not exceed the platform's file size/format limitations.
* Constraint 2 (CON-002): The GPT must not blend general knowledge with file content unless explicitly permitted.