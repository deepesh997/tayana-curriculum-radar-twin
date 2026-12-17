# Test Plan: N8N Hands-On API Integration Course
## Topic 3: Working with JSON Data

This document outlines the test cases and validation criteria to verify that a trainee can parse nested JSON data structures, navigate object properties using dot notation, reference array items by index numbers, map dynamic expressions inside subsequent nodes, and review output schemas.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n visual editor canvas (local or cloud).
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 2 is completed. The trainee has a blank n8n canvas.
*   **Pre-requisites:**
    *   No external API configurations are required; the mock JSON data is defined in-memory.

---

### 2. Test Cases

Below is the list of test cases to verify the JSON Data learning objectives.

#### Test Case 1: Configure Nested JSON Payload
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Set up a mock node containing nested keys and arrays.
*   **Steps:**
    1. Add an **Edit Fields (Set)** node named `Mock Invoice Data`.
    2. Switch settings to **Using JSON** and paste the receipt JSON model.
    3. Click **Test step**.
*   **Expected Result:** The JSON is parsed successfully, listing the nested keys and array items in the schema display.
*   **Priority:** High

---

#### Test Case 2: Resolve Dot-Notation Expressions
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`, `REQ-004`
*   **Description:** Retrieve values from nested parent-child hierarchies.
*   **Steps:**
    1. Connect a new Set node named `Extract Customer Data` to `Mock Invoice Data`.
    2. Add a String field `customerEmail` with expression: `{{ $json.customer.contact.email }}`.
    3. Add a String field `fullName` with expression: `{{ $json.customer.firstName }} {{ $json.customer.lastName }}`.
    4. Click **Test step**.
*   **Expected Result:** The variables resolve correctly during execution, returning `"johndoe@example.com"` and `"John Doe"` respectively.
*   **Priority:** High

---

#### Test Case 3: Array Index Value Access
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Retrieve the first index element of a list.
*   **Steps:**
    1. In the `Extract Customer Data` node, add string field `firstItemName` with expression: `{{ $json.purchasedItems[0].name }}`.
    2. Add number field `firstItemPrice` with expression: `{{ $json.purchasedItems[0].price }}`.
    3. Click **Test step**.
*   **Expected Result:** The node resolves the index references, outputting `"Wireless Mouse"` and `25.99` respectively.
*   **Priority:** High

---

#### Test Case 4: Validate n8n Expression Live Preview
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Check that n8n displays dynamic preview evaluations.
*   **Steps:**
    1. Open the expression editor panel for any variable.
    2. Type in a path reference (e.g. `{{ $json.receiptId }}`).
    3. Observe the "Result" preview window under the textbox.
*   **Expected Result:** The editor displays a live preview matching `"REC-9988"`, validating that expression syntax compiles correctly in real-time.
*   **Priority:** Medium

---

#### Test Case 5: Map Variables in Outbound POST Payload
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Map extracted values from a previous node to populate an HTTP request body.
*   **Steps:**
    1. Connect an HTTP Request node to `Extract Customer Data`.
    2. Set method to POST and specify a JSON body utilizing the dynamic templates:
       `"title": "New Purchase for {{ $json.fullName }}"`
    3. Click **Test step** and inspect the request details.
*   **Expected Result:** n8n compiles the payload dynamically and transmits `"title": "New Purchase for John Doe"` in the outbound request body.
*   **Priority:** High

---

#### Test Case 6: Out-of-Bounds Index Handling
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-003`
*   **Description:** Verify how n8n expressions handle index ranges that exceed the array size.
*   **Steps:**
    1. Add a temporary field with expression: `{{ $json.purchasedItems[5].name }}`.
    2. Check the live preview evaluation.
*   **Expected Result:** The evaluation box resolves to `undefined` or returns an empty value, without crashing the workflow or preventing node execution.
*   **Priority:** Medium
