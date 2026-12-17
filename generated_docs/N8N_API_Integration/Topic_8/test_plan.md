# Test Plan: N8N Hands-On API Integration Course
## Topic 8: Integrating Multiple APIs Together

This document outlines the test cases and validation criteria to verify that a trainee can build automated multi-node API orchestration pipelines, map data schemas between distinct services, resolve lookups, propagate correlation IDs, and maintain state parameters across execution runs.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor canvas (local or cloud).
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 7 is completed. The trainee is logged into the n8n console.
*   **Pre-requisites:**
    *   Outbound internet access is enabled to communicate with public API mock endpoints (`postman-echo.com` and `jsonplaceholder.typicode.com`).

---

### 2. Test Cases

Below is the list of test cases to verify the API Orchestration learning objectives.

#### Test Case 1: Configure Multi-Step API Orchestration Chain
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Chain at least three distinct service endpoints/nodes together.
*   **Steps:**
    1. Connect nodes in sequence: `Manual Trigger` -> `Incoming Support Ticket` -> `Initialize Transaction` -> `Customer Database Lookup` -> `Log to Database` -> `Send Notification Alert`.
    2. Click **Test workflow**.
*   **Expected Result:** The entire chain executes sequentially, passing variables downstream without node crash errors.
*   **Priority:** High

---

#### Test Case 2: Translate and Map Different API Schemas
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Format variables from one API format to match another.
*   **Steps:**
    1. In the `Log to Database` node body, map `details` to the `issueDescription` string from the parent node.
    2. Run the node and verify that the target mock database receives the formatted schema.
*   **Expected Result:** The node correctly maps and translates the property names to match the database API requirement.
*   **Priority:** High

---

#### Test Case 3: Resolve Database Customer ID via Lookup Caching
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Resolve customer ID by mapping emails to database IDs in-memory.
*   **Steps:**
    1. In the `Customer Database Lookup` node, verify that email `alice@example.com` maps to `CUST-7744`.
    2. In the execution output payload, inspect the generated `customerId` value.
*   **Expected Result:** The output contains `"customerId": "CUST-7744"`, matching the conditional lookup rule.
*   **Priority:** High

---

#### Test Case 4: Propagate Correlation ID Across Downstream Nodes
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Pass the correlation Transaction ID as an HTTP header to downstream requests.
*   **Steps:**
    1. Verify that `Log to Database` sets the header `X-Correlation-ID` value to `{{ $json.transactionId }}`.
    2. Run the node and review the HTTP request metadata in the console logs.
*   **Expected Result:** The request contains the unique correlation transaction ID header.
*   **Priority:** High

---

#### Test Case 5: Trigger Notification Dispatch on Success Status
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`, `TR-003`
*   **Description:** Trigger a notification mapping properties from the database output and ancestor nodes.
*   **Steps:**
    1. Run the `Send Notification Alert` node.
    2. Verify that the request body maps the recipient to the customer email from `Initialize Transaction`.
*   **Expected Result:** The notification POST payload resolves containing `alice@example.com` and the correct transaction ID.
*   **Priority:** High

---

#### Test Case 6: State Retention across Multi-Node Paths
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-001`
*   **Description:** Confirm that data from initial nodes is preserved at the end of the chain.
*   **Steps:**
    1. Open the output logs for the final node `Send Notification Alert`.
    2. Verify that the email recipient can be referenced from the ancestor node `Initialize Transaction`.
*   **Expected Result:** The execution engine resolves variables from nodes situated multiple hops upstream, proving state retention.
*   **Priority:** Medium
