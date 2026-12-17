# Requirement Document: N8N Hands-On API Integration Course
## Topic 5: Building API Workflows in n8n

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Building API Workflows in n8n |
| **Course** | N8N - Hands On API Integration Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to build sequential, multi-node API integration workflows inside n8n. Trainees will explore the depth of n8n's runtime execution context, using the expression editor to reference and map parameters from both direct parent nodes and distant ancestor nodes. They will configure dynamic request headers (e.g. transaction IDs) and generate formatted dates and timestamps dynamically to support enterprise integration requirements.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Constructing multi-node API request chains (e.g. Node A calls API to fetch a token -> Node B uses the token to create a resource -> Node C updates a status).
    *   Referencing the immediate parent node's input payload using the `$json` variable.
    *   Referencing distant ancestor nodes or non-adjacent nodes using the `$('Node Name').item.json.key` selector syntax.
    *   Generating dynamic headers, such as injecting unique transaction IDs, correlation keys, or API tokens.
    *   Constructing dynamic date and time variables inside expressions (e.g., using `$now`, `$today`, or JavaScript Date formatting methods like `toLocaleDateString()` or `toISOString()`).
    *   Mapping contextual variables (like workflow ID or execution ID) to outbound payloads.
    *   Reviewing node execution logs to verify variable resolution and trace data flow.
*   **Out of Scope:**
    *   Configuring complex error handling nodes (covered in Topic 6).
    *   Developing custom Javascript code modules for advanced loops.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 4**.
*   An active n8n instance.
*   Access to public REST API sandboxes (e.g. JSONPlaceholder, ReqRes, or Postman Echo).

---

### 4. Functional Requirements

Below are the key requirements that the API Workflows exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Multi-Node Chain | The workflow shall sequence two or more HTTP Request nodes, where subsequent nodes depend on data from previous nodes. | High |
| **REQ-002** | Ancestor References | The client shall support referencing non-adjacent node data using the `$('Node Name').item` expression format. | High |
| **REQ-003** | Dynamic Headers | The system shall construct dynamic HTTP request headers (such as a unique correlation ID or formatted timestamp) at runtime. | High |
| **REQ-004** | Date Formatting | The expression builder shall support generating and formatting current dates and times (e.g., ISO-8601 formatting). | High |
| **REQ-005** | Execution Logs | The dashboard shall track execution traces, showing the input and output JSON resolved for every active node. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Ancestor Lookup Resolution | The n8n execution engine must resolve ancestor nodes by name (e.g. `$('First Node')`) and extract the corresponding item index dynamically. |
| **TR-002** | Date/Time Engine | n8n expression context must support `$now` and date-time helper methods (Luxon or JS Date objects) to evaluate dates correctly at runtime. |
| **TR-003** | Context Variable Scope | System variables such as `$executionId` or `$workflowId` must be accessible within expressions for tracking and logging. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to understand n8n's data flow, how variables are passed between non-adjacent nodes, and how to format dates dynamically. |
| **Instructor / Reviewer** | Evaluation | Needs to confirm the trainee built a working multi-node chain, mapped ancestor properties correctly, and logged dynamic header variables. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Trainees understand basic dot-notation hierarchies from Topic 3.
*   **Constraint 1 (CON-001):** Renaming a node in the workflow breaks any downstream expressions that reference that node by its old name, requiring manual updates to the expressions.
