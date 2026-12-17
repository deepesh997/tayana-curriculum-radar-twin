# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 8: Single-Agent vs. Multi-Agent Systems

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Single-Agent vs. Multi-Agent Systems |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through designing, connecting, and orchestrating a multi-agent team on the n8n canvas. Trainees will split a complex, monolithic workflow task into a collaborative two-agent sequential pipeline: configuring a specialized **Researcher Agent** to search and retrieve data, establishing a context handoff payload, and routing it to a specialized **Editor Agent** to generate a polished final summary.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Constructing a multi-agent workflow containing two separate, sequential AI Agent nodes.
    *   Configuring the first node as a specialized **Researcher Agent** equipped with a search/database tool.
    *   Configuring the second node as a specialized **Editor Agent** (restricted from tools, focused strictly on copywriting).
    *   Mapping context handoffs (passing structured outputs from the researcher to the editor's prompt).
    *   Enforcing data consistency across agent handoffs using specific JSON keys.
    *   Verifying sequential routing logic (confirming Agent 2 runs only after Agent 1 completes).
*   **Out of Scope:**
    *   Orchestrating complex hierarchical routing (Supervisor/sub-agent pattern with dynamic tool mappings).
    *   Integrating external databases for multi-agent shared state (local JSON payload handoffs will be used).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 7**.
*   An active n8n instance and configured LLM credentials.

---

### 4. Functional Requirements

Below are the key requirements that the multi-agent system exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Multi-Agent Layout | The workflow shall feature a sequential chain of two distinct AI Agent nodes connected on the canvas. | High |
| **REQ-002** | Researcher Role | Node 1 (Researcher Agent) shall be given a data search tool and system prompt restricting its behavior to gathering raw facts. | High |
| **REQ-003** | Editor Role | Node 2 (Editor Agent) shall have no tools and a system prompt restricting its behavior to drafting final reports from input data. | High |
| **REQ-004** | Context Handoff | The output of the Researcher Agent node shall be mapped dynamically into the input prompt block of the Editor Agent node. | High |
| **REQ-005** | Payload Consistency | The handoff data payload must enforce schema parameters containing the fields: `original_query` and `raw_research_data`. | High |
| **REQ-006** | Chain Verification | The workflow execution shall trigger Node 1, execute its tool, pass the payload, run Node 2, and output the editor's final report in sequence. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Prompt Mapping Expressions| The Editor Agent input prompt must utilize n8n syntax: `{{ $json.raw_research_data }}` to capture context. |
| **TR-002** | Independent Memory Slots | Each agent node must connect to its own memory sub-node (if chat history is required) to prevent cross-contamination of thoughts. |
| **TR-003** | Latency Benchmarking | The execution logs must separately document runtime duration (in ms) for both Agent 1 and Agent 2 runs. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to understand how to design collaborative agent pipelines and manage variables across consecutive model steps. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee's workflow successfully separates roles, configures tool constraints, and implements the handoff logic. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainees understand that multi-agent pipelines increase execution time and API call costs compared to single-agent runs.
*   **Constraint 1 (CON-001):** The Researcher Agent's database tool is simulated using a mock HTTP/JSON node containing order details.
