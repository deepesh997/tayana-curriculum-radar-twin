# Test Plan: N8N Hands-On Beginner Course
## Topic 11: HTTP Request Node

This document outlines the test cases and validation criteria to verify that a trainee can successfully use the HTTP Request node in n8n to call external public APIs using GET and POST methods, and check the received JSON data.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 11 HTTP Request Node Workflow` loaded, consisting of:
    *   Manual Trigger -> HTTP Request GET (Fetch User) -> Edit Fields (Prepare Post Payload) -> HTTP Request POST (Send Custom Post).
*   **Pre-requisites:**
    *   Outbound internet connection to access `https://jsonplaceholder.typicode.com`.

---

### 2. Test Cases

Below is the list of test cases to verify the HTTP Request Node learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 11 HTTP Request Node Workflow` and save.
*   **Expected Result:** The workflow is saved under the correct name.
*   **Priority:** High

---

#### Test Case 2: HTTP Request GET Node Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the GET node is configured with correct request details.
*   **Steps:**
    1. Open the configuration of the HTTP Request node named `Fetch User`.
    2. Check Method: `GET`.
    3. Check URL: `https://jsonplaceholder.typicode.com/users/1`.
*   **Expected Result:** Parameters match a standard HTTP GET request to the mock user endpoint.
*   **Priority:** High

---

#### Test Case 3: GET Execution & Response Inspection
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-004`, `REQ-005`
*   **Description:** Verify that the GET request runs successfully and returns parsed JSON.
*   **Steps:**
    1. Execute the `Fetch User` node (Test step).
    2. Check the output panel (JSON view).
*   **Expected Result:** 
    *   Node turns green.
    *   Output matches the mock user JSON containing keys: `id`, `name`, `username`, `email`, etc.
*   **Priority:** High

---

#### Test Case 4: Prepare Post Payload (Edit Fields) Configuration
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify mock post fields are prepared based on the retrieved user data.
*   **Steps:**
    1. Open the `Prepare Post Payload` node configuration (Edit Fields).
    2. Check mapped fields under "Fields to Set":
       *   `title` (String): Mapped dynamically using expression `User Post by {{ $json.name }}`
       *   `body` (String): Mapped dynamically using expression `Email: {{ $json.email }}`
*   **Expected Result:** Mappings resolve properly using data from the preceding `Fetch User` node.
*   **Priority:** High

---

#### Test Case 5: HTTP Request POST Node Configuration
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-002`, `REQ-003`
*   **Description:** Verify that the POST node is configured to send payload fields.
*   **Steps:**
    1. Open the configuration of the HTTP Request node named `Send Custom Post`.
    2. Check Method: `POST`.
    3. Check URL: `https://jsonplaceholder.typicode.com/posts`.
    4. Check Send Body: Enabled (checked).
    5. Check Content Type: `JSON`.
    6. Verify that body parameters pass `title` and `body` from the preceding node.
*   **Expected Result:** Node is configured to issue a POST request containing a JSON payload.
*   **Priority:** High

---

#### Test Case 6: End-to-End Execution
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that running the complete workflow successfully executes GET and POST calls.
*   **Steps:**
    1. Click the **Test workflow** button in n8n.
    2. Inspect all execution blocks.
*   **Expected Result:**
    *   All nodes run successfully and turn green.
    *   The final `Send Custom Post` node output displays a `201 Created` response payload including the mock generated `id` (e.g., `101`).
*   **Priority:** High
