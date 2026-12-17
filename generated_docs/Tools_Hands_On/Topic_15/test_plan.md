# Test Plan: Tools Hands-On Course
## Topic 15: Scrupp Integration (LinkedIn Lead & Email Extraction)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Scrupp integration is configured correctly, submits search tasks, and processes data.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key credential checks.
*   **Test Case 2 (TC-002):** Verify Sales Navigator query URL submission parameters.
*   **Test Case 3 (TC-003):** Verify asynchronous export processing states.
*   **Test Case 4 (TC-004):** Verify email enrichment options (`enrich_emails`).
*   **Test Case 5 (TC-005):** Verify webhook completion payload dispatch.
*   **Test Case 6 (TC-006):** Verify JSON structure of candidate arrays.
*   **Test Case 7 (TC-007):** Verify filtering logic for email verification states.
*   **Test Case 8 (TC-008):** Verify database sync actions.

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the API key successfully accesses the Scrupp API.
*   **Preconditions:** API key is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://api.scrupp.com/v1/me` with Bearer token headers.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning profile details and available credits.

#### TC-002: Export Job Submission
*   **Description:** Trigger a profile extraction job using a Sales Navigator URL.
*   **Preconditions:** Sales Navigator URL captured.
*   **Execution Steps:**
    1. Send a POST request to `/exports` with the search URL in the body.
    2. Inspect response status.
*   **Expected Result:** Response status is `201 Created` returning a valid `export_id` and `status: "processing"`.

#### TC-003: Webhook Delivery check
*   **Description:** Verify that the webhook payload is received when the crawl finishes.
*   **Preconditions:** Webhook URL registered in integrations.
*   **Execution Steps:**
    1. Trigger an export job.
    2. Monitor your webhook server logs.
*   **Expected Result:** Webhook logs show an incoming POST request containing the `export_id` and `status: "completed"`.

#### TC-004: Candidate Data JSON Check
*   **Description:** Confirm the structure of candidate profiles matches the schema.
*   **Preconditions:** Export job completed.
*   **Execution Steps:**
    1. Query `/exports/<EXPORT_ID>`.
    2. Inspect the returned JSON payload.
*   **Expected Result:** Output contains candidate name, company, email, and email status fields.

#### TC-005: Filtering Validation
*   **Description:** Ensure that only verified emails are written to the database.
*   **Preconditions:** Output array retrieved in n8n.
*   **Execution Steps:**
    1. Run the filtering node in your workflow.
    2. Confirm that candidate records with `invalid` or `catch_all` statuses are excluded.
*   **Expected Result:** Unverified candidates are successfully discarded from the database write operation.
