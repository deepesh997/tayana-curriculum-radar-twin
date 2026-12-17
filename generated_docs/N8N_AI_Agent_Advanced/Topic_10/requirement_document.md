# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 10: Agent Orchestration, Alerting, and Human-in-the-Loop

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - Agent Orchestration, Alerting, and Human-in-the-Loop |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 6, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through setting up safety controls, execution timeouts, error alert triggers, and Human-in-the-Loop (HITL) approval gates in n8n. Trainees will design workflows that pause execution, generate secure interactive approval web forms, send error notifications via Slack or email when thresholds are breached, and enforce execution timeouts and token limits to maintain agent safety and cost boundaries.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Configuring n8n **Webhook Wait** (or Wait for Webhook) nodes to pause executions.
    *   Exposing interactive forms to capture human reviewer approvals and inputs.
    *   Generating secure, signed, or parameterized web links for single-click approvals.
    *   Setting up workflow **Error Trigger** nodes to capture running exceptions.
    *   Routing structured error payloads to notification channels (Slack/Email).
    *   Configuring execution timeouts at both the node and workflow level.
    *   Enforcing model-level token limits to prevent runaway loops and billing issues.
*   **Out of Scope:**
    *   Configuring external Single Sign-On (SSO) or OAuth2 authorization servers for the approval links (we will use n8n's native secure webhook callback keys).
    *   Building customized external portal applications (n8n's native Web Form interface or simple HTML form templates will be used).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 9**.
*   An active n8n instance (self-hosted with tunnel enabled or n8n Cloud to accept external web form submissions).
*   Configured LLM and notification credentials (e.g. OpenAI model, Slack webhooks, or SMTP details).

---

### 4. Functional Requirements

Below are the key requirements that the Agent Orchestration, Alerting, and HITL exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Human-in-the-Loop Approval | The workflow shall pause execution prior to running sensitive tools (e.g. initiating financial writes or bulk communications) until a human user approves. | High |
| **REQ-002** | Webhook Wait States | The system shall utilize n8n's **Wait** node (or Wait for Webhook) to store the execution state and pause the run pending external confirmation. | High |
| **REQ-003** | Interactive Approval Forms | The workflow shall expose a web-based form containing input fields: `Approved` (Yes/No checkbox) and `Reviewer Comments` (Text). | High |
| **REQ-004** | Signed Web Links | The system shall generate and email/Slack a unique URL containing a signed token or execution ID linking directly to the approval form. | High |
| **REQ-005** | Error Alert Routing | If any node in the workflow fails, the system shall intercept the failure and post a warning message containing the node name and error message to Slack/Email. | High |
| **REQ-006** | Execution Timeouts | The workflow and AI Agent nodes shall enforce a hard execution timeout limit of `15000ms` to prevent infinite execution hangs. | High |
| **REQ-007** | Runaway Token Limits | The LLM sub-node configuration shall restrict the max generation token output (e.g., `Max Tokens` limit = 400) to protect against runaway loops. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Resume URL Binding | The approval link must bind the n8n callback variable `{{ $execution.resumeUrl }}` to dynamically resume the matching paused thread. |
| **TR-002** | Error Trigger Hooking | The error routing must use n8n's native **Error Trigger** node to catch workflow exceptions globally. |
| **TR-003** | JSON Form Spec | The approval interface must parse form fields as structured JSON variables: `{"approved": boolean, "comments": string}`. |
| **TR-004** | Time Limit Parameters | The timeout configuration must utilize the node settings parameter `Timeout (ms)` under Settings, set to `15000`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to inject human gates, prevent runaway API billing, and construct error reporting structures for enterprise workflows. |
| **Reviewer / Admin** | Approver | Needs a reliable, simple, and secure link to review and approve/reject agent decisions without needing to log in to the n8n editor backend. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The n8n instance is reachable via a public URL (e.g. local tunnel or cloud instance) so that approval links clicked by the reviewer can post back to n8n's wait endpoint.
*   **Constraint 1 (CON-001):** If the reviewer does not submit the approval form within a set timeframe (e.g., 24 hours), the Wait node timeout settings must route execution to a fallback path rather than pausing indefinitely.
