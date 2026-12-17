# Requirement Document: Tools Hands-On Course
## Topic 17: Nodeshub.io Integration (No-Code Node Deployment)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 17 - Nodeshub.io Integration (No-Code Node Deployment) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through deploying and managing dedicated compute nodes without handling manual Linux server terminal sessions. Trainees will integrate Nodeshub.io APIs, trigger automated node provisioning runs, monitor server uptime statistics (CPU, memory, synchronization progress), retrieve secure production-ready HTTPS API endpoints, and configure webhook integrations to alert downstream databases of status changes.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a Nodeshub.io account and generating API keys.
    *   Triggering automated deployments of specific nodes (e.g., Arbitrum or Ethereum RPC nodes) via POST endpoints.
    *   Selecting regional cloud deployment parameters (e.g. `us-east` or `eu-central`).
    *   Retrieving active node endpoints and secure connection tokens.
    *   Monitoring live block height synchronizations and resource usage metrics.
    *   Configuring webhooks to listen for status triggers (`node.down` or `node.synced`).
    *   Setting up n8n warning pipelines to log CPU spikes or memory leaks.
*   **Out of Scope:**
    *   Writing custom consensus configurations or altering internal node execution code manually.
    *   Managing local physical server hardware or setting up raw Docker daemon networks.
    *   Setting up multi-server load balancers directly.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to Postman, cURL, or a workflow automation platform (n8n).
*   A valid email address to complete Nodeshub.io platform registration.
*   Basic understanding of REST API commands, query variables, and HTTP status codes.

---

### 4. Functional Requirements

Below are the key functional requirements that the Nodeshub.io integration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a developer account on Nodeshub.io and extract their access token. | High |
| **REQ-002** | Health Verification | The trainee shall check API credential validation by querying basic account status details. | High |
| **REQ-003** | Node Provisioning | The trainee shall deploy a new node instance programmatically using POST parameters (node type, region, tier). | High |
| **REQ-004** | Status Querying | The system shall query active node lists and return operational states (`deploying`, `syncing`, `active`). | High |
| **REQ-005** | Endpoint Sourcing | The system shall retrieve secure HTTPS connection endpoints for the deployed node. | High |
| **REQ-006** | Uptime Monitoring | The system shall monitor node metrics (CPU, RAM, block height sync) and log alerts on drops. | High |
| **REQ-007** | Webhook Subscription | The trainee shall save webhook endpoints within the portal listening for status warning events. | High |
| **REQ-008** | Slack Dispatch | The system shall trigger Slack alerts to notify developers when nodes drop below safe limits. | High |
| **REQ-009** | Rate-Limit Handling | The workflow must handle API key throttling triggers and request blocks gracefully. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Authentication | Access must validate using standard token headers: `Authorization: Bearer <NODESHUB_API_TOKEN>`. |
| **TR-002** | REST Endpoints | Outbound runs must invoke: `POST https://api.nodeshub.io/v1/nodes` and query status: `GET https://api.nodeshub.io/v1/nodes/{nodeId}`. |
| **TR-003** | Request Body Structure | The deployment body must accept JSON parameters: `{"node_type": "string", "region": "string", "plan": "string"}`. |
| **TR-004** | Webhook Response Structure | Event webhooks must post JSON containing `node_id`, `event` label, and metric measurements. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to deploy cloud infrastructure, query server status via REST endpoints, and implement alerting systems. |
| **Web3 DevOps Engineer** | System administrator | Needs stable API routes to deploy nodes, retrieve endpoints, and monitor health metrics without managing Linux terminals. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Nodeshub.io cloud virtual machines have active access to the targeted blockchain networks.
*   **Assumption 2 (ASM-002):** The trainee's API token has permissions to deploy at least one testing node instance.
*   **Constraint 1 (CON-001):** Free trial packages restrict node deployment types and limit active execution hours.
*   **Constraint 2 (CON-002):** Initial block synchronization can take several hours depending on network height, requiring status checkpoints.
