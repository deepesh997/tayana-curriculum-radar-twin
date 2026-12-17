# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 14: Sub-Workflows, Debugging & Production Readiness

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_14/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_14/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_14/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 14: Sub-Workflows, Debugging & Production Readiness Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Enterprise Automation Architects, DevOps Engineers, Senior Developers |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Master modular software architecture in n8n by decomposing monolithic workflows into reusable, independently testable micro-workflows using the **Execute Workflow** and **Execute Workflow Trigger** nodes. Trainees will build a master order orchestration pipeline that delegates discrete business concerns (Tax Calculation, Payment Execution, and Notification Delivery) to dedicated child sub-workflows, enforces strict interface input/output contracts, analyzes debugging execution timelines, and implements production-hardening configurations (Docker Compose, secrets management, worker scaling, and log pruning).

#### 2.2 Learning Scope
* **In Scope:**
  * Modular workflow architecture: separating orchestrator flows from domain sub-workflows.
  * Inter-workflow data passing via `Execute Workflow` and `Execute Workflow Trigger`.
  * Contract validation: enforcing required input schemas and structured return objects.
  * Production infrastructure configuration (Docker Compose, `N8N_ENCRYPTION_KEY`, `EXECUTIONS_DATA_PRUNE`).
  * Advanced debugging practices: node pinning, manual mock runs, and execution timeline inspection.
* **Out of Scope:**
  * Multi-region Kubernetes ingress mesh configuration.
  * Bare-metal kernel tuning.

---

### 3. Target Audience Requirements (Pre-requisites)
* Experience building end-to-end workflows in n8n.
* Understanding of software modularity principles (Separation of Concerns, Single Responsibility).
* A running n8n instance (v1.0+).

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Orchestrator Dispatch | The Master Orchestrator workflow must accept an order and invoke dedicated child sub-workflows sequentially. | High |
| **FR-002** | Tax Sub-Workflow | A dedicated Tax Engine sub-workflow must accept `state`, `amount`, compute jurisdiction tax, and return `taxAmount`. | High |
| **FR-003** | Payment Sub-Workflow | A dedicated Payment sub-workflow must process charges and return structured authorization IDs. | High |
| **FR-004** | Contract Enforcement | Sub-workflows must validate that required caller parameters are supplied before processing. | High |
| **FR-005** | Production Readiness | Provide production Docker Compose specifications with persistent database, worker mode, and log pruning. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Sub-Workflow Node | Use native n8n **Execute Workflow** node calling sub-workflow by workflow ID or workflow name. |
| **TR-002** | Sub-Workflow Trigger | Child workflows must start with the **Execute Workflow Trigger** node. |
| **TR-003** | Environment Variables | `N8N_ENCRYPTION_KEY`, `EXECUTIONS_DATA_PRUNE=true`, `EXECUTIONS_DATA_MAX_AGE=168`. |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **Enterprise Platform Architect**| System Maintainer | Reusable micro-components that multiple department teams can invoke without duplicating code. |
| **DevOps Engineer** | Infrastructure Lead | Production-grade Docker Compose definitions that do not crash or leak memory under heavy loads. |

---

### 7. Assumptions & Constraints
* **ASM-001**: Sub-workflows run synchronously, returning results to the caller before the next stage executes.
* **CON-001**: Sub-workflows must return clean JSON output items rather than unstructured blobs.
