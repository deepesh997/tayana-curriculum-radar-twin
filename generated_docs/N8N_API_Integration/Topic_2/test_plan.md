# Test Plan: N8N Hands-On API Integration Course
## Topic 2: Making Your First API Calls

This document outlines the test cases and validation criteria to verify that a trainee can successfully construct and execute GET, POST, PUT, and DELETE requests, configure query parameters, format JSON request bodies, and parse HTTP response status codes.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor dashboard (local or cloud) and Postman Desktop Client.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 1 is completed. The trainee has active workspaces in Postman and n8n.
*   **Pre-requisites:**
    *   Outbound internet access is enabled to communicate with the public mock server (`https://reqres.in`).

---

### 2. Test Cases

Below is the list of test cases to verify the API Calls learning objectives.

#### Test Case 1: Configure URL Query Parameters
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that query parameters are correctly formatted and sent to the server.
*   **Steps:**
    1. In n8n, add an HTTP Request node set to **GET**.
    2. Set URL to `https://reqres.in/api/users`.
    3. Add query parameter `page` = `2`.
    4. Click **Test step** and inspect the parsed URL in the request logs.
*   **Expected Result:** The node executes successfully (HTTP `200 OK`) and returns a JSON payload containing the array of user records for page 2.
*   **Priority:** High

---

#### Test Case 2: Execute POST Request with JSON Body
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`, `REQ-004`
*   **Description:** Send a POST request containing a raw JSON object to create a resource.
*   **Steps:**
    1. Set the n8n HTTP Request node method to **POST**.
    2. Set URL to `https://reqres.in/api/users`.
    3. Set body format to JSON and enter raw JSON:
       ```json
       {
         "name": "Alice Smith",
         "job": "Software Engineer"
       }
       ```
    4. Click **Test step**.
*   **Expected Result:** The server responds with status code `201 Created` and returns the created user record containing the name, job, a unique ID, and a timestamp.
*   **Priority:** High

---

#### Test Case 3: Execute PUT Record Update
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-004`
*   **Description:** Send a PUT request containing updated parameters to replace a record.
*   **Steps:**
    1. Set HTTP Request node method to **PUT**.
    2. Set URL to `https://reqres.in/api/users/2`.
    3. Input the replacement JSON body:
       ```json
       {
         "name": "Alice Jones",
         "job": "Lead Engineer"
       }
       ```
    4. Click **Test step**.
*   **Expected Result:** The server responds with status code `200 OK` and returns the updated parameters with an `updatedAt` field.
*   **Priority:** High

---

#### Test Case 4: Execute DELETE Request
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Send a DELETE request to verify resource deletion status codes.
*   **Steps:**
    1. Set HTTP Request node method to **DELETE**.
    2. Set URL to `https://reqres.in/api/users/2`.
    3. Click **Test step**.
*   **Expected Result:** The server responds with status code `204 No Content` (or `200 OK`), confirming success.
*   **Priority:** High

---

#### Test Case 5: Parse Custom HTTP Request Headers
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Set custom headers (e.g. Content-Type) and verify transmission.
*   **Steps:**
    1. In Postman, set up a POST request.
    2. Go to the **Headers** tab and add key `Content-Type` with value `application/json`.
    3. Send the request and check the request payload details in the console logs.
*   **Expected Result:** The headers table lists the Content-Type key, and the server receives the request matching the JSON type.
*   **Priority:** Medium

---

#### Test Case 6: Verify End-to-End CRUD Workflow Execution
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`, `REQ-006`
*   **Description:** Execute a sequential CRUD chain in n8n and audit status logs.
*   **Steps:**
    1. Connect nodes: `Manual Trigger` -> `POST (Create)` -> `PUT (Update)` -> `DELETE (Delete)`.
    2. Rename workflow to `N8N CRUD Verification Workflow` and click **Save**.
    3. Click **Test workflow**.
*   **Expected Result:** Every node in the sequence shows a green checkmark indicating successful status resolution.
*   **Priority:** High
