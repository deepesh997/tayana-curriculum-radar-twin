# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 12: Production Deployment, Monitoring, and Version Control

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 12 - Production Deployment, Monitoring, and Version Control |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 6, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through deploying, securing, versioning, and monitoring n8n AI agents in enterprise environments. Trainees will establish standard Git-based version control syncing workflows, separate stage credentials using local environment variables, construct strict data-pruning/log retention policies to prevent database exhaustion, and configure system resource telemetry parameters.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Configuring n8n's native **Git Integration** to automatically sync workflows with a remote GitHub/GitLab repository.
    *   Mapping dynamic host and API variables using `.env` environment parameters to separate development, staging, and production workspaces.
    *   Setting up Enterprise Security policies, including database credential isolation and encryption.
    *   Configuring **Execution Log Cleanup** parameters (`EXECUTIONS_DATA_PRUNE` and retention ceilings) to prevent SQL database bloat.
    *   Tracking n8n server resources (monitoring CPU usage, memory thresholds, and active queue workers).
*   **Out of Scope:**
    *   Provisioning cloud virtual machines (AWS EC2, Google Cloud Engine) or managing Docker Swarm / Kubernetes orchestrators (a pre-existing n8n server instance will be used).
    *   Setting up advanced continuous integration (CI/CD) pipelines (e.g. Jenkins/GitHub Actions) to run automated unit tests on n8n JSON nodes.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 11**.
*   An active n8n instance with server-level access (for editing `.env` files or setting environment variables).
*   A GitHub account and access to a blank private repository.
*   Basic command-line knowledge for SSH key generation.

---

### 4. Functional Requirements

Below are the key requirements that the Production Deployment, Monitoring, and Version Control module must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Git Version Syncing | The system shall support linking the n8n workspace with a target Git repository, pushing local changes and pulling remote updates. | High |
| **REQ-002** | Credential Decoupling | The system shall read credentials dynamically from environment variables, preventing API keys from being committed into Git source files. | High |
| **REQ-003** | Auto-Pruning Logs | The server shall automatically delete execution records older than a defined retention threshold (e.g., 7 days) to maintain database health. | High |
| **REQ-004** | Resource Telemetry Alerting | The system shall track memory/CPU utilization and send an alert notification if server resource utilization exceeds 85%. | High |
| **REQ-005** | Production Mode Toggle | The trainee shall run the environment in production mode (restricting edit capabilities for live instances) using configuration tags. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Git SSH Key Handshake | Git syncing must be authenticated via SSH private keys generated on the n8n server and mapped to GitHub deploy keys. |
| **TR-002** | Env Variable Referencing | Workflow nodes must evaluate variables from host parameters using: `{{ $env.VAR_NAME }}` rather than hardcoded string parameters. |
| **TR-003** | Pruning Config Keys | Automated log cleaning must utilize n8n server parameters: `EXECUTIONS_DATA_PRUNE=true` and `EXECUTIONS_DATA_MAX_AGE_OF_PROCESS_EVERY_X_HOURS`. |
| **TR-004** | Prometheus / JSON Metrics | Server metrics tracking must retrieve utilization status via n8n's metrics endpoint `/metrics` or using system-level docker monitoring containers. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to move workflows out of sandbox mode, push to Git, manage multi-environment keys, and run monitoring scripts. |
| **DevOps / SysAdmin Manager** | System Administrator | Needs to ensure the server remains stable, database storage is cleaned, version histories are tracked, and keys are secure. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainees have access to edit n8n configuration files (e.g., `docker-compose.yml` or host `.env` file) to apply environment settings.
*   **Constraint 1 (CON-001):** Git integration in n8n is an enterprise-tier feature or requires specific server configurations depending on self-hosted licensing plans. Trainees can simulate Git integration using public API endpoints if access is restricted.
*   **Constraint 2 (CON-002):** Local SQLite databases used for default n8n setups do not perform well with parallel execution log writes; production environments must be routed to PostgreSQL.
