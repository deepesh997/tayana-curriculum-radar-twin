# Requirement Document: Retell AI Hands-On Beginner Course
## Topic 6: Custom LLM Integration (OpenAI/Claude)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Custom LLM Integration (OpenAI/Claude) |
| **Course** | Retell AI - Hands On Beginner Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to connect external custom Large Language Models (LLMs) (such as OpenAI's GPT models or Anthropic's Claude) via WebSockets to Retell AI. This allows trainees to implement advanced logic, custom response headers (using URL parameters), and proprietary data integrations. Trainees will learn to build a WebSocket server, parse incoming audio/text transcription event streams, and stream back conversational responses dynamically in real time.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Understanding Retell's WebSocket architecture and protocol for Custom LLM connections.
    *   Exposing a local WebSocket server endpoint publicly using proxy tools like `ngrok`.
    *   Implementing authentication checks using URL query parameters (e.g., passing and verifying a custom API key).
    *   Parsing incoming Retell JSON payloads, focusing on `response_required` and `update_only` interaction types.
    *   Formatting and streaming text responses back to Retell using the stringified JSON payload structure.
    *   Implementing programmatic call termination (sending the `end_call: true` property in the response).
    *   Navigating the Retell dashboard to configure a new agent using a Custom LLM URL.
    *   Conducting end-to-end playground calls to test the Custom LLM interaction and review server logs.
*   **Out of Scope:**
    *   Configuring complex RAG (Retrieval-Augmented Generation) infrastructure or setting up databases.
    *   Setting up Mutual TLS (mTLS) or deep infrastructure firewall rules.
    *   Building multi-agent routing engines or complex state machines.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 5**.
*   An active Retell AI developer account.
*   A local development environment with Node.js (v18+) or Python (3.9+) installed.
*   An active account and CLI tool setup for `ngrok` (or alternative tunneling tools).
*   An active API key for OpenAI, Anthropic, or an LLM provider aggregator (e.g., OpenRouter).

---

### 4. Functional Requirements

Below are the key requirements that the Custom LLM Integration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | WebSocket Server | The dashboard/telephony system shall connect to a public WebSocket URL hosted by the trainee. | High |
| **REQ-002** | URL Handshake Auth | The custom server shall parse URL query parameters (e.g., `?auth_token=xxx`) during the WebSocket handshake to authenticate Retell requests. | High |
| **REQ-003** | Request Parsing | The custom server shall parse incoming text messages as JSON and identify the `interaction_type` (`response_required` and `update_only`). | High |
| **REQ-004** | Streaming Response | The custom server shall query the external LLM and stream back JSON stringified responses containing the text chunks to be spoken. | High |
| **REQ-005** | Agent Call Control | The custom server shall support programmatically ending the call by including `"end_call": true` in the output JSON schema. | High |
| **REQ-006** | Agent Configuration | The Retell dashboard shall allow the user to select "Custom LLM" and input a custom WebSocket URL (`wss://...`). | High |
| **REQ-007** | E2E Playground Testing | The trainee shall be able to initiate a playground test call and experience the dialog powered by their custom LLM. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | WebSocket Connection Endpoint | The custom server must accept incoming WebSocket connections matching the pattern `ws://<domain>/llm-websocket/<call_id>` or `wss://...` |
| **TR-002** | Message Payload Format | Retell-to-server messages must be parsed as JSON. The custom server must respond using stringified JSON messages (e.g., `{"response_type": "response", "content": "hello", "end_call": false}`). |
| **TR-003** | Low-Latency Streaming | To prevent speech delay, the custom LLM server must stream response chunks to Retell as soon as tokens/sentences are generated, utilizing standard streaming SDK parameters. |
| **TR-004** | Connection Keep-Alive | The custom server must handle ping/pong frames automatically to prevent WebSocket timeouts during silences. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to integrate custom business logic, external API keys, and models to Retell AI's voice pipelines. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the custom server is properly configured, accepts connections, validates security query parameters, and correctly streams dialog. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee has configured an active OpenAI or Claude API key with sufficient developer usage limits/credits.
*   **Assumption 2 (ASM-002):** The trainee has the ability to run proxy/tunneling services (e.g., `ngrok`) on their local machine.
*   **Constraint 1 (CON-001):** Serverless edge functions (like Vercel Serverless) cannot be used directly because Retell requires persistent, stateful WebSocket connections for the duration of the call.
*   **Constraint 2 (CON-002):** If LLM API inference or server network performance is poor, voice latencies will exceed 1.5 seconds, degrading conversational quality.
