# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 5: Managing Agent State with Advanced Memory Systems

This document outlines the test cases and validation criteria to verify that a trainee can successfully implement persistent memory, manage session isolation, verify database writes, and control token budgets.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance, configured LLM credentials, and access to a PostgreSQL sandbox database.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 4 and has a blank canvas ready.
*   **Pre-requisites:**
    *   Active internet connection for LLM API calls.
    *   PostgreSQL database connection credentials on hand.

---

### 2. Test Cases

Below is the list of test cases to verify the Advanced Memory Systems learning objectives.

#### Test Case 1: Dynamic Session ID Mapping Verification
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`, `TR-001`
*   **Description:** Confirm that n8n evaluates the trigger session ID expression correctly.
*   **Steps:**
    1. Attach a Memory node. Set Session ID field to `{{ $json.sessionId }}`.
    2. Run a test chat.
    3. Click the memory node in the execution details.
*   **Expected Result:** The node details panel shows the Session ID key evaluates to the actual chat thread ID string (e.g. `chat_session_xyz`), not the raw expression brackets.
*   **Priority:** High

---

#### Test Case 2: Session Thread Isolation
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`, `REQ-005`
*   **Description:** Validate that user threads do not bleed or cross-contaminate history.
*   **Steps:**
    1. Start a chat. Set Session ID to `A`. Input: `"My code is 1234."`
    2. Start a second chat. Set Session ID to `B`. Input: `"What is my code?"`
    3. Verify response from session B.
    4. Return to chat session A. Input: `"What is my code?"`
*   **Expected Result:** Session B responds that it has no code context. Session A responds with `"1234"`. This confirms that histories are isolated.
*   **Priority:** High

---

#### Test Case 3: Sliding Context Limit Enforcement
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that the sliding window successfully drops old messages.
*   **Steps:**
    1. Set Window Buffer Memory limit to `2` (last two messages, representing one user turn and one assistant reply).
    2. Input 1: `"My favorite fruit is apple."`
    3. Input 2: `"I work at a bank."`
    4. Input 3: `"What is my favorite fruit?"`
*   **Expected Result:** The agent responds that it does not know your favorite fruit, because the limit of 2 was exceeded, dropping the apple context.
*   **Priority:** Medium

---

#### Test Case 4: Persistent Postgres Chat Memory Handshake
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-002`, `REQ-006`
*   **Description:** Validate Postgres credentials and check for table generation.
*   **Steps:**
    1. Attach the Postgres Chat Memory node.
    2. Input DB credentials, set Table Name to `n8n_chat_history`, and save.
    3. Send a test chat message.
    4. Check database catalog.
*   **Expected Result:** The workflow completes, and database logs show table `n8n_chat_history` was successfully created.
*   **Priority:** High

---

#### Test Case 5: Audit Log Database Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Verify that both the user message and assistant reply are written to Postgres logs.
*   **Steps:**
    1. Run a chat query with Session ID `test_id_55`.
    2. Query the database table:
       `SELECT * FROM n8n_chat_history WHERE session_id = 'test_id_55';`
*   **Expected Result:** The database returns exactly 2 logs: one for the user prompt and one for the assistant's generated response, sharing the same session ID.
*   **Priority:** High
