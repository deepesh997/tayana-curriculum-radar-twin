# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 7: Advanced Planning, Reasoning, and Self-Correction

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Advanced Planning, Reasoning, and Self-Correction |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through implementing a self-reflection (critic-corrector) pattern inside n8n workflows. Trainees will structure system prompts with critical-thinking checklists, build validator tools, manage execution ceilings (Max Iterations), and configure the agent to intercept and repair formatting or logic violations autonomously before delivering final JSON payloads.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Assembling a workflow incorporating self-reflection audit logic.
    *   Structuring system instructions to require intermediate drafting, critique, and correction loops.
    *   Connecting a custom **Code Tool** (JavaScript) that acts as a schema validator for generated JSON drafts.
    *   Tuning loop limits (Max Iterations) to prevent runaway execution costs.
    *   Writing validation conditions (such as checking key lists and enforcing formatting constraints).
    *   Configuring exit conditions if correction loops repeatedly fail.
*   **Out of Scope:**
    *   Implementing external human-in-the-loop validation checkpoints (covered in Topic 10).
    *   Developing multi-agent consensus models.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 6**.
*   An active n8n instance and verified LLM credentials.

---

### 4. Functional Requirements

Below are the key requirements that the advanced planning and self-correction exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Audit Checklist | The system prompt shall configure a strict verification checklist checking for formatting rules and missing parameters. | High |
| **REQ-002** | Validator Tool | The trainee shall attach a JavaScript Code Tool named `schema_validator` that evaluates JSON syntax and returns concrete error strings upon failure. | High |
| **REQ-003** | Auto-Correction Loop| The agent shall read the validator's error output, execute a correction thought step, and rewrite the JSON draft. | High |
| **REQ-004** | Execution Ceilings | The AI Agent node configuration shall set **Max Iterations** to exactly `4` to prevent infinite validation runs. | High |
| **REQ-005** | Exit Safe-Guard | If the agent fails to pass validation after 3 attempts, it shall exit, output the raw draft, and set `validation_status` to `Failed`. | High |
| **REQ-006** | Telemetry Recording | The final JSON output payload shall contain: `json_data` (Object), `reflection_loops` (Number), and `validation_status` (String). | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Strict Low-Temp | The model node must have **Temperature** set to `0.0` to ensure that logic and correction steps are deterministic. |
| **TR-002** | Validator Exception Parsing | The JavaScript validator must run inside a `try-catch` block, converting system syntax errors into plain-text descriptions. |
| **TR-003** | Pipeline Error Capture | Downstream workflow nodes must verify the `validation_status` key before pushing the generated payload to databases. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to design self-correction loops to build robust, crash-proof agents for production API pipelines. |
| **Instructor / Reviewer** | Evaluation | Needs to confirm that the trainee's workflow successfully invokes the validator tool, handles validation fails, and runs corrections. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's selected model (e.g. `gpt-4o`) possesses sufficient reasoning depth to evaluate critique logs and write correct formatting repairs.
*   **Constraint 1 (CON-001):** The validation code is restricted to JSON schema checks and does not perform real-time external database verification of values.
