# Test Plan: N8N Hands-On Beginner Course
## Topic 4: JSON & Data Structure Basics

This document outlines the test cases and validation criteria to verify that a trainee can successfully use n8n to generate, inspect, and extract values from nested JSON structures and arrays using dot and bracket expressions.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 4 JSON Basics Workflow` loaded, consisting of:
    *   Manual Trigger -> Code (Mock Nested JSON Data) -> Edit Fields (Extract Values).

---

### 2. Test Cases

Below is the list of test cases to verify the JSON and data structure basics objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 4 JSON Basics Workflow` and save.
*   **Expected Result:** The workflow is saved in the database under the correct name.
*   **Priority:** High

---

#### Test Case 2: Mock Data Node and Payload Verification
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`, `REQ-002`
*   **Description:** Verify the Code node is named "Mock Nested JSON Data" and outputs the correct nested customer object, status string, and orders array.
*   **Steps:**
    1. Open the Code node (`Mock Nested JSON Data`) configuration panel.
    2. Inspect the JavaScript code block to ensure it matches the specified payload code.
    3. Run the node and toggle the Output panel to the JSON view.
*   **Expected Result:**
    *   The Code node executes successfully.
    *   The output JSON displays collapsible structures for `customer` (Object) and `orders` (Array), and a flat string for `status`.
*   **Priority:** High

---

#### Test Case 3: Single Value Extraction
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify the trainee has successfully mapped the nested `customer.name` field to a new top-level field `customerName`.
*   **Steps:**
    1. Open the configuration panel of the `Extract Values` node.
    2. Verify the value field of `customerName` contains the expression `{{ $json.customer.name }}`.
    3. Run the workflow and inspect the output of `Extract Values`.
*   **Expected Result:**
    *   The expression evaluates dynamically without errors.
    *   The output field `"customerName"` contains `"Jane Doe"`.
*   **Priority:** High

---

#### Test Case 4: Access Nested Value
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Verify the trainee has mapped the nested sub-property `customer.address.city` to a top-level field `cityOfCustomer` using dot notation.
*   **Steps:**
    1. Open the configuration panel of the `Extract Values` node.
    2. Verify the value field of `cityOfCustomer` contains the expression `{{ $json.customer.address.city }}`.
    3. Run the workflow and inspect the output of `Extract Values`.
*   **Expected Result:**
    *   The expression evaluates dot-notation levels correctly.
    *   The output field `"cityOfCustomer"` contains `"New York"`.
*   **Priority:** High

---

#### Test Case 5: Array Index Access
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify the trainee has mapped the first item's total field from the `orders` array using bracket indexing.
*   **Steps:**
    1. Open the configuration panel of the `Extract Values` node.
    2. Verify the value field of `firstOrderTotal` contains the expression `{{ $json.orders[0].total }}`.
    3. Run the workflow and inspect the output of `Extract Values`.
*   **Expected Result:**
    *   The expression resolves index `0` of the `orders` array.
    *   The output field `"firstOrderTotal"` contains `45.99` (Number type).
*   **Priority:** High

---

#### Test Case 6: Final Output Schema Validation
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that the final execution output from the `Extract Values` node contains only the specified extracted fields and types.
*   **Steps:**
    1. Run the entire workflow.
    2. View the output of the `Extract Values` node in JSON mode.
*   **Expected Result:** The output JSON object is flat and contains exactly these fields and values:
    ```json
    [
      {
        "customerName": "Jane Doe",
        "cityOfCustomer": "New York",
        "firstOrderTotal": 45.99
      }
    ]
    ```
*   **Priority:** High
