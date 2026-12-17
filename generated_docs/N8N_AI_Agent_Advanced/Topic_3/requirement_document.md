# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 3: Deep Dive into the n8n AI Agent Node & Core Components

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Deep Dive into the n8n AI Agent Node & Core Components |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through constructing a multi-component AI Agent utilizing the four primary n8n advanced AI sub-node ports: Model, Tools, Memory, and Output Parser. Trainees will set up a Window Buffer Memory to retain conversation state, attach a Calculator Tool to perform precise math evaluations, apply structured output parsing schemas, and customize hyperparameters like Temperature and Max Iterations.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Configuring an **AI Agent** parent node on the canvas connected to a chat trigger.
    *   Attaching and configuring a **Model** sub-node (e.g. OpenAI Chat Model) with custom temperature adjustments.
    *   Attaching a **Window Buffer Memory** sub-node to persist conversation turns.
    *   Attaching a **Calculator** sub-tool node to handle mathematical query solving.
    *   Attaching a **Structured Output Parser** node to validate the final output data.
    *   Tuning agent execution limits (Max Iterations) to prevent execution crashes.
    *   Testing memory recall and tool execution in a multi-turn chat window.
*   **Out of Scope:**
    *   Deploying external custom code tools (e.g. JavaScript sandbox loops) - covered in Topic 6.
    *   Connecting vectorized retrieval systems (RAG / Vector Stores).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** and **Topic 2**.
*   An active n8n instance and verified LLM credentials.

---

### 4. Functional Requirements

Below are the key requirements that the core components deep dive must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Sub-node Integration | The n8n workspace shall support docking four distinct sub-nodes (Model, Memory, Tool, Parser) into a single parent AI Agent node. | High |
| **REQ-002** | Session Persistence | The connected **Window Buffer Memory** node shall store and inject the history of the previous 5 chat messages into the model prompt. | High |
| **REQ-003** | Math Tool Execution | The agent shall detect math questions and delegate calculations to the connected **Calculator Tool** instead of generating raw LLM answers. | High |
| **REQ-004** | Hyperparameter Tuning | The Model sub-node configuration shall support setting Temperature to exactly `0.0` for structured tasks or `0.7` for natural conversational tasks. | High |
| **REQ-005** | Loop Cap Guardrail | The parent AI Agent node shall abort execution and return a timeout/limit log if the ReAct loop exceeds `5` iterations. | High |
| **REQ-006** | Structure Compliance | The connected **Structured Output Parser** node shall map outputs to a schema containing: `resolved_math_value` (Number), `calculation_steps` (String), and `user_feedback` (String). | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Sliding Memory Windows | The memory system must maintain context in JSON structure using a sliding window: `[ { "role": "user", "text": "..." }, { "role": "assistant", "text": "..." } ]`. |
| **TR-002** | Sequential Tool Calls | The agent execution controller must process tool calls sequentially, returning observations to the prompt envelope. |
| **TR-003** | Schema Type Coercion | The Output Parser node must enforce strict type checking (e.g. converting a string representation `"105.0"` into a float value `105.0`). |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how LLM models, session memory, API tool nodes, and output formatting nodes interact on the canvas. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee's workflow successfully routes query variables to the calculator tool, recalls historical variables, and parses JSON output. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainees understand that adding a Memory node increases prompt size (and token costs) for subsequent turns, requiring monitoring of context windows.
*   **Constraint 1 (CON-001):** The Calculator Tool node is restricted to basic algebraic operations (`+`, `-`, `*`, `/`) and cannot process complex trigonometry or calculus functions.
