# Test Plan: Tools Hands-On Course
## Topic 16: SERP API Integration (Google Search & SEO Scraping)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_16/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_16/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_16/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's SerpApi SEO integration is configured correctly, parses search results, and tracks domain rankings.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key credential checks.
*   **Test Case 2 (TC-002):** Verify Google Search query execution.
*   **Test Case 3 (TC-003):** Verify location geo-targeting parameters.
*   **Test Case 4 (TC-004):** Verify organic results JSON structure.
*   **Test Case 5 (TC-005):** Verify answer box featured snippet extraction.
*   **Test Case 6 (TC-006):** Verify target domain ranking checks.
*   **Test Case 7 (TC-007):** Verify n8n HTTP Request node configuration.
*   **Test Case 8 (TC-008):** Verify database writes.

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the API key successfully accesses the SerpApi account endpoint.
*   **Preconditions:** API key is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://serpapi.com/account?api_key=<KEY>`.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning email and plan details.

#### TC-002: Google Search Execution
*   **Description:** Confirm the search API returns results.
*   **Preconditions:** Active trial credits.
*   **Execution Steps:**
    1. Send a GET request to `/search` passing query terms.
    2. Inspect response payload.
*   **Expected Result:** Response status is `200 OK` and returns search metadata and listing arrays.

#### TC-003: Geo-Targeting Check
*   **Description:** Confirm that location parameters filter rankings correctly.
*   **Preconditions:** Location parameters configured.
*   **Execution Steps:**
    1. Send a GET request to `/search` with `location=Austin, Texas`.
    2. Inspect search metadata in response.
*   **Expected Result:** Response metadata displays: `"location": "Austin, Texas, United States"`.

#### TC-004: Answer Box Parsing
*   **Description:** Verify that answer box components are parsed successfully.
*   **Preconditions:** Query known to trigger a featured snippet (e.g. "what is the speed of light").
*   **Execution Steps:**
    1. Run query.
    2. Check for the presence of the `answer_box` key in the response.
*   **Expected Result:** The `answer_box` object is returned and contains `title`, `snippet`, and `link` fields.

#### TC-005: Domain Ranking Check
*   **Description:** Verify that the code identifies a target domain's rank.
*   **Preconditions:** Search results array retrieved.
*   **Execution Steps:**
    1. Run the n8n code node logic.
    2. Confirm position key is populated.
*   **Expected Result:** The output returns the correct position number when the target domain is found in the search results.
