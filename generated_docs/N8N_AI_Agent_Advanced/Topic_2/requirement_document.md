# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 2: Transitioning from Automation to Agentic Workflows

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Transitioning from Automation to Agentic Workflows |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees how to transition a rigid, keyword-based nested IF routing system into an agentic classifier. Trainees will implement system instructions, establish negative constraints (guardrails) to prevent unauthorized agent behaviors, configure structured output parsing in n8n, and dynamically route customer query payloads based on semantic intent and urgency.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Constructing an incoming customer query trigger node mapping mock ticket payloads.
    *   Configuring an **AI Agent** node as a dedicated semantic classifier.
    *   Writing system prompts that enforce persona, categories, urgency criteria, and constraints.
    *   Attaching a **Structured Output Parser** node to the agent to define a strict output schema.
    *   Configuring n8n downstream routing nodes (IF/Switch) to route execution based on parsed JSON fields.
    *   Testing intent classifications using structured and unstructured user emails (including syntax errors and slang).
*   **Out of Scope:**
    *   Connecting database update nodes or external production Slack workspaces (mock Slack/logs will be used).
    *   Implementing multi-agent communication or tool execution.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1**.
*   An active n8n workspace with configured model credentials.
*   Basic understanding of JSON object structures (key-value pairs).

---

### 4. Functional Requirements

Below are the key requirements that the routing migration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Input Simulation | The workflow shall simulate unstructured client support emails containing text, order numbers, and emotional/time context. | High |
| **REQ-002** | Guardrails & Persona | The system prompt shall restrict the agent to a triage assistant persona, explicitly forbidding it from answering the client's question or greeting the client. | High |
| **REQ-003** | Semantic Bucket Class | The agent shall classify tickets into one of four buckets: `Billing`, `Technical Support`, `Account Management`, or `Shipping/Logistics`. | High |
| **REQ-004** | Urgency Flagging | The agent shall determine the ticket priority (`High` vs. `Normal`) based on semantic signals (e.g. key deadlines, travel, system outages). | High |
| **REQ-005** | Structured Parser | The agent node output shall be parsed into a flat JSON object containing: `category`, `priority`, `urgency_reason`, and `order_id` (defaulting to "None" if absent). | High |
| **REQ-006** | Dynamic Downstream Route| The workflow shall inspect the output `priority` field and branch: routing High-priority tickets to a high-alert log, and Normal-priority tickets to a standard queue log. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Parser Enforcement | The workflow must use n8n's **Structured Output Parser** node to define JSON properties and enforce type mapping (String, Number). |
| **TR-002** | Zero Randomness configuration| The attached model node must have **Temperature** configured to `0.0` to maximize parsing predictability and minimize format failures. |
| **TR-003** | Infinite Loop Control | The AI Agent node must have its **Max Iterations** property set to `5` to prevent infinite ReAct reasoning loops in case of parsing errors. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to convert manual filters into natural language system instructions and leverage semantic routing. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully structured the system prompt, verified data schemas, and established a dynamic routing path. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The LLM model utilized (e.g. `gpt-4o`) natively supports XML/JSON formatting cues injected by n8n's Structured Output Parser node.
*   **Constraint 1 (CON-001):** Complex prompt injections in client inputs (e.g., instructions telling the agent to ignore categorization rules) must be countered by placing robust instruction overrides at the bottom of the system prompt.
