# Test Plan: Tools Hands-On Course
## Topic 19: Firecrawl Integration (Web Crawling & AI Structured Extraction)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Firecrawl integration is configured correctly, crawls sites, extracts markdown, and syncs webhook outputs.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key credential checks.
*   **Test Case 2 (TC-002):** Verify crawl job initialization.
*   **Test Case 3 (TC-003):** Verify limit options (max page limits).
*   **Test Case 4 (TC-004):** Verify status querying results (`processing` vs `completed`).
*   **Test Case 5 (TC-005):** Verify HTML cleanup (stripped layouts).
*   **Test Case 6 (TC-006):** Verify Markdown output formats.
*   **Test Case 7 (TC-007):** Verify webhook notification delivery on crawl completion.
*   **Test Case 8 (TC-008):** Verify vector database sync actions.

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the API key successfully accesses the user account details.
*   **Preconditions:** API key is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://api.firecrawl.dev/v1/users/me` with Bearer token headers.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning email and credit details.

#### TC-002: Crawl Job Submission
*   **Description:** Trigger a web crawl task using a target URL.
*   **Preconditions:** Target URL captured.
*   **Execution Steps:**
    1. Send a POST request to `/crawl` with the target URL in the body.
    2. Inspect response status.
*   **Expected Result:** Response status is `202 Accepted` returning a valid `id` and `success: true`.

#### TC-003: HTML Layout Stripping
*   **Description:** Confirm that the crawler strips headers, footers, and script tags.
*   **Preconditions:** Crawl job completed.
*   **Execution Steps:**
    1. Query `/crawl/<CRAWL_ID>`.
    2. Inspect the returned Markdown text.
*   **Expected Result:** The Markdown text contains only the page main headers, paragraphs, and tables, with no navigation menu links or footer text.

#### TC-004: Webhook Delivery Check
*   **Description:** Verify that a webhook payload is received when the crawl finishes.
*   **Preconditions:** Webhook URL registered in integrations.
*   **Execution Steps:**
    1. Trigger a crawl job.
    2. Monitor your webhook server logs.
*   **Expected Result:** Webhook logs show an incoming POST request containing the `crawl.completed` event tag.

#### TC-005: Markdown Format Verification
*   **Description:** Confirm the output data is formatted as valid Markdown.
*   **Preconditions:** Crawl job completed.
*   **Execution Steps:**
    1. Check `data[0].markdown` in the response.
    2. Confirm standard Markdown tags (`#`, `##`, `-`, `[text](url)`) are used.
*   **Expected Result:** Content is returned in valid, parseable Markdown syntax.
