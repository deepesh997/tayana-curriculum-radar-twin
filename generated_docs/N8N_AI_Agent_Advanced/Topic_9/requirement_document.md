# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 9: Agent Collaboration and Context Passing

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Agent Collaboration and Context Passing |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building a hierarchical agent coordination team. Trainees will establish a central **Supervisor Agent** node that manages a state machine (tracking user process states), triggers a separate **Child Sub-workflow** using n8n's **Execute Workflow** node, passes JSON arguments, and integrates the child's response back into the supervisor's reasoning context.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Constructing a parent supervisor workflow and a separate child sub-workflow.
    *   Using the n8n **Execute Workflow** node to trigger the child from the parent.
    *   Passing parameters (arguments) in JSON format from the parent to the child.
    *   Modeling state transitions (e.g. `Idle` -> `Verifying` -> `Completed`) inside the supervisor prompt.
    *   Returning structured responses (JSON) from the child workflow back to the parent.
    *   Parsing the sub-workflow observation payload to update the conversation thread.
*   **Out of Scope:**
    *   Handling third-party cross-server webhook triggers.
    *   Setting up external task queue systems (e.g. RabbitMQ, BullMQ).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 8**.
*   An active n8n instance and configured LLM credentials.
*   Access to two blank workflow canvases in the same n8n environment.

---

### 4. Functional Requirements

Below are the key requirements that the agent collaboration and context passing exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Sub-workflow Trigger | The parent workflow shall trigger a separate, active child workflow using the n8n **Execute Workflow** node. | High |
| **REQ-002** | Argument Mapping | The parent workflow shall pass structured JSON variables (containing `account_id` and `action_type`) to the child. | High |
| **REQ-003** | Context Return | The child workflow shall output a structured JSON response (containing `is_valid` and `risk_score`) to the parent observation. | High |
| **REQ-004** | State Transitions | The supervisor agent shall track process states, transitioning states based on the sub-workflow outputs (e.g., set state to `Flagged` if risk score > 70). | High |
| **REQ-005** | Output Format Parser | The final supervisor output must be mapped to a schema containing: `current_state`, `validator_output` (JSON), and `user_message`. | High |
| **REQ-006** | Exception Recovery | If the child sub-workflow execution fails or times out, the parent shall capture the error, set state to `Error`, and report. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Workflow ID Linking | The Execute Workflow node must link to the child workflow using the child's unique n8n workflow ID parameter. |
| **TR-002** | Parameter Propagation | Dynamic expressions (e.g., `{{ $input.account_id }}`) must correctly evaluate in the child's entry trigger node. |
| **TR-003** | Synchronous Timeout | The parent Execute Workflow node must enforce a hard timeout threshold of `10000ms` for child synchronous execution. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to design parent-child architectures and pass states across separate n8n workflow sheets. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully created the child workflow, linked it via the execution node, and handled the returns. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee creates the child workflow first and saves it to generate a valid workflow ID before configuring the parent node.
*   **Constraint 1 (CON-001):** Sub-workflows must run in the same n8n instance environment to utilize local execution links.
*   **Constraint 2 (CON-002):** Memory data is not shared natively; database chat history nodes must use identical Session IDs if shared memory is required.
