# Requirement Document: N8N AI Agent Advanced Hands-On Course
## Topic 6: Building Custom Tools via Workflow, Code, and API Nodes

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Building Custom Tools via Workflow, Code, and API Nodes |
| **Course** | N8N - AI Agent Advanced Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 30, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees how to extend an AI Agent's active capabilities by constructing custom tools. Trainees will design input structures using JSON Schema, draft detailed instructions so LLMs extract correct variables, build an inline JavaScript **Code Tool** to compute dynamic math/logic, and configure an **HTTP API Tool** to fetch remote database records.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Constructing custom tool sub-nodes snap-connected to an n8n AI Agent.
    *   Building an inline JavaScript **Code Tool** (e.g. calculating age based on input dates).
    *   Building an **HTTP API Tool** using n8n node layouts to execute GET pings to a mock API endpoint.
    *   Configuring input parameter schemas (JSON Schema) declaring properties, data types, and required fields.
    *   Writing clear descriptive meta-tags for tools and parameters to guide LLM reasoning.
    *   Formatting tool return payloads into clean text-based strings.
*   **Out of Scope:**
    *   Connecting complex OAuth2 credential integrations (basic token or api key credentials will be used).
    *   Deploying multi-step nested Workflow Tools (covered in intermediate-advanced operations).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 5**.
*   An active n8n instance and verified LLM credentials.
*   Basic understanding of JavaScript syntax (variables, functions, date methods).

---

### 4. Functional Requirements

Below are the key requirements that the custom tools exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Tool Snapping | The workspace shall allow attaching multiple custom-developed tool nodes to the Tools port of a single AI Agent. | High |
| **REQ-002** | Schema Definitions | All custom tools shall have strict parameter schemas mapping input names, types (String, Number, Boolean), and required tags. | High |
| **REQ-003** | Descriptions Engineering | Every parameter schema shall feature a plain English description explaining the expected value and format to the LLM. | High |
| **REQ-004** | Code Tool Integration | The trainee shall write a JavaScript Code Tool named `calculate_age_tool` that takes a birthdate string (`YYYY-MM-DD`) and returns the current age. | High |
| **REQ-005** | API Tool Integration | The trainee shall construct an HTTP API Tool named `fetch_profile_tool` that takes a numeric `user_id` and queries a mock API endpoint. | High |
| **REQ-006** | Clean Text Return | Both custom tools shall return condensed, formatted text strings to the agent observation prompt instead of raw unparsed logs. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | JSON Schema Parsing | The tool compiler must parse JSON Schema formats and output key-value parameters matching the schemas. |
| **TR-002** | Sandbox Execution | JavaScript code tool nodes must execute within n8n's isolated sandbox, throwing errors if file system operations are attempted. |
| **TR-003** | Dynamic API Querying | The API tool node must compile parameter inputs and dynamically inject them into HTTP URL queries (e.g. `?id={{ $json.user_id }}`). |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to write schemas, structure parameters, and map return payloads so the agent can execute programmatic code. |
| **Instructor / Reviewer** | Evaluation | Needs to confirm the trainee's tools feature correct JSON Schema requirements, parameter descriptions, and clean return formatting. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee is comfortable with JavaScript date parsing formats (handling month offsets and year calculations).
*   **Constraint 1 (CON-001):** HTTP API Tool nodes are subject to CORS and firewall limits of the self-hosted n8n instance; the target mock server endpoint must be publicly reachable.
