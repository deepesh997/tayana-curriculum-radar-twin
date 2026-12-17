# Test Plan: Retell AI Hands-On Beginner Course
## Topic 8: Call Disconnection & Post-Call Summaries

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure silence disconnection thresholds, calibrate Voice Activity Detection (VAD) settings, establish custom post-call analysis schemas, and retrieve extracted JSON metadata.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal, agent configuration dashboard, and call logs analyzer.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 through 7, and is logged into the Retell AI console.
*   **Pre-requisites:**
    *   An active receptionist agent profile (`Trainee_Sarah_Receptionist`).
    *   Microphone access and speaker capability configured in the browser.

---

### 2. Test Cases

Below is the list of test cases to verify the Call Disconnection & Post-Call Summaries learning objectives.

#### Test Case 1: Configure Inactivity Disconnect Parameters
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Set the silence timeout threshold to automatically hang up inactive calls.
*   **Steps:**
    1. Navigate to the agent settings page for `Trainee_Sarah_Receptionist`.
    2. Locate the silence settings and set `end_call_after_silence_ms` to `15000` (15 seconds).
    3. Save the configuration.
*   **Expected Result:** Setting is saved. The agent disconnects the call if the user is silent for 15 seconds.
*   **Priority:** High

---

#### Test Case 2: Inactivity Disconnect Warning Reminder
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that the agent prompts the user before disconnecting due to inactivity.
*   **Steps:**
    1. Set `reminder_trigger_ms` to `8000` (8 seconds) and `reminder_max_count` to `1` in the agent settings. Save configuration.
    2. Start a playground test call. Speak once, then remain completely silent.
    3. Listen for the agent's voice response after 8 seconds of silence.
    4. Continue to remain silent and observe if the call terminates.
*   **Expected Result:** The agent speaks a reminder prompt at approximately 8 seconds, and then automatically disconnects the call at 15 seconds, logging the disconnect reason as `inactivity`.
*   **Priority:** High

---

#### Test Case 3: VAD Interruption Sensitivity Calibration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Calibrate VAD settings to verify the agent doesn't cut off speech on minor ambient noise.
*   **Steps:**
    1. Set Interruption Sensitivity to `0.7` and select the **Remove noise** denoising option.
    2. Start a playground call.
    3. Speak a long sentence while tapping your fingers lightly on the desk or typing on the keyboard.
*   **Expected Result:** The agent does not interrupt or stop speaking. VAD distinguishes ambient finger tapping/typing from actual speech, allowing the agent to continue its turn.
*   **Priority:** Medium

---

#### Test Case 4: Define Custom Analysis Schema Keys
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `REQ-005`
*   **Description:** Define a schema with Boolean, Selector, Text, and Number variables.
*   **Steps:**
    1. Go to the agent's **Post-Call Analysis** tab.
    2. Create variables:
       *   `is_lead_qualified` (Boolean)
       *   `caller_sentiment` (Selector with options Positive, Neutral, Negative)
       *   `caller_main_issue` (Text)
       *   `satisfaction_score` (Number)
    3. Save the variables.
*   **Expected Result:** Dashboard saves the schema fields successfully.
*   **Priority:** High

---

#### Test Case 5: Parse Custom Analysis JSON Output
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`, `TR-003`
*   **Description:** Verify that custom analysis keys are populated in the JSON payload after a completed call.
*   **Steps:**
    1. Place a test call and speak: `"Hi, I would like to book an appointment for tomorrow morning at 9am. My name is Alice. Thank you, goodbye!"`
    2. Let the call disconnect.
    3. Open **Call Logs** in the dashboard and wait up to 10 seconds.
    4. Inspect the **Analysis** panel or execute a GET call API request.
*   **Expected Result:** The system generates a structured JSON block containing:
    *   `is_lead_qualified`: `true`
    *   `caller_sentiment`: `"Positive"`
    *   `caller_main_issue` containing Alice's booking request.
    *   `satisfaction_score` rated between 1 and 5.
*   **Priority:** High

---

#### Test Case 6: Skip Analysis on Immediate Hangup
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-003`
*   **Description:** Verify that extremely short, failed calls skip post-call analysis to conserve resources.
*   **Steps:**
    1. Start a playground call.
    2. Click **End Call** immediately within 1 second without speaking.
    3. Check the call logs analysis section.
*   **Expected Result:** The call log shows a disconnect reason of `user_hangup`, and post-call analysis values are empty or set to `N/A`, confirming that processing was skipped.
*   **Priority:** Medium
