# Requirement Document: N8N Hands-On API Integration Course
## Topic 1: Setting Up Your API Development Environment

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Setting Up Your API Development Environment |
| **Course** | N8N - Hands On API Integration Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees and employees through configuring their API testing and automation environments. Trainees will learn the core concepts of client-server architecture, HTTP protocols, and the role of APIs. They will set up a testing workspace using Postman, configure a local or cloud-based n8n workflow editor environment, register developer access for public mock sandboxes, and perform their first automated GET request to fetch JSON metadata records.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Understanding client-server communication models, HTTP methods (GET, POST, etc.), request headers, and response bodies.
    *   Installing Postman and creating a dedicated workspace canvas for test calls.
    *   Accessing the n8n visual editor via a local instance (Desktop/Docker) or n8n cloud dashboard.
    *   Signing up or utilizing free public API developer sandboxes (e.g. ReqRes or JSONPlaceholder) for safe experimentation.
    *   Creating a new workflow canvas in n8n.
    *   Adding and configuring an **HTTP Request** node inside n8n to execute basic HTTP requests.
    *   Executing test GET queries in both Postman and n8n.
    *   Analyzing JSON response formats and response status codes (e.g., `200 OK`, `404 Not Found`).
*   **Out of Scope:**
    *   Configuring complex API authentication protocols (such as OAuth 2.0 or mutual SSL/TLS).
    *   Writing Javascript data transformations inside n8n code blocks.
    *   Setting up persistent backend SQL/NoSQL databases.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   A computer with internet connectivity.
*   Administrative permissions to install desktop software (Postman Desktop client).
*   A web browser compatible with the n8n Web Editor dashboard.

---

### 4. Functional Requirements

Below are the key requirements that the API Development Environment setup exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Postman Environment | The trainee shall install Postman and configure a personal HTTP request collection workspace. | High |
| **REQ-002** | n8n Instance Access | The trainee shall launch a local or cloud-based instance of n8n and access the blank visual workflow editor. | High |
| **REQ-003** | Sandbox Registration | The trainee shall register for or identify a free public mockup API sandbox service (e.g., ReqRes or JSONPlaceholder). | High |
| **REQ-004** | HTTP Request Node | The n8n workflow shall utilize the **HTTP Request** node to trigger external API requests. | High |
| **REQ-005** | API Request Execution | The trainee shall successfully query the sandbox GET endpoint from both Postman and n8n. | High |
| **REQ-006** | JSON Payload Auditing | The environment shall return structured JSON outputs, displaying parameters (like status codes, response times, and payloads) for review. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | n8n Editor Compatibility | The n8n instance must run version v1.0.0 or higher to support the modern node search and execution UI. |
| **TR-002** | HTTP Protocol Conformance | All API communication must use standard HTTP/1.1 or HTTP/2 protocol over secure TLS (HTTPS). |
| **TR-003** | Response Schema Format | Sandbox responses must return with a `Content-Type: application/json` header, containing parseable JSON objects. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn the basics of calling APIs, visually building connections, and validating JSON structures without programming complexity. |
| **Instructor / Reviewer** | Evaluation | Needs to confirm that the trainee set up both environments, structured a clean workspace, and logged a successful mockup API execution. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's corporate/local workstation has unrestricted outbound network rules for port 443 (HTTPS) to contact external public sandboxes.
*   **Constraint 1 (CON-001):** Public mock sandboxes are shared resources; rate limiting or occasional server downtime is possible, requiring fallback endpoints.
