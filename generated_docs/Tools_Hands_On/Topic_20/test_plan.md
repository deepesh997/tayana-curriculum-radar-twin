# Test Plan: Tools Hands-On Course
## Topic 20: Browserflow Integration (No-Code Browser Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Browserflow script runs correctly, handles page transitions, loops through tables, downloads files, and triggers n8n syncs.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify browser extension install and runner configuration.
*   **Test Case 2 (TC-002):** Verify navigation commands.
*   **Test Case 3 (TC-003):** Verify form field inputs and submission.
*   **Test Case 4 (TC-004):** Verify Wait-for-Selector actions.
*   **Test Case 5 (TC-005):** Verify table loop execution.
*   **Test Case 6 (TC-006):** Verify PDF download behavior.
*   **Test Case 7 (TC-007):** Verify webhook notifications.
*   **Test Case 8 (TC-008):** Verify Google Drive uploads via n8n.

---

### 2. Detailed Test Cases

#### TC-001: Navigation Test
*   **Description:** Validate that Browserflow opens Chrome and loads the target page.
*   **Preconditions:** Extension is active.
*   **Execution Steps:**
    1. Click Run Flow on the dashboard.
    2. Monitor page loading.
*   **Expected Result:** The browser successfully opens the target URL.

#### TC-002: Form Submission Check
*   **Description:** Verify the login flow inputs credentials and logs in.
*   **Preconditions:** Target selectors are mapped.
*   **Execution Steps:**
    1. Observe the email and password fields.
    2. Confirm text is entered and the submit button is clicked.
*   **Expected Result:** The runner logs in and redirects to the dashboard.

#### TC-003: Wait Selector Timeout Check
*   **Description:** Ensure that navigation waits for asynchronous table loading.
*   **Preconditions:** Slow network connection simulated.
*   **Execution Steps:**
    1. Trigger flow navigation.
    2. Verify the script doesn't try to click table rows before the table is visible.
*   **Expected Result:** The script pauses until the table is loaded, then continues without error.

#### TC-004: PDF Download Check
*   **Description:** Verify that invoice files are downloaded to the target directory.
*   **Preconditions:** Loop elements mapped.
*   **Execution Steps:**
    1. Watch the table loop run.
    2. Check the local folder: `C:\Users\user\Downloads\harvested_invoices`.
*   **Expected Result:** Invoice PDFs are saved in the target local directory.

#### TC-005: Webhook Dispatch Check
*   **Description:** Confirm that n8n receives the completion webhook.
*   **Preconditions:** n8n workflow is active.
*   **Execution Steps:**
    1. Complete the browser flow execution.
    2. Monitor n8n execution history logs.
*   **Expected Result:** n8n logs an execution with the correct status metadata payload.
