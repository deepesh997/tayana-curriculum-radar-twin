# Requirement Document: N8N Hands-On API Integration Course
## Topic 8: Integrating Multiple APIs Together

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Integrating Multiple APIs Together |
| **Course** | N8N - Hands On API Integration Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to orchestrate multi-step API integration pipelines inside n8n. Trainees will learn to chain multiple disparate service APIs (such as form systems, AI/NLP analyzers, mock databases, and email notifications) in a single workflow. The module covers maintaining data consistency across different payload structures, implementing lookup caches, passing correlation/transaction IDs, and maintaining workflow state.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Designing an end-to-end API orchestration path containing at least three distinct service endpoints.
    *   Retrieving support request forms metadata (e.g. ticket ID, customer email, ticket details).
    *   Mapping schema fields to match different target API requirements (transforming incoming formats into database-ready structures).
    *   Implementing lookup caching patterns (resolving user email addresses to database customer IDs using mock cache data nodes to reduce API lookup latency).
    *   Creating and propagating a unique **Transaction ID** throughout the execution lifecycle for cross-system tracking.
    *   Calling a mock database API to log transaction details.
    *   Triggering external notifications (sending a success email or mock Slack callback) using payload outputs.
    *   Maintaining workflow execution state variables.
*   **Out of Scope:**
    *   Configuring production email servers (SMTP) or deploying active database engines (Postgres, MongoDB) on local machines.
    *   Designing complex data indexing pipelines.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 7**.
*   An active n8n instance.
*   Access to public mock REST API sandboxes.

---

### 4. Functional Requirements

Below are the key requirements that the Integrating Multiple APIs Together exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Orchestration Chain | The workflow shall coordinate execution across multiple distinct APIs, ensuring step-by-step progress. | High |
| **REQ-002** | Schema Translation | The system shall translate and map parameters from one API output format to match another API input schema. | High |
| **REQ-003** | Lookup Resolution | The workflow shall resolve auxiliary database IDs by performing lookup matching (caching) from user details. | High |
| **REQ-004** | Transaction ID | The workflow shall generate and pass a unique Transaction ID to all downstream API requests. | High |
| **REQ-005** | Notification Dispatch | The system shall dispatch conditional email/Slack notifications depending on successful database logging outputs. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Workflow State Retention | The n8n execution database must retain input values, parameters, and variable references across all chained nodes in the active path. |
| **TR-002** | Correlation ID Schema | The Transaction ID must be passed as an HTTP header (e.g. `X-Correlation-ID`) or request property to enforce end-to-end trace tracking. |
| **TR-003** | Sequential Request Parsing | Outbound API requests must extract and map attributes from upstream nodes using n8n expressions (e.g. combining customer email from Node A with generated ID from Node B). |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to bridge different APIs, restructure schemas, map transaction IDs, and automate complex workflows. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully chained multiple mock APIs, preserved state throughout the steps, and routed notifications. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainees are familiar with HTTP methods, query paths, and expression variables from previous topics.
*   **Constraint 1 (CON-001):** If any intermediate API in the orchestration chain returns a fatal error, the downstream nodes will not execute unless error bypasses (such as Continue on Fail) are configured.
*   **Constraint 2 (CON-002):** Telephony/email node execution limits apply on cloud trials, necessitating mock endpoints (e.g. Postman Echo) for test calls.
