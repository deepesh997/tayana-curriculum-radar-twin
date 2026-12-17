# Test Plan: Tools Hands-On Course
## Topic 9: Apify Integration (Web Scraping & Actor Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Apify web scraping integration is configured correctly, executes chained runs, extracts usernames, and syncs webhook outputs.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify developer account setup and API key retrieval.
*   **Test Case 2 (TC-002):** Verify API authentication requests return successful responses.
*   **Test Case 3 (TC-003):** Verify discovery task trigger with valid inputs.
*   **Test Case 4 (TC-004):** Verify task handling under invalid input parameters (error validation).
*   **Test Case 5 (TC-005):** Verify webhook receiver logs completion events.
*   **Test Case 6 (TC-006):** Verify extraction of poster usernames from dataset items.
*   **Test Case 7 (TC-007):** Verify programmatic trigger of profile enrichment task.
*   **Test Case 8 (TC-008):** Verify rate limit handling and error responses.

---

### 2. Detailed Test Cases

#### TC-001: Developer Token Validation
*   **Description:** Validate that the Personal API token successfully accesses user account details.
*   **Preconditions:** Account is registered; token is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://api.apify.com/v2/users/me` with `Authorization: Bearer <TOKEN>`.
    2. Inspect response status code and JSON.
*   **Expected Result:** Response status is `200 OK` and returns your profile object including correct email/ID.

#### TC-002: Discovery Task Trigger
*   **Description:** Trigger the hashtag scraper task run via REST call.
*   **Preconditions:** Discovery task is created.
*   **Execution Steps:**
    1. Send POST request to `/actor-tasks/<DISCOVERY_TASK_ID>/runs` passing search hashtags in body.
    2. Check returned status.
*   **Expected Result:** Response status is `201 Created` returning a run object showing `status: RUNNING` along with a valid `datasetId`.

#### TC-003: Webhook Notification Sync
*   **Description:** Verify Apify webhooks call the target receiver URL when a run finishes.
*   **Preconditions:** Webhook URL is saved under task integrations.
*   **Execution Steps:**
    1. Run the hashtag scraper task.
    2. Monitor your webhook server log history.
*   **Expected Result:** Webhook receiver logs a POST request containing `eventType: "ACTOR_RUN.SUCCEEDED"`.

#### TC-004: Invalid Input Validation
*   **Description:** Confirm that Apify rejects runs when parameters are invalid.
*   **Preconditions:** Token verified.
*   **Execution Steps:**
    1. Send a POST run trigger passing an invalid data schema.
    2. Inspect response error.
*   **Expected Result:** Response code is `400 Bad Request` or task run fails immediately showing schema validation errors in logs.

#### TC-005: Username Parsing Check
*   **Description:** Ensure that the automation workflow can extract usernames from post dataset items.
*   **Preconditions:** Hashtag run succeeded and dataset populated.
*   **Execution Steps:**
    1. Fetch items using dataset API.
    2. Verify n8n Code node compiles list of ownerUsernames.
*   **Expected Result:** n8n parses the JSON and outputs a deduplicated array of target usernames.

#### TC-006: Programmatic Profile Scraper Trigger
*   **Description:** Trigger the profile scraper task run passing the usernames array.
*   **Preconditions:** Username array extracted.
*   **Execution Steps:**
    1. Send POST request to `/actor-tasks/<ENRICHMENT_TASK_ID>/runs` passing usernames in the body.
    2. Verify status.
*   **Expected Result:** Response is `201 Created` showing profile scraper status as running.
