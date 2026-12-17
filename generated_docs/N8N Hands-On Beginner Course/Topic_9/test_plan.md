# Test Plan: N8N Hands-On Beginner Course
## Topic 9: Google Sheets Integration

This document outlines the test cases and validation criteria to verify that a trainee can successfully use n8n to connect to Google Sheets and perform read, append, and update row operations.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 9 Google Sheets Integration Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Mock Customer Data) -> Google Sheets (Append Customer Row) -> Google Sheets (Read Customers) -> Google Sheets (Update Customer Status).
*   **Pre-requisites:**
    *   Google Sheets credentials created and verified in n8n (green checkmark).
    *   A target Google Sheet document exists with headers in row 1: `Name`, `Email`, `Status`.
    *   If using Service Account credentials, the service account email is shared as an "Editor" on the target Google Sheet.

---

### 2. Test Cases

Below is the list of test cases to verify the Google Sheets Integration learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 9 Google Sheets Integration Workflow` and save.
*   **Expected Result:** The workflow is saved under the correct name.
*   **Priority:** High

---

#### Test Case 2: Mock Customer Data Setup
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify the initial mock data fields are configured.
*   **Steps:**
    1. Open the configuration of the `Mock Customer Data` node.
    2. Check the fields under "Fields to Set".
*   **Expected Result:** The node outputs two mock fields:
    *   `customerName` (String): `Charlie Brown`
    *   `customerEmail` (String): `charlie@example.com`
*   **Priority:** High

---

#### Test Case 3: Append Customer Row Node Configuration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-002`, `REQ-003`
*   **Description:** Verify the Google Sheets Append node has correct parameters.
*   **Steps:**
    1. Open the `Append Customer Row` node configuration.
    2. Verify credentials are selected.
    3. Check operation: `Append Row` (or Resource: `Row`, Operation: `Append`).
    4. Check target document (Spreadsheet ID is correct) and sheet tab name (e.g. `Sheet1`).
    5. Inspect mapping:
       *   `Name` mapped to `{{ $json.customerName }}`
       *   `Email` mapped to `{{ $json.customerEmail }}`
       *   `Status` set to static string `Pending`
*   **Expected Result:** Parameters are configured correctly for appending matching keys.
*   **Priority:** High

---

#### Test Case 4: Read Customers Node Configuration
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-001`, `REQ-002`, `REQ-004`
*   **Description:** Verify the Google Sheets Read node has correct parameters.
*   **Steps:**
    1. Open the `Read Customers` node configuration.
    2. Verify credentials are selected.
    3. Check operation: `Read Rows` (or Resource: `Row`, Operation: `Read`).
    4. Verify target document and sheet tab match the Append node settings.
*   **Expected Result:** Parameters are configured to read all rows from the correct spreadsheet.
*   **Priority:** High

---

#### Test Case 5: Update Customer Status Node Configuration
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-001`, `REQ-002`, `REQ-005`
*   **Description:** Verify the Google Sheets Update node lookup settings and values.
*   **Steps:**
    1. Open the `Update Customer Status` node configuration.
    2. Verify credentials are selected.
    3. Check operation: `Update Row` (or Resource: `Row`, Operation: `Update`).
    4. Verify lookup settings:
       *   **Lookup Column:** `Email`
       *   **Lookup Value:** `{{ $json.customerEmail }}`
    5. Verify update mapping:
       *   `Status` set to `Verified`.
*   **Expected Result:** Parameters are set to match the row by email and change the Status field.
*   **Priority:** High

---

#### Test Case 6: End-to-End Execution and Data Integrity
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that executing the complete workflow performs all Sheets operations on the target document.
*   **Steps:**
    1. Open the target Google Sheet in a separate browser tab (observe empty table or original records).
    2. Click the **Test workflow** button in n8n.
    3. Check that all workflow nodes turn green.
    4. Inspect the target Google Sheet document.
*   **Expected Result:** 
    *   All nodes run successfully.
    *   A row with `Name` = `Charlie Brown`, `Email` = `charlie@example.com` is appended.
    *   The `Status` column for `charlie@example.com` has been successfully updated to `Verified`.
*   **Priority:** High
