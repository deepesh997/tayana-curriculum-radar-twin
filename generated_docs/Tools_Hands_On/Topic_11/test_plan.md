# Test Plan: Tools Hands-On Course
## Topic 11: Apollo Integration (B2B Sales Prospecting & Email Sequencing)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Apollo sales automation pipeline is configured correctly, searches contacts, parses statuses, and logs outcomes.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key authentication health check.
*   **Test Case 2 (TC-002):** Verify mailbox connection status.
*   **Test Case 3 (TC-003):** Verify People Search query results.
*   **Test Case 4 (TC-004):** Verify filtering criteria (domains, titles).
*   **Test Case 5 (TC-005):** Verify email status parsing (`verified` vs `guessed`).
*   **Test Case 6 (TC-006):** Verify programmatic campaign enrollment.
*   **Test Case 7 (TC-007):** Verify email delivery triggers.
*   **Test Case 8 (TC-008):** Verify email open webhook notifications.

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the API key successfully accesses the Apollo API.
*   **Preconditions:** API key is generated.
*   **Execution Steps:**
    1. Send a POST request to `https://api.apollo.io/v1/auth/health` with `{"api_key": "<KEY>"}` in the body.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning `{"status": "healthy"}`.

#### TC-002: People Search Filter Check
*   **Description:** Confirm that the search API returns contacts matching filtering domains.
*   **Preconditions:** Active trial credits.
*   **Execution Steps:**
    1. Send a POST request to `/people/search` with `"q_organization_domains": ["stripe.com"]` and `"person_titles": ["CTO"]`.
    2. Inspect response lists.
*   **Expected Result:** Results list contains Stripe contacts holding CTO titles.

#### TC-003: Email Status Filtering
*   **Description:** Verify the automation logic only logs contacts with verified emails.
*   **Preconditions:** Search results returned.
*   **Execution Steps:**
    1. Loop through search results.
    2. Check that the script filters and rejects entries where `email_status` is not `"verified"`.
*   **Expected Result:** Guessed or unavailable email profiles are discarded from enrollment.

#### TC-004: Programmatic Campaign Enrollment
*   **Description:** Enroll a contact ID in a sequence via API.
*   **Preconditions:** Campaign ID and Contact ID are active.
*   **Execution Steps:**
    1. Send a POST request to `/emailer_campaigns/<CAMPAIGN_ID>/add_contact_ids` with `{"contact_ids": ["<ID>"]}`.
    2. Inspect response payload.
*   **Expected Result:** Status is `200 OK` showing sequence details and incremented subscriber count.

#### TC-005: Webhook Open Notification
*   **Description:** Verify webhook receives event data when email is opened.
*   **Preconditions:** Webhook registered.
*   **Execution Steps:**
    1. Open the sent email in the recipient's inbox.
    2. Check webhook logs.
*   **Expected Result:** Webhook logs show an incoming POST request containing the `email_open` event tag.
