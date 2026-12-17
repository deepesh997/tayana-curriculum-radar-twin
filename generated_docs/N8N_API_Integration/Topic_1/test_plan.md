# Test Plan: N8N Hands-On API Integration Course
## Topic 1: Setting Up Your API Development Environment

This document outlines the test cases and validation criteria to verify that a trainee can successfully set up their local Postman and n8n workspaces, connect to a public REST mock sandbox, trigger manual API requests, and execute automated GET workflows.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor portal (local or cloud) and Postman Desktop Client.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Workstation has compatible browsers installed, administrative permissions to run setups, and internet connectivity.
*   **Pre-requisites:**
    *   No specialized credentials or server configurations are required for this beginner workspace setup.

---

### 2. Test Cases

Below is the list of test cases to verify the API Development Environment setup learning objectives.

#### Test Case 1: Postman Installation & Workspace Setup
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that Postman is installed and a custom workspace is created.
*   **Steps:**
    1. Download and run the Postman installer.
    2. Open Postman and complete registration.
    3. Click **Workspaces** -> **Create Workspace**.
    4. Name the workspace `n8n_API_Trainee_Workspace`, set visibility to **Personal**, and click save.
*   **Expected Result:** The workspace dashboard initializes and displays a blank workspace page without errors.
*   **Priority:** High

---

#### Test Case 2: Launch and Access n8n Interface
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that the n8n visual editor canvas can be accessed locally or in the cloud.
*   **Steps:**
    1. If using n8n cloud, log into your personal URL (e.g. `https://yourdomain.n8n.cloud`).
    2. If self-hosting, open terminal, run `n8n start`, and go to `http://localhost:5678` in your browser.
    3. Verify access to the main dashboard and workflow creation canvas.
*   **Expected Result:** The n8n workspace editor opens, displaying a blank grid canvas.
*   **Priority:** High

---

#### Test Case 3: Execute GET Request in Postman
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `REQ-005`
*   **Description:** Verify that Postman can execute a mock GET query and retrieve JSON data.
*   **Steps:**
    1. In Postman, open a new request tab.
    2. Set method to **GET**.
    3. Input URL `https://jsonplaceholder.typicode.com/users` and click **Send**.
*   **Expected Result:**
    *   Response status code is `200 OK`.
    *   The body contains a JSON array containing user objects.
    *   Response size is greater than 1 KB and response time is logged.
*   **Priority:** High

---

#### Test Case 4: Configure HTTP Request Node in n8n
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Add and set parameters on n8n HTTP Request node.
*   **Steps:**
    1. Open your n8n workflow canvas.
    2. Add a **Manual Trigger** node.
    3. Connect its output to a new **HTTP Request** node.
    4. Set parameters in the node sidebar:
       *   **Method:** `GET`
       *   **URL:** `https://jsonplaceholder.typicode.com/users`
       *   **Authentication:** `None`
    5. Click **Test step**.
*   **Expected Result:** The node configuration is accepted, and testing the individual step returns the valid array of mock users.
*   **Priority:** High

---

#### Test Case 5: End-to-End Workflow Test Execution
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`, `REQ-006`
*   **Description:** Run the full workflow manually and inspect output schemas.
*   **Steps:**
    1. Connect the Manual Trigger to the HTTP Request node.
    2. Click **Test workflow** at the bottom-center.
    3. Click on the **HTTP Request** node to inspect execution results.
*   **Expected Result:** A green checkmark appears on both nodes, and the schema output displays the array of retrieved user JSON records.
*   **Priority:** High

---

#### Test Case 6: Rename and Save Workflow Configuration
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-008`
*   **Description:** Verify that the workflow can be saved under a custom name.
*   **Steps:**
    1. In n8n, click on the workflow title and edit it to `My First API GET Workflow`.
    2. Click **Save** in the top-right corner.
    3. Return to the n8n main menu, go to **Workflows**, and verify that the saved file appears in the list.
*   **Expected Result:** The workflow is saved successfully and is visible under the new name.
*   **Priority:** Medium
