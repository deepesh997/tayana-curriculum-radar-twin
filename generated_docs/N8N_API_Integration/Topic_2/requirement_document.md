# Requirement Document: N8N Hands-On API Integration Course
## Topic 2: Making Your First API Calls

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Making Your First API Calls |
| **Course** | N8N - Hands On API Integration Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to construct and execute the five primary HTTP request methods: GET, POST, PUT, PATCH, and DELETE. Trainees will learn to use both Postman and n8n HTTP Request nodes to pass query string parameters, set request headers, format JSON request bodies, and parse status codes representing success, client errors, and server errors.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Understanding HTTP verbs and their appropriate use cases: GET (Retrieve), POST (Create), PUT (Replace), PATCH (Update), and DELETE (Remove).
    *   Constructing URL query strings containing parameters (e.g., `?page=2&limit=5`).
    *   Adding and modifying HTTP Request headers (specifically `Content-Type: application/json` and `User-Agent`).
    *   Formulating structured JSON request bodies for write operations (POST, PUT, PATCH).
    *   Configuring n8n HTTP Request nodes to utilize different request methods and body parameters.
    *   Interpreting HTTP response status codes:
        *   **2xx (Success):** `200 OK`, `201 Created`, `204 No Content`.
        *   **4xx (Client Errors):** `400 Bad Request`, `401 Unauthorized`, `404 Not Found`.
        *   **5xx (Server Errors):** `500 Internal Server Error`, `503 Service Unavailable`.
    *   Viewing execution logs and reviewing output schemas.
*   **Out of Scope:**
    *   Building authentication handshakes (covered in Topic 3).
    *   Using multi-part form data uploads for binary files.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1**.
*   Access to an active n8n instance and Postman Desktop Client.
*   Access to a public mock REST API sandbox (e.g. JSONPlaceholder or ReqRes).

---

### 4. Functional Requirements

Below are the key requirements that the API Calls exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Verb Selection | The user interface shall support selecting GET, POST, PUT, PATCH, and DELETE methods. | High |
| **REQ-002** | URL Parameters | The client shall construct dynamic URL query strings based on user-defined key-value parameters. | High |
| **REQ-003** | Custom Headers | The client shall transmit custom HTTP headers (such as `Content-Type`) defined in the request configuration. | High |
| **REQ-004** | Request Body | The interface shall provide input panels to write raw JSON objects sent as request bodies. | High |
| **REQ-005** | Status Reporting | The system shall capture and render the exact HTTP response status code returning from the target server. | High |
| **REQ-006** | JSON Processing | The client shall accept and parse the JSON payload returned by the mock server. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | JSON Content Serialization | When sending request bodies, the client must automatically serialize raw text parameters into valid `application/json` payloads. |
| **TR-002** | HTTP Method Verbs | The request engine must send valid HTTP/1.1 request packets containing the selected method verb (GET, POST, PUT, PATCH, DELETE) in the packet header. |
| **TR-003** | Status Code Mapping | The system must validate: POST returns `201 Created`, PUT/PATCH/GET returns `200 OK`, and DELETE returns `200 OK` or `204 No Content`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn the differences between HTTP methods, how to send data bodies, and how to verify operation status codes. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully created workflows representing GET, POST, PUT, and DELETE operations, checking logs for correctness. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's mock REST sandbox (e.g. ReqRes) supports mock writing actions (POST, PUT, DELETE).
*   **Constraint 1 (CON-001):** Public mock sandboxes execute operations in-memory. Modifying resources via POST or DELETE returns success status codes, but does not actually alter the permanent database on the shared server.
