# Test Plan: N8N Hands-On Beginner Course
## Topic 3: Working with Core Nodes & Data Mapping

This document outlines the test cases and validation criteria to verify that a trainee can successfully use the Edit Fields (Set) node to create typed fields, modify values, map existing variables, and perform calculations.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 3 Core Nodes Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Set Original Data) -> Edit Fields (Modify & Map).

---

### 2. Test Cases

Below is the list of test cases to verify the core nodes objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 3 Core Nodes Workflow` and save.
*   **Expected Result:** The workflow is saved in the database under the correct name.
*   **Priority:** High

---

#### Test Case 2: Initial Data Fields Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`, `REQ-002`
*   **Description:** Verify the first node is named "Set Original Data" and contains the correct fields and types.
*   **Steps:**
    1. Open the configuration of `Set Original Data`.
    2. Check the parameters under "Fields to Set".
*   **Expected Result:** Three fields are present:
    *   `productName` type: String, value: `Wireless Mouse`
    *   `basePrice` type: Number, value: `25`
    *   `isAvailable` type: Boolean, value: `true`
*   **Priority:** High

---

#### Test Case 3: Modify Existing Field value
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that the second node modifies the value of `isAvailable` from true to false.
*   **Steps:**
    1. Run the entire workflow.
    2. Open the output viewer of the second node.
    3. Look at the `isAvailable` key in the JSON output.
*   **Expected Result:** The output value of `isAvailable` is `false` (overwritten from its initial value of `true`).
*   **Priority:** High

---

#### Test Case 4: Variable Mapping Verification
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Verify the trainee has mapped the value of `productName` into a new field `inventoryLabel` using a dynamic expression.
*   **Steps:**
    1. Open the configuration of the second node (`Modify & Map`).
    2. Check the value field of `inventoryLabel`.
    3. Run the workflow and verify the value in the output panel.
*   **Expected Result:**
    *   The value field contains the expression: `{{ $json.productName }}`.
    *   The output JSON displays `"inventoryLabel": "Wireless Mouse"`.
*   **Priority:** High

---

#### Test Case 5: Calculation and Math Expression Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify the trainee has added a mathematical calculation to compute the price with tax.
*   **Steps:**
    1. Open the configuration of the second node.
    2. Verify the value field of `priceWithTax` contains `{{ $json.basePrice * 1.1 }}`.
    3. Inspect the executed output panel.
*   **Expected Result:**
    *   The parameter evaluates the expression dynamically.
    *   The output JSON displays `"priceWithTax": 27.5`.
*   **Priority:** High

---

#### Test Case 6: Schema Integrity check
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that the final execution output has all the required keys.
*   **Steps:**
    1. View the JSON output from the final node.
*   **Expected Result:** The JSON object contains exactly these keys and values:
    *   `productName` : `"Wireless Mouse"`
    *   `basePrice` : `25`
    *   `isAvailable` : `false`
    *   `inventoryLabel` : `"Wireless Mouse"`
    *   `priceWithTax` : `27.5`
*   **Priority:** High
