# Test Plan: N8N Hands-On Beginner Course
## Topic 12: API & Data Storage Integration

This document outlines the test cases and validation criteria to verify that a trainee can successfully combine the HTTP Request node and Google Sheets node in n8n to fetch external API data and store it in a spreadsheet.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 12 API and Data Storage Integration Workflow` loaded, consisting of:
    *   Manual Trigger -> HTTP Request GET (Fetch API Users) -> Google Sheets (Store Users in Sheet).
*   **Pre-requisites:**
    *   Google Sheets credentials created and verified in n8n (green checkmark).
    *   A target Google Sheet exists with headers in row 1: `ID`, `Name`, `Email`, `Company`.
    *   Outbound internet access to query the public API.

---

### 2. Test Cases

Below is the list of test cases to verify the API & Data Storage Integration learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 12 API & Data Storage Integration Workflow` and save.
*   **Expected Result:** The workflow is saved under the correct name.
*   **Priority:** High

---

#### Test Case 2: HTTP Request GET Node Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the HTTP Request node is configured correctly to fetch multiple users.
*   **Steps:**
    1. Open the configuration of the HTTP Request node named `Fetch API Users`.
    2. Check Method: `GET`.
    3. Check URL: `https://jsonplaceholder.typicode.com/users`.
*   **Expected Result:** Parameters are set to query the list of users from JSONPlaceholder.
*   **Priority:** High

---

#### Test Case 3: API Response Verification
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-004`
*   **Description:** Verify that running the GET request returns an array of multiple user objects.
*   **Steps:**
    1. Run **Test step** on the `Fetch API Users` node.
    2. Inspect the output panel.
*   **Expected Result:** The output contains 10 items (user records) as a structured array of JSON objects.
*   **Priority:** High

---

#### Test Case 4: Google Sheets Node Configuration & Document ID
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-002`, `REQ-005`
*   **Description:** Verify that the Google Sheets node has correct target spreadsheet configuration.
*   **Steps:**
    1. Open the Google Sheets node named `Store Users in Sheet`.
    2. Check Operation: `Append` (or `Append Row`).
    3. Verify Google Sheets credentials are selected.
    4. Check that Document (Spreadsheet ID) and Sheet (tab name, e.g. `Sheet1`) are entered.
*   **Expected Result:** The node is set up to append rows to the correct target sheet.
*   **Priority:** High

---

#### Test Case 5: Nested Field Mapping Configuration
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that dynamic expression mapping matches both flat and nested properties.
*   **Steps:**
    1. Open the configuration of the `Store Users in Sheet` node.
    2. Check columns mapping:
       *   `ID` mapped to `{{ $json.id }}`
       *   `Name` mapped to `{{ $json.name }}`
       *   `Email` mapped to `{{ $json.email }}`
       *   `Company` mapped to `{{ $json.company.name }}` (nested path)
*   **Expected Result:** Column names match spreadsheet headers, and dynamic expressions map the correct JSON keys.
*   **Priority:** High

---

#### Test Case 6: End-to-End Execution and Iteration Loop
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-004`, `REQ-006`
*   **Description:** Verify that executing the workflow iterates through all API items and appends them to the sheet.
*   **Steps:**
    1. Verify the target Google Sheet has headers `ID`, `Name`, `Email`, `Company` and is empty otherwise.
    2. Click the **Test workflow** button in n8n.
    3. Verify both nodes turn green.
    4. Inspect the target Google Sheet document.
*   **Expected Result:** 
    *   Both nodes run successfully.
    *   The Google Sheet contains 10 newly appended rows, representing all 10 users returned by the mock API.
    *   The `Company` column successfully displays the company name for each user.
*   **Priority:** High
