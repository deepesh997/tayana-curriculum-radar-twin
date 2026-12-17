# Test Plan: Tools Hands-On Course
## Topic 12: Bolna.ai Integration (AI Voice Calling Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Bolna.ai voice integration is configured correctly, executes outbound calls, handles variables, and syncs webhook outputs.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key account status query.
*   **Test Case 2 (TC-002):** Verify agent configuration settings.
*   **Test Case 3 (TC-003):** Verify outbound call trigger request.
*   **Test Case 4 (TC-004):** Verify dynamic variables mapping.
*   **Test Case 5 (TC-005):** Verify speech-to-text response parsing.
*   **Test Case 6 (TC-006):** Verify webhook completion payload dispatch.
*   **Test Case 7 (TC-007):** Verify post-call intent extraction.
*   **Test Case 8 (TC-008):** Verify rate limit handling and error responses.

---

### 2. Detailed Test Cases

#### TC-001: API Authentication Check
*   **Description:** Validate that the API key successfully accesses account endpoints.
*   **Preconditions:** API key is retrieved.
*   **Execution Steps:**
    1. Send a GET request to `https://api.bolna.ai/v1/account` with token headers.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning profile metrics and credits.

#### TC-002: Programmatic Call Trigger
*   **Description:** Confirm that calling the outbound endpoint initiates a dial sequence.
*   **Preconditions:** Active agent ID.
*   **Execution Steps:**
    1. Send a POST request to `/calls` passing test recipient phone numbers.
    2. Inspect response payload.
*   **Expected Result:** Response status is `201 Created` showing `queued` status and a valid `call_id`.

#### TC-003: Dynamic Prompt Rendering
*   **Description:** Verify that variables populate successfully inside the speech prompt.
*   **Preconditions:** Call triggered with custom variables.
*   **Execution Steps:**
    1. Answer the incoming test call.
    2. Listen to the greeting statement.
*   **Expected Result:** The agent says your name and the scheduled time correctly.

#### TC-004: Webhook Sync Check
*   **Description:** Verify the callback webhook fires after hanging up.
*   **Preconditions:** Webhook URL saved in integrations.
*   **Execution Steps:**
    1. Complete the test call.
    2. Monitor your webhook server logs.
*   **Expected Result:** Webhook logs show an incoming POST request containing the `call.completed` event status.

#### TC-005: Response Extraction Check
*   **Description:** Ensure that the agent's LLM extracts the correct attendance intent from the conversation.
*   **Preconditions:** Completed call with a verbal confirmation.
*   **Execution Steps:**
    1. Inspect the `extractions` field in the webhook JSON payload.
    2. Confirm value of `attendance_confirmed`.
*   **Expected Result:** The payload contains `"attendance_confirmed": true`.
