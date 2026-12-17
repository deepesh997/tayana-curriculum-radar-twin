# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 1: Setting Up the n8n Advanced AI Agent Environment

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Setting Up the n8n Advanced AI Agent Environment |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees and employees through setting up a functional n8n developer workspace equipped with the advanced AI Agent node. Trainees will establish API credential connections to LLM providers (e.g., OpenAI or Anthropic), connect these credentials via model sub-nodes to an AI Agent container node on the n8n canvas, execute a query, and verify execution logs inside the n8n debugger.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Deploying or accessing an active n8n workspace instance (local self-hosted or n8n Cloud).
    *   Configuring and verifying external LLM API credentials (OpenAI API key or Anthropic API key).
    *   Adding and linking an **AI Agent** node on the n8n canvas.
    *   Attaching and configuring a **Model** sub-node (e.g., OpenAI Chat Model, Anthropic Chat Model) to the agent.
    *   Defining basic prompt settings and hyperparameters (temperature, max tokens).
    *   Executing a query via a standard trigger (e.g., Manually Triggered workflow or Webhook).
    *   Analyzing execution history and debugging logs to confirm successful node communication.
*   **Out of Scope:**
    *   Setting up advanced memory modules (Window Buffer, Redis, etc.) - covered in Topic 5.
    *   Creating custom tool integrations or API sub-nodes - covered in Topic 6.
    *   Handling multi-agent orchestration and coordination - covered in Topic 8 and 9.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Access to an active n8n instance (self-hosted Docker, npm install, desktop app, or n8n cloud).
*   An active developer account with an LLM provider (OpenAI API Platform or Anthropic Console) with active credits.
*   Basic familiarity with the n8n canvas, adding nodes, and connecting workflow logic paths.

---

### 4. Functional Requirements

Below are the key requirements that the Environment Setup and basic execution exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Workspace Access | The trainee shall access a running n8n instance and open a clean workflow editor canvas. | High |
| **REQ-002** | Secure Credentials | The system shall support linking external model provider credentials (e.g., OpenAI API Key) without exposing keys in plain text. | High |
| **REQ-003** | Canvas Assembly | The trainee shall construct a workflow containing an **On Chat Message** (or Manual) trigger, an **AI Agent** node, and an attached **Model** sub-node. | High |
| **REQ-004** | Model Configuration | The model sub-node shall support configuring hyperparameters: selecting the model name (e.g., `gpt-4o`), setting temperature to `0.0`, and max tokens to `500`. | High |
| **REQ-005** | Execution Loop | The system shall support passing dynamic user prompt data from the trigger to the agent, sending it to the LLM, and returning a text response. | High |
| **REQ-006** | Status Debugging | The n8n debugger UI shall display a green status checkmark on successfully completed runs, containing token counts and runtime logs. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Schema Separation | Workflow canvas definitions must store credential authentication separately as reference IDs to prevent key leakage. |
| **TR-002** | Model Connection | The n8n model sub-node must use standard REST API connections over HTTPS to communicate with LLM endpoints. |
| **TR-003** | Execution Logging | The workflow run logs must capture: raw prompt inputs, token counts (input and output), and LLM latency (response duration). |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to set up their sandbox workspace and verify their LLM connections before building advanced tool-using agents. |
| **Instructor / Reviewer** | Evaluation | Needs to confirm that the trainee successfully created credentials, configured parameters correctly, and obtained a verified execution run. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee has sufficient API credit balance on their LLM account; otherwise, the connection handshake will return an HTTP `429` or `402` error.
*   **Constraint 1 (CON-001):** Local self-hosted n8n instances must have outbound internet access (open port 443) to reach OpenAI or Anthropic API hosts.
*   **Constraint 2 (CON-002):** API rate limits apply to the model keys; excessive parallel testing runs by trainees might cause rate-limiting errors.
