# Test Plan: N8N Hands-On Beginner Course
## Topic 6: Data Transformation

This document outlines the test cases and validation criteria to verify that a trainee can successfully use n8n to reformat, clean, and map raw data into a structured output using core n8n nodes.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 6 Data Transformation Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Dirty Raw Data) -> Edit Fields (Reformat & Map).

---

### 2. Test Cases

Below is the list of test cases to verify the data transformation objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 6 Data Transformation Workflow` and save.
*   **Expected Result:** The workflow is saved in the database under the correct name.
*   **Priority:** High

---

#### Test Case 2: Dirty Raw Data Node Verification
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the `Dirty Raw Data` node has the correct mock attributes configured.
*   **Steps:**
    1. Open the configuration of the `Dirty Raw Data` node.
    2. Check the parameters under "Fields to Set".
*   **Expected Result:** Three fields are present:
    *   `Raw_Name` type: String, value: `   Jane DOE   `
    *   `contact_email` type: String, value: `  JANE@Example.com `
    *   `phone_number` type: String, value: `  123-456-7890  `
*   **Priority:** High

---

#### Test Case 3: Name Transformation Verification
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `REQ-003`, `REQ-004`
*   **Description:** Verify that the trainee has mapped `Raw_Name` to `cleanName`, trimmed spaces, and converted it to uppercase.
*   **Steps:**
    1. Open the configuration of the `Reformat & Map` node.
    2. Verify the value field of `cleanName` contains `{{ $json.Raw_Name.trim().toUpperCase() }}`.
    3. Run the workflow and inspect the output JSON.
*   **Expected Result:**
    *   The expression resolves without error.
    *   The output JSON displays `"cleanName": "JANE DOE"`.
*   **Priority:** High

---

#### Test Case 4: Email Transformation Verification
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-002`, `REQ-003`, `REQ-004`
*   **Description:** Verify that the trainee has mapped `contact_email` to `cleanEmail`, trimmed spaces, and converted it to lowercase.
*   **Steps:**
    1. Open the configuration of the `Reformat & Map` node.
    2. Verify the value field of `cleanEmail` contains `{{ $json.contact_email.trim().toLowerCase() }}`.
    3. Run the workflow and inspect the output JSON.
*   **Expected Result:**
    *   The expression resolves without error.
    *   The output JSON displays `"cleanEmail": "jane@example.com"`.
*   **Priority:** High

---

#### Test Case 5: Phone Cleanup Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-002`, `REQ-003`
*   **Description:** Verify that the trainee has mapped `phone_number` to `cleanPhone` and trimmed surrounding spaces.
*   **Steps:**
    1. Open the configuration of the `Reformat & Map` node.
    2. Verify the value field of `cleanPhone` contains `{{ $json.phone_number.trim() }}`.
    3. Run the workflow and inspect the output JSON.
*   **Expected Result:**
    *   The expression resolves without error.
    *   The output JSON displays `"cleanPhone": "123-456-7890"`.
*   **Priority:** High

---

#### Test Case 6: Final Output Schema Validation
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify that the final execution output contains only the three new clean fields, and excludes the dirty original parameters.
*   **Steps:**
    1. Run the entire workflow.
    2. View the output of the `Reformat & Map` node in JSON mode.
*   **Expected Result:**
    *   The output JSON is a flat object containing exactly the keys: `cleanName`, `cleanEmail`, and `cleanPhone`.
    *   The original raw keys `Raw_Name`, `contact_email`, and `phone_number` are excluded from the output.
*   **Priority:** High
