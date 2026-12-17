# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 13: HTTP & REST APIs

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 13 - HTTP & REST APIs |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through integrating external web services using **HTTP & REST APIs** inside Power Automate. Trainees will learn the core concepts of RESTful architectures: how to construct web requests using standard HTTP verbs (GET, POST, PUT, PATCH, DELETE), how to map custom headers and JSON bodies, how to handle API authentication keys, and how to parse status codes and response bodies returned by servers.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Instructing trainees on accessing the premium **HTTP** action card using a free Power Apps Developer Plan environment.
    *   Configuring an **HTTP GET** request to query a public mock endpoint.
    *   Configuring an **HTTP POST** request containing custom JSON body parameters.
    *   Mapping query string parameters and HTTP header keys (e.g. `Content-Type: application/json`).
    *   Parsing API response JSON payloads and validating HTTP status codes (e.g., 200 OK vs 404/400 errors).
*   **Out of Scope:**
    *   Deploying custom hosted API endpoints (all requests must target public mock endpoints).
    *   Configuring complex OAuth 2.0 Client Credentials flow mappings inside custom connector Swagger definitions.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 12.
*   A Power Apps Developer Plan sandbox environment (which enables testing premium actions like HTTP for free).

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Third-Party SaaS Connectivity | Workflows must support retrieving data from external CRM or inventory software that does not feature pre-built connectors. | High |
| **BRD-002** | Transaction Receipt Generation | Workflows must be able to submit post requests to external billing systems and capture the response ID. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Raw Web Requests | Users can configure custom HTTP request actions defining method, URI, headers, and body. | High |
| **PRD-002** | Payload Response Extraction | The workflow engine exposes response body objects and headers dynamically for downstream mapping. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Developer Sandbox | Trainees shall execute the exercises within a developer environment enabling the premium **HTTP** action card. | High |
| **FR-002** | GET Web Request | The system shall execute an **HTTP GET** request targeting public URL `https://jsonplaceholder.typicode.com/posts/1`. | High |
| **FR-003** | GET Output Map | The flow shall extract and write the GET response `title` property to a OneDrive file. | High |
| **FR-004** | POST Web Request | The system shall execute an **HTTP POST** request targeting `https://jsonplaceholder.typicode.com/posts`. | High |
| **FR-005** | POST Content Body | The POST request shall send custom headers (`Content-Type: application/json`) and a JSON body containing `title`, `body`, and `userId`. | High |
| **FR-006** | Response Validation | The flow shall evaluate the returned HTTP status code, verifying it equals `201` (Created) for POST or `200` (OK) for GET. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | API tokens or keys passed in headers must be protected in run history logs using Secure Inputs/Outputs settings. | Security check |
| **NFR-002** | Performance | The HTTP action must complete execution and return the payload within 2 seconds. | Run history trace |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | HTTP Action Selection | The flow must invoke the card labeled: **HTTP - HTTP** (Premium). |
| **TR-002** | JSON Post Schema | The post body must compile as: <br>`{ "title": "...", "body": "...", "userId": 1 }` |
| **TR-003** | Status Check Expression | The success conditional expression must be: <br>`equals(outputs('HTTP_Action')?['statusCode'], 201)` |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Integrator, I want to fetch details from a public web server using GET, so that I can log database catalog names dynamically. | **Given** a public GET URL, **When** the flow runs, **Then** the response status is 200 and the JSON content body is retrieved. | High | `FR-002`, `FR-003` |
| **US-002** | As an Operations Clerk, I want to submit logs to a remote system using POST, so that external transaction IDs are saved. | **Given** a post payload, **When** executed, **Then** the server returns status 201 and the generated record ID is mapped. | High | `FR-004`, `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **REST API GET Queries** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003` | `US-001` |
| **REST API POST Submissions**| `BRD-002` | `PRD-002` | `FR-001`, `FR-004`, `FR-005`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Use the HTTP Action in Power Automate](https://learn.microsoft.com/en-us/power-automate/connectors/custom-connectors/http-action)
*   [REST API Concepts and HTTP Status Codes Reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
