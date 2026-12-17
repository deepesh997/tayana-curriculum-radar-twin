# Lesson 13: HTTP & REST APIs
## Concept Guide • Topic 13: HTTP & REST APIs

---

### Overview

Enterprise integrations require communicating with external cloud applications. While Power Automate features standard built-in connectors for common applications, custom or proprietary software often lacks pre-made cards. 

To bridge this gap, developers use the **HTTP** connector to communicate directly with external **REST APIs** (Representational State Transfer Application Programming Interfaces) using raw web requests.

---

### 1. HTTP Verbs (Methods)

RESTful APIs perform operations on resources using standard HTTP verbs:

```mermaid
graph TD
    A[HTTP Methods] --> B[GET]
    A --> C[POST]
    A --> D[PUT / PATCH]
    A --> E[DELETE]
    B -->|Retrieve Data| F[Read a resource, returns status 200]
    C -->|Create Data| G[Create a new resource, returns status 201]
    D -->|Update Data| H[Modify an existing resource, returns status 200]
    E -->|Remove Data| I[Delete a resource, returns status 200/204]
```

* **GET:** Retrieves data from the server. It does not alter server state. (Example: fetching a customer profile by ID).
* **POST:** Submits new data to the server to create a resource. It requires a Request Body containing parameters. (Example: creating a new sales ticket).
* **PUT:** Replaces an entire existing resource with a updated payload.
* **PATCH:** Partially updates an existing resource (e.g. updating *only* the status field of an invoice).
* **DELETE:** Purges a resource from the server.

---

### 2. Request Structure

An HTTP request sent from Power Automate contains three components:
1. **URI (Uniform Resource Identifier):** The endpoint URL (e.g., `https://api.company.com/v1/customers`).
2. **Headers:** Metadata parameters that define the transaction context.
   * `Content-Type: application/json` tells the server the payload body is written in JSON.
   * `Authorization: Bearer <token>` passes credential keys to log in.
3. **Body:** The data payload sent during POST, PUT, or PATCH requests, structured in JSON.

---

### 3. Response Structure & Status Codes

After receiving the request, the server returns:
1. **Status Code:** An integer indicating the outcome of the request:
   * **2xx (Success):** `200 OK` (standard success), `201 Created` (resource created).
   * **4xx (Client Error):** `400 Bad Request` (syntax typo), `401 Unauthorized` (invalid API key), `404 Not Found` (invalid URL/record missing).
   * **5xx (Server Error):** `500 Internal Server Error` (server crashed).
2. **Response Body:** The data returned by the server, typically formatted in JSON.
3. **Response Headers:** Metadata returned by the server (e.g. rate limit limits).

---

### 4. Licensing & Developer Plan Sandbox Access

The **HTTP** connector is a **Premium** connector. If a flow contains this card, it requires a paid Power Automate license to run in production.

#### Free Alternative for Training
Trainees can sign up for the free **Power Apps Developer Plan**. This plan provides a dedicated personal sandbox environment where you can build, test, and run flows containing premium connectors (like HTTP or SQL) entirely for free for learning purposes.
* *Constraint:* Flows created inside a developer environment cannot be shared with other users or deployed into production until a license is purchased.
 Richmond, USA
