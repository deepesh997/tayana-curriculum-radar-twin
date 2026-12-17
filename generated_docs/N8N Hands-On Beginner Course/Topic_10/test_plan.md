# Test Plan: N8N Hands-On Beginner Course
## Topic 10: Gmail Integration

This document outlines the test cases and validation criteria to verify that a trainee can successfully use n8n to connect to Gmail and send personalized emails automatically using dynamic content expressions.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 10 Gmail Integration Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Mock Customer Data) -> Gmail (Send Personalized Email).
*   **Pre-requisites:**
    *   Gmail API credentials configured and verified in n8n (green checkmark).
    *   A valid recipient email address that the trainee can access to verify receipt.

---

### 2. Test Cases

Below is the list of test cases to verify the Gmail Integration learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 10 Gmail Integration Workflow` and save.
*   **Expected Result:** The workflow is saved under the correct name.
*   **Priority:** High

---

#### Test Case 2: Mock Customer Data Setup
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`, `REQ-004`, `REQ-005`
*   **Description:** Verify the initial mock data fields are configured.
*   **Steps:**
    1. Open the configuration of the `Mock Customer Data` node (Edit Fields node).
    2. Check the fields under "Fields to Set".
*   **Expected Result:** The node outputs two mock fields:
    *   `customerName` (String): `Alice Smith`
    *   `customerEmail` (String): A valid test email address (or a placeholder like `alice@example.com`).
*   **Priority:** High

---

#### Test Case 3: Gmail Node Configuration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-002`
*   **Description:** Verify the Gmail node has credentials and the Send operation selected.
*   **Steps:**
    1. Open the `Send Personalized Email` node configuration.
    2. Verify the Gmail credentials are selected.
    3. Check Resource: `Message` (or standard email config).
    4. Check Operation: `Send`.
*   **Expected Result:** Gmail credentials are authenticated, and Resource/Operation are set to Message/Send.
*   **Priority:** High

---

#### Test Case 4: Dynamic Expressions Configuration
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`, `REQ-004`, `REQ-005`
*   **Description:** Verify that dynamic expression mapping is correctly configured.
*   **Steps:**
    1. Open the configuration for the Gmail node.
    2. Inspect the **To** (Recipient) field for the expression `{{ $json.customerEmail }}`.
    3. Inspect the **Subject** field for the expression `{{ $json.customerName }}` (e.g., `Welcome to N8N Course, {{ $json.customerName }}!`).
    4. Inspect the **Email Body** field for the expression containing `{{ $json.customerName }}`.
*   **Expected Result:** Expressions are correctly typed to retrieve variables from the predecessor node's JSON payload.
*   **Priority:** High

---

#### Test Case 5: End-to-End Execution and Delivery
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that executing the complete workflow successfully sends a personalized email.
*   **Steps:**
    1. Update the `Mock Customer Data` node with a valid recipient email that the trainee has access to.
    2. Click the **Test workflow** button in n8n.
    3. Verify all nodes run successfully and turn green.
    4. Check the inbox of the recipient email address.
*   **Expected Result:** 
    *   All nodes run successfully without error.
    *   An email is received with the subject and body personalized with the trainee's name (e.g. `Welcome to N8N Course, Alice Smith!`).
*   **Priority:** High
