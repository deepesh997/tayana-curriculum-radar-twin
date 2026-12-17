# Test Plan: Tools Hands-On Course
## Topic 13: ChatGPT Integration (AI Content Assistant)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_13/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_13/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_13/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's OpenAI content assistant integration is configured correctly, processes requests, and handles structured outputs.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key credentials list models.
*   **Test Case 2 (TC-002):** Verify Chat Completions text generation.
*   **Test Case 3 (TC-003):** Verify System Prompt steering constraints.
*   **Test Case 4 (TC-004):** Verify Temperature value variations.
*   **Test Case 5 (TC-005):** Verify structured JSON output formatting.
*   **Test Case 6 (TC-006):** Verify token tracking metrics.
*   **Test Case 7 (TC-007):** Verify translation capabilities.
*   **Test Case 8 (TC-008):** Verify rate-limit (429) recovery.

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the API key successfully lists available OpenAI models.
*   **Preconditions:** API key is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://api.openai.com/v1/models` with authorization headers.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning a list of active models.

#### TC-002: Text Generation Trigger
*   **Description:** Confirm that the Chat Completions endpoint generates a response.
*   **Preconditions:** Active trial credits.
*   **Execution Steps:**
    1. Send a POST request to `/chat/completions` passing model and user message.
    2. Inspect response choices.
*   **Expected Result:** Response status is `200 OK` returning generated text inside `choices[0].message.content`.

#### TC-003: System Prompt Compliance
*   **Description:** Ensure that the model follows length and role constraints.
*   **Preconditions:** System instructions configured.
*   **Execution Steps:**
    1. Send a query requesting a long essay.
    2. Check the length of the generated response.
*   **Expected Result:** The model stays under the 150-word limit as specified in the system instructions.

#### TC-004: Structured JSON Formatting
*   **Description:** Verify that the response is returned as a valid JSON object.
*   **Preconditions:** `"response_format": {"type": "json_object"}` is set.
*   **Execution Steps:**
    1. Send a POST request with JSON formatting instructions.
    2. Validate the output string.
*   **Expected Result:** The output string parses successfully as a JSON object with the expected keys.

#### TC-005: Token Logging Check
*   **Description:** Confirm that usage statistics are returned.
*   **Preconditions:** Completed request.
*   **Execution Steps:**
    1. Inspect the `usage` object in the response.
    2. Verify `prompt_tokens` and `completion_tokens` values are returned.
*   **Expected Result:** The `usage` object contains positive integers for token consumption.
