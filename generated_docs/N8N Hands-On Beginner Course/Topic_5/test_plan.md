# Test Plan: N8N Hands-On Beginner Course
## Topic 5: Expressions & Variables

This document outlines the test cases and validation criteria to verify that a trainee can successfully use n8n expressions to reference variables dynamically, combine strings, change text case, and format dates using Luxon helper functions.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 5 Expressions Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Set Student Info) -> Edit Fields (Format and Transform).

---

### 2. Test Cases

Below is the list of test cases to verify the expressions and variables objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 5 Expressions Workflow` and save.
*   **Expected Result:** The workflow is saved in the database under the correct name.
*   **Priority:** High

---

#### Test Case 2: Student Info Node Verification
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the `Set Student Info` node has the correct mock attributes configured.
*   **Steps:**
    1. Open the configuration of the `Set Student Info` node.
    2. Check the parameters under "Fields to Set".
*   **Expected Result:** Three fields are present:
    *   `firstName` type: String, value: `alex`
    *   `lastName` type: String, value: `smith`
    *   `birthDate` type: String, value: `1998-04-12T10:15:30.000Z`
*   **Priority:** High

---

#### Test Case 3: String Concatenation & Casing
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify the trainee has successfully combined the first and last name fields and converted the entire string to uppercase.
*   **Steps:**
    1. Open the configuration of the `Format and Transform` node.
    2. Verify the value field of `fullNameUpperCase` contains `{{ ($json.firstName + ' ' + $json.lastName).toUpperCase() }}`.
    3. Run the workflow and verify the value in the output JSON.
*   **Expected Result:**
    *   The expression evaluates dynamically without errors.
    *   The output JSON displays `"fullNameUpperCase": "ALEX SMITH"`.
*   **Priority:** High

---

#### Test Case 4: Date Formatting Verification
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify the trainee has parsed the birthDate string using `$dateTime` Luxon commands and formatted it.
*   **Steps:**
    1. Open the configuration of the `Format and Transform` node.
    2. Verify the value field of `formattedBirthDate` contains `{{ $dateTime.fromISO($json.birthDate).toFormat('MMMM dd, yyyy') }}`.
    3. Run the workflow and inspect the output JSON.
*   **Expected Result:**
    *   The expression successfully parses the ISO string.
    *   The output JSON displays `"formattedBirthDate": "April 12, 1998"`.
*   **Priority:** High

---

#### Test Case 5: Current Date Expression Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Verify the trainee has generated the current date dynamically using the global `$now` variable and formatted it correctly.
*   **Steps:**
    1. Open the configuration of the `Format and Transform` node.
    2. Verify the value field of `processedDate` contains `{{ $now.toFormat('yyyy-MM-dd') }}`.
    3. Run the workflow and inspect the output JSON.
*   **Expected Result:**
    *   The expression dynamically fetches the current execution date.
    *   The output JSON displays `"processedDate"` formatted as `YYYY-MM-DD` (matching the current date at the time of execution).
*   **Priority:** High

---

#### Test Case 6: Final Output Schema Validation
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify that the final execution output contains only the specified transformed and formatted fields.
*   **Steps:**
    1. Run the entire workflow.
    2. View the output of the `Format and Transform` node in JSON mode.
*   **Expected Result:** The output JSON contains the expected fields with correct values:
    - `fullNameUpperCase` : `"ALEX SMITH"`
    - `formattedBirthDate` : `"April 12, 1998"`
    - `processedDate` : Current Date (formatted `yyyy-MM-dd`)
*   **Priority:** High
