# Test Plan: Retell AI Hands-On Beginner Course
## Topic 3: Voices, Speech Synthesis, & Pronunciation

This document outlines the test cases and validation criteria to verify that a trainee can successfully explore speech synthesis integrations, optimize voice settings (Speech Rate and Pitch), and configure custom pronunciation rules using Pronunciation Dictionaries in Retell AI.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal and browser playground.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 1 and 2, and is logged into the Retell AI console.
*   **Pre-requisites:**
    *   Working microphone and speaker connected.
    *   Browser mic access allowed.
    *   Pre-existing Agent and LLM configuration from Topic 1 & 2.

---

### 2. Test Cases

Below is the list of test cases to verify the Voices, Speech Synthesis, & Pronunciation learning objectives.

#### Test Case 1: Explore Speech Synthesis Integrations
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee can browse and select voices from different providers (ElevenLabs, Play.ht, Deepgram).
*   **Steps:**
    1. Go to the **Agents** tab and click on the receptionist agent profile settings.
    2. Locate the **Voice** dropdown selection.
    3. Filter and inspect the list of available voices under different providers: **ElevenLabs**, **Play.ht**, and **Deepgram**.
    4. Select an ElevenLabs voice (e.g., `ElevenLabs - Rachel` or `ElevenLabs - Adam`) and save settings.
*   **Expected Result:** The voice selection list displays multiple providers, and the system successfully saves the selected provider's voice profile.
*   **Priority:** High

---

#### Test Case 2: Speed and Pitch Optimization Settings
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Configure voice delivery speed (Speech Rate) and Pitch parameters.
*   **Steps:**
    1. Open the receptionist agent settings panel.
    2. Locate the voice customization section (Speech Rate and Pitch controls).
    3. Adjust the **Speech Rate** slider or multiplier to `1.05` (representing a 5% speed increase) to optimize delivery pace.
    4. Adjust the **Pitch** parameter (e.g., set to `1.0` or adjust the slider) to tune agent naturalness.
    5. Save the configuration.
*   **Expected Result:** Voice parameters are updated and saved successfully.
*   **Priority:** High

---

#### Test Case 3: Pronunciation Dictionary Rule Configuration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `REQ-004`
*   **Description:** Create custom pronunciation rules mapping acronyms/brand names to phonetic spellings.
*   **Steps:**
    1. Navigate to the **Pronunciation** or **Pronunciation Dictionaries** tab in the dashboard.
    2. Create a new dictionary or add a rule to the active dictionary.
    3. Add a rule mapping the acronym `"SaaS"` to the phonetic spelling `"sass"`.
    4. Add a rule mapping the brand name `"Retell"` to the phonetic spelling `"ree-tell"`.
    5. Save the pronunciation dictionary and link it to the receptionist agent profile.
*   **Expected Result:** The custom pronunciation entries are created, saved, and successfully associated with the agent.
*   **Priority:** High

---

#### Test Case 4: Playground Voice Delivery Validation
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-002`, `REQ-006`
*   **Description:** Verify the agent's delivery speed and pitch changes are noticeable and natural during a live call.
*   **Steps:**
    1. Open the agent playground and click **Start Call**.
    2. Greet the agent: `"Hello, who is this?"`
    3. Listen closely to the speed and pitch of the agent's response.
*   **Expected Result:** The agent greets the caller and speaks at the adjusted speed (1.05x) and customized pitch, maintaining a natural flow.
*   **Priority:** High

---

#### Test Case 5: Playground Pronunciation Rule Validation
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `REQ-006`
*   **Description:** Validate that the agent correctly verbalizes custom pronunciation rules.
*   **Steps:**
    1. During the playground call, ask the agent: `"Do you offer a SaaS solution for Retell?"`
    2. Listen to the agent's pronunciation of `"SaaS"` and `"Retell"`.
*   **Expected Result:** The agent verbalizes `"SaaS"` phonetically as `"sass"` (not spelling it out as "S-A-A-S") and pronounces `"Retell"` correctly as `"ree-tell"`.
*   **Priority:** High

---

#### Test Case 6: TTS Latency and TTFB Performance Audit
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Audit call performance in the dashboard logs, comparing ElevenLabs TTFB latency vs. Deepgram.
*   **Steps:**
    1. Disconnect the current playground call.
    2. Go to **Call Logs** and inspect the log of the call just finished. Note the **TTS Latency (TTFB)** under ElevenLabs.
    3. Return to the agent settings, switch the voice selection to a speed-optimized provider (e.g., `Deepgram - Aura-Athena`).
    4. Start a brief playground call, speak to the agent, and hang up.
    5. Review the new call log and compare the **TTS Latency (TTFB)** against ElevenLabs.
*   **Expected Result:** 
    *   The call logs report detailed TTS Latency/TTFB metrics.
    *   ElevenLabs shows higher quality but higher TTFB (typically 500ms - 800ms) compared to Deepgram (typically 100ms - 200ms).
*   **Priority:** High
