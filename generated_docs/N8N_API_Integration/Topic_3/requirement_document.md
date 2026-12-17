# Requirement Document: N8N Hands-On API Integration Course
## Topic 3: Working with JSON Data

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Working with JSON Data |
| **Course** | N8N - Hands On API Integration Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to navigate, parse, query, and transform JSON payloads within n8n workflows. Trainees will understand the foundational components of JSON (objects, key-value pairs, arrays, data types, and nested datasets). They will learn how to write n8n JSON Path expressions using the visual expression editor to map and transfer properties dynamically between nodes.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Understanding JSON grammar rules and structure (key-value properties, curly braces `{}` for objects, square brackets `[]` for arrays, and supported data types like strings, numbers, booleans, and nulls).
    *   Traversing nested JSON hierarchies to extract child properties (e.g. `user.contact.email`).
    *   Querying arrays using 0-based index references (e.g. extracting the first user from a list using `users[0].name`).
    *   Using n8n's visual Expression Editor window to search, drag-and-drop, and map input properties to output fields.
    *   Formatting n8n expression tags (such as `{{ $json.propertyName }}` and `$json.nested.property`).
    *   Transforming incoming payloads using the **Edit Fields (Set)** node to rename, filter, or re-structure output properties.
    *   Validating JSON structure outcomes using the n8n execution debug schema panels.
*   **Out of Scope:**
    *   Writing complex JavaScript operations (loops, custom regex) inside the **Code** node (this topic focuses on n8n's native visual expressions).
    *   Parsing XML or CSV data structures (covered in advanced data courses).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** and **Topic 2**.
*   An active n8n editor canvas.

---

### 4. Functional Requirements

Below are the key requirements that the JSON Data exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Object Access | The system shall resolve dot-notation paths (e.g., `parent.child`) to retrieve values from nested JSON structures. | High |
| **REQ-002** | Array Indexing | The system shall support 0-based index selectors (e.g., `array[0]`) to fetch specific objects from JSON lists. | High |
| **REQ-003** | Expression Builder | The n8n expression builder shall provide a visual tree to drag-and-drop variables, auto-generating correct syntax. | High |
| **REQ-004** | Variable Mapping | The trainee shall map dynamic values from a previous node to a subsequent node using the `{{ $json.key }}` expression format. | High |
| **REQ-005** | Node Transformation | The workflow shall utilize the **Edit Fields (Set)** node to restructure incoming JSON schemas into a new output schema. | High |
| **REQ-006** | Real-time Preview | The expression panel shall display a live evaluation preview showing the resolved value of the query path. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Expression Engine Evaluation | The n8n expression compiler must parse double-curly brackets `{{ }}` and replace them with dynamically resolved values during node execution. |
| **TR-002** | JSON Structure Validation | All inputs and outputs from nodes must represent valid, parseable RFC 8259 JSON objects. |
| **TR-003** | Index Range Bounds checking | Array references must check bounds; trying to index a non-existent element (e.g. `list[5]` when length is 2) must resolve to `undefined` without crashing the workflow. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to reference data elements dynamically across different stages of a workflow. |
| **Instructor / Reviewer** | Evaluation | Needs to check that the trainee correctly mapped nested object properties and array elements using expressions rather than hardcoding. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee is familiar with basic JSON syntax (identifying keys vs values).
*   **Constraint 1 (CON-001):** n8n expressions are evaluated at runtime; if a previous node's output schema changes, dependent downstream expressions will fail to resolve.
