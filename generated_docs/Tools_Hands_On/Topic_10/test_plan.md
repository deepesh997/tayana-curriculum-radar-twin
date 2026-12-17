# Test Plan: Tools Hands-On Course
## Topic 10: Phantombuster Integration (LinkedIn Outreach Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Phantombuster LinkedIn outreach integration is configured correctly, launches runs programmatically, extracts profiles, and triggers webhooks safely.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify developer key authentication access.
*   **Test Case 2 (TC-002):** Verify `li_at` cookie validation.
*   **Test Case 3 (TC-003):** Verify Search Export Phantom harvests profile URLs.
*   **Test Case 4 (TC-004):** Verify Profile Scraper Phantom extracts names and company details.
*   **Test Case 5 (TC-005):** Verify Network Booster Phantom formats and sends personalized connection invites.
*   **Test Case 6 (TC-006):** Verify API programmatic container launch.
*   **Test Case 7 (TC-007):** Verify webhook notification delivery on run completion.
*   **Test Case 8 (TC-008):** Verify safety limit boundaries (429 handling).

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the custom header key authorizes requests to the Phantombuster API.
*   **Preconditions:** API key is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://api.phantombuster.com/v1/agent/50921` with header `X-Phantombuster-Key: <KEY>`.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning agent details.

#### TC-002: Session Cookie Validation
*   **Description:** Confirm the `li_at` cookie authenticates the headless browser worker.
*   **Preconditions:** Cookie is saved in the configuration settings.
*   **Execution Steps:**
    1. Launch the Search Export Phantom.
    2. Inspect the worker's execution logs in the console.
*   **Expected Result:** Logs indicate successful login. If authentication fails, the task aborts and logs a 401 error.

#### TC-003: Search Harvesting Check
*   **Description:** Verify that the Search Export Phantom exports correct search listings.
*   **Preconditions:** Search URL for "HR Manager" configured.
*   **Execution Steps:**
    1. Run the Search Export Phantom.
    2. Inspect the output CSV/JSON file.
*   **Expected Result:** Output file contains 10 target LinkedIn profile URLs.

#### TC-004: Network Invite Verification
*   **Description:** Confirm connection invites are sent with personalized tokens.
*   **Preconditions:** Scraped data linked to Network Booster.
*   **Execution Steps:**
    1. Run the Network Booster Phantom.
    2. Check your LinkedIn account's "Sent invitations" tab.
*   **Expected Result:** Invites show as sent with first names and companies correctly populated.

#### TC-005: Programmatic Container Launch
*   **Description:** Launch a phantom via POST request.
*   **Preconditions:** Valid API key.
*   **Execution Steps:**
    1. Send a POST request to `/agent/<AGENT_ID>/launch`.
    2. Check returned payload.
*   **Expected Result:** Response status is `200 OK` showing `status: success` and a container ID.

#### TC-006: Webhook Delivery Check
*   **Description:** Verify that a webhook is received upon task completion.
*   **Preconditions:** Webhook URL registered in integrations.
*   **Execution Steps:**
    1. Trigger a phantom run.
    2. Observe webhook server logs.
*   **Expected Result:** Webhook logs a POST request containing run statistics and the `resultFileUrl` download link.
