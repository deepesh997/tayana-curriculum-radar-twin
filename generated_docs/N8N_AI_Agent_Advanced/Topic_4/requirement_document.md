# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 4: Tracing, Logging, and Debugging Agentic Loops

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - Tracing, Logging, and Debugging Agentic Loops |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees how to inspect, debug, and optimize the execution trace of n8n AI Agents. Trainees will run workflows, deliberately simulate tool failures, analyze execution history timelines, inspect intermediate ReAct logs (Thoughts, Actions, Observations), identify latency bottlenecks, and implement error-resilient system prompt guardrails to prevent infinite loop crashes.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Navigating the n8n execution history panel to inspect completed, failed, and paused runs.
    *   Tracing the step-by-step ReAct loop text logs (Thought -> Action -> Observation).
    *   Accessing raw JSON payloads to read prompt tokens, completion tokens, and total tokens.
    *   Benchmarking execution times to determine if latency resides in model APIs or tool queries.
    *   Simulating tool errors (such as bad HTTP requests or invalid parameters) and tracing agent correction behavior.
    *   Implementing prompt-based recovery instructions to handle tool failures.
*   **Out of Scope:**
    *   Connecting third-party external APM tools (e.g. Datadog, LangSmith, or OpenTelemetry integrations).
    *   Writing custom n8n logging nodes using JavaScript memory dumps.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 3**.
*   An active n8n instance and verified LLM credentials.

---

### 4. Functional Requirements

Below are the key requirements that the tracing and debugging exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Execution History | The n8n workspace shall record and display complete execution timelines including status badges (Success, Failed). | High |
| **REQ-002** | ReAct Log Logging | The execution details panel shall display the agent's internal reasoning logs, showing sequential thoughts, action selections, and observations. | High |
| **REQ-003** | Token Accounting | The node JSON payload shall document API transaction metrics showing prompt token counts, completion token counts, and total token counts. | High |
| **REQ-004** | Error Resilience | The system prompt shall instruct the agent to gracefully abort and explain failures if a connected tool returns an error code (e.g. 500). | High |
| **REQ-005** | Iteration Termination | The AI Agent node shall terminate execution with a specific loop-limit error message if iterations exceed the Max Iterations property. | High |
| **REQ-006** | Latency Telemetry | The debugger details panel shall log individual execution times (in milliseconds) for the AI Agent node and all connected tool nodes. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | JSON Logging Schema | n8n must output a structured JSON metadata tree containing `executionTime` and `responseMetadata.tokenUsage` properties. |
| **TR-002** | Observational Handling | Tool execution failures (e.g. API timeouts) must not crash n8n immediately; they must be fed to the agent as an observation payload. |
| **TR-003** | Execution Trace Isolation | n8n must persist historical reasoning logs for at least 14 days or 1000 executions in the system log database for auditing. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to identify bottlenecks, control run costs, and debug reasoning loops before deploying agents to production. |
| **Instructor / Reviewer** | Evaluation | Needs to confirm the trainee knows how to read JSON payloads, locate token data, and write error-handling prompt instructions. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's self-hosted or cloud n8n instance is configured to store execution history (n8n variable `EXECUTIONS_DATA_PRUNE` is not set to delete successes instantly).
*   **Constraint 1 (CON-001):** Inspecting raw prompt templates requires model provider log support; some local models running in Ollama do not record token metadata in the same JSON structure as OpenAI/Anthropic.
