# Test Plan: Retell AI Hands-On Beginner Course
## Topic 6: Custom LLM Integration (OpenAI/Claude)

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure a custom LLM WebSocket agent, validate secure connection handshakes, parse incoming Retell AI events, stream replies dynamically from external LLM providers, and control call states programmatically.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal, agent configuration engine, and playground.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 through 5, and has local development capabilities (Node.js and npm installed).
*   **Pre-requisites:**
    *   An active OpenAI or Claude API key.
    *   A local terminal running a running instance of `server.js` (listening on port 8080).
    *   A running `ngrok` tunnel routing HTTP traffic to `http://localhost:8080`.
    *   A configured agent profile (`Trainee_Sarah_Custom_LLM`) bound to the ngrok WebSocket endpoint.

---

### 2. Test Cases

Below is the list of test cases to verify the Custom LLM Integration learning objectives.

#### Test Case 1: Register Custom LLM Agent Profile
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Create and configure a new agent using the Custom LLM setting in the Retell dashboard.
*   **Steps:**
    1. Log into `https://dashboard.retellai.com/`.
    2. Go to **Agents** -> **Create New Agent**.
    3. Input name `Trainee_Sarah_Custom_LLM`.
    4. For LLM Type, select **Custom LLM**.
    5. In the WebSocket URL field, enter your public ngrok WebSocket URL including the path and auth token query parameter (e.g., `wss://a1b2-34-56-78-90.ngrok-free.app/llm-websocket?auth_token=my_secure_handshake_token_123`).
    6. Save configuration.
*   **Expected Result:** The agent profile is saved successfully without schema validation errors.
*   **Priority:** High

---

#### Test Case 2: Secure Handshake Authentication Success
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `REQ-006`
*   **Description:** Verify that the server accepts the WebSocket handshake when the correct token is provided.
*   **Steps:**
    1. Ensure the Node.js server (`server.js`) is running locally on port 8080.
    2. In the Retell playground, initiate a test call to `Trainee_Sarah_Custom_LLM`.
    3. Observe the local server terminal output logs.
*   **Expected Result:** The log outputs `[Connected] Secure WebSocket connection established with Retell`. The WebSocket handshake completes successfully.
*   **Priority:** High

---

#### Test Case 3: Handshake Authentication Failure (Missing or Invalid Token)
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that the server rejects connection requests lacking valid authentication parameters.
*   **Steps:**
    1. Temporarily modify the agent configuration's LLM WebSocket URL in the dashboard, changing the token to an incorrect value (e.g., `auth_token=wrong_token`).
    2. Click **Start Call** in the playground.
    3. Observe the local server terminal logs.
*   **Expected Result:** The log outputs `[Auth Failed] Unauthorized connection attempt...` and the connection is closed immediately by the server. The call fails to start or connect in the Retell UI.
*   **Priority:** High

---

#### Test Case 4: Parse Live Transcript Events (`update_only`)
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that the server receives and logs intermediate transcription updates.
*   **Steps:**
    1. Restore the correct token in the Retell dashboard.
    2. Open the playground, click **Start Call**, and speak a sentence: `"Hello, I need help."`
    3. Check the server console output as you speak.
*   **Expected Result:** The server logs `[Received Event] interaction_type: update_only` followed by the progressive transcripts in the text stream, indicating successful parsing.
*   **Priority:** High

---

#### Test Case 5: Handle Response Generation & Low-Latency Streaming
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-003`, `REQ-004`
*   **Description:** Ensure that the server detects user turn completion, queries the LLM, and streams back token-by-token text payloads.
*   **Steps:**
    1. With the call active in the playground, stop speaking after a question: `"What is your name?"`
    2. Observe the server logs and listen to the playground speaker output.
*   **Expected Result:**
    *   The server logs `[Received Event] interaction_type: response_required`.
    *   The server logs `[LLM Query] Requesting OpenAI Chat Completion...`.
    *   The server streams text chunks back to Retell.
    *   The browser client plays back synthesized audio matching the custom LLM response content without noticeable latency (under 1.5 seconds).
*   **Priority:** High

---

#### Test Case 6: Programmatic Call State Control (Call Termination)
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Confirm that saying goodbye triggers programmatic call hangup.
*   **Steps:**
    1. During the playground call, say clearly: `"Thank you, goodbye."`
    2. Wait for the agent to finish speaking its response.
    3. Check the playground interface status and the server terminal.
*   **Expected Result:** The server logs `[Call Control] Signaled end_call: true to Retell`. The playground WebRTC connection automatically terminates, changing status from "Active" to "Call Ended".
*   **Priority:** High
