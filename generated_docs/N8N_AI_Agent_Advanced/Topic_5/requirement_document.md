# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 5: Managing Agent State with Advanced Memory Systems

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Managing Agent State with Advanced Memory Systems |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through implementing persistent and secure agent memory configurations on the n8n canvas. Trainees will set up session isolation using dynamic Session IDs, contrast temporary local buffers (Window Buffer Memory) with persistent external databases (Redis or PostgreSQL Chat Memory), manage prompt token accumulation using truncation strategies, and audit data write actions.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Mapping dynamic Session ID variables (`sessionId`) to segregate chat histories.
    *   Adding and configuring a **Window Buffer Memory** node.
    *   Setting up database-backed persistent storage using **Redis Chat Memory** or **PostgreSQL Chat Memory** sub-nodes.
    *   Managing sliding context limits to optimize prompt inputs and control token billing.
    *   Verifying database writes (verifying that user inputs and agent outputs are saved to tables).
    *   Testing memory recall across separate, isolated user sessions.
*   **Out of Scope:**
    *   Installing and deploying Redis/Postgres databases from scratch (trainees will use pre-provisioned sandbox endpoints or local instances).
    *   Building complex vector storage systems or knowledge databases.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 4**.
*   An active n8n instance and configured LLM credentials.
*   Access to a local or sandbox Redis/PostgreSQL database (with credentials).

---

### 4. Functional Requirements

Below are the key requirements that the advanced memory systems exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Session Separation | The memory node shall isolate user conversations dynamically using the incoming `sessionId` variable payload. | High |
| **REQ-002** | Persistence Selection | The n8n canvas shall support attaching database-backed memory sub-nodes (Redis/Postgres) to persist state across server reboots. | High |
| **REQ-003** | Truncation Control | The memory sub-node configuration shall support setting a message limit (e.g., `5` turns) to cap input token volume. | High |
| **REQ-004** | Double Database Write | The database memory node shall perform sequential database insert operations to record both the user prompt and agent response on run completion. | High |
| **REQ-005** | Thread Isolation Test | The agent shall remember context for User A (Session A) and User B (Session B) independently, without cross-contaminating histories. | High |
| **REQ-006** | Database Security | The database connections shall utilize secure SSL parameters, and credentials must be isolated from exported workflow JSON files. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Dynamic Expression Parsing| The n8n runtime must parse the Session ID expression format `{{ $json.sessionId }}` in real time for incoming triggers. |
| **TR-002** | Transactional Inserts | The memory engine must execute database writes asynchronously, ensuring database timeouts do not crash the primary n8n thread. |
| **TR-003** | Latency Cap | Context retrieval queries sent to external databases (Redis/Postgres) must execute and return payloads in under 500ms. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to design stateless vs stateful agents and hook up persistent caches to secure long-term chat threads. |
| **Instructor / Reviewer** | Evaluation | Needs to confirm that the trainee successfully isolated sessions, connected a database memory node, and verified data inserts. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainees understand that choosing database-backed storage (PostgreSQL) adds slight execution latency compared to RAM-cached Window Buffers.
*   **Constraint 1 (CON-001):** Redis sandbox instances must support key persistence (persistence configuration set to save key states to disk) for true recovery verification.
