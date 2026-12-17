# Test Plan: Retell AI Hands-On Beginner Course
## Topic 1: Introduction to Retell AI & Creating Your First Agent

This document outlines the test cases and validation criteria to verify that a trainee can successfully register a Retell AI account, create and configure a conversational voice agent, and perform interactive web calls.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal and browser playground (web-based).
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has successfully registered and logged in, viewing the Retell AI dashboard.
*   **Pre-requisites:**
    *   Working microphone and speaker on the test machine.
    *   Chrome or Safari browser (recommended for WebRTC audio stability).
    *   Microphone access permission granted to the Retell AI browser tab.

---

### 2. Test Cases

Below is the list of test cases to verify the Retell AI Agent creation learning objectives.

#### Test Case 1: Account Login & Dashboard Verification
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee can access the dashboard and view menu tabs.
*   **Steps:**
    1. Log into the Retell AI console (`dashboard.retellai.com`).
    2. Check the left navigation panel.
*   **Expected Result:** Dashboard loads successfully, displaying: **Agents**, **LLMs**, **Voices**, **Call Logs**, and **API Keys** sections.
*   **Priority:** High

---

#### Test Case 2: Create LLM Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Create the core LLM instructions that define the voice agent's personality.
*   **Steps:**
    1. Click on the **LLMs** section, then click **Create New LLM**.
    2. Set Name to `Trainee_Receptionist_LLM`.
    3. Choose a model (e.g., `gpt-4o-mini`).
    4. Write the system prompt instructions:
       `"You are Sarah, a professional office receptionist. Be polite, friendly, and concise. Greet the caller and ask how you can help them. Keep responses under 2 sentences."`
    5. Save the configuration.
*   **Expected Result:** The LLM configuration is saved and appears in the LLMs list.
*   **Priority:** High

---

#### Test Case 3: Voice Agent Configuration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `REQ-004`
*   **Description:** Create a voice agent and bind it to the LLM instructions and voice model.
*   **Steps:**
    1. Click on the **Agents** section, then click **Create New Agent**.
    2. Name the agent `Trainee_Sarah_Receptionist`.
    3. Select **Retell LLM** and bind it to `Trainee_Receptionist_LLM`.
    4. Select a Voice (e.g., ElevenLabs - Rachel or similar high-quality female English voice).
    5. Click **Create** or **Save**.
*   **Expected Result:** The agent is created successfully with correct voice and LLM bindings.
*   **Priority:** High

---

#### Test Case 4: Web Call Playground Connection
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Initiate a live test call in the browser playground.
*   **Steps:**
    1. Open the created `Trainee_Sarah_Receptionist` agent panel.
    2. Click on the **Playground** tab or click the **Test Call** button.
    3. Click the **Start Call** button.
    4. Grant browser microphone permission if prompted.
*   **Expected Result:** Call status indicator updates to "Connected" or "Listening", and audio levels show activation.
*   **Priority:** High

---

#### Test Case 5: Conversation & Instructions Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify the voice agent responds in real-time according to the LLM instructions.
*   **Steps:**
    1. Once the call is connected, listen to the agent's greeting.
    2. Speak clearly into the microphone: `"Hello, who is this?"`
    3. Listen to the response.
    4. Speak: `"Thank you, goodbye."` and click the red **End Call** button.
*   **Expected Result:** 
    *   The agent greets the caller automatically.
    *   The agent introduces herself as Sarah the receptionist.
    *   Responses are polite, concise, and do not exceed the two-sentence limit.
*   **Priority:** High

---

#### Test Case 6: Call Log & Performance Audit
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify the call log generates transcripts and latency diagnostics.
*   **Steps:**
    1. Navigate to the **Call Logs** tab on the left menu.
    2. Click on the log corresponding to the test call just performed.
    3. Inspect the transcript, audio player, and latency breakdown.
*   **Expected Result:** 
    *   The log contains the exact transcript of the spoken conversation.
    *   The audio playback plays the recorded conversation.
    *   Latency metrics (STT, LLM, TTS processing times) are displayed with timestamps.
*   **Priority:** High
