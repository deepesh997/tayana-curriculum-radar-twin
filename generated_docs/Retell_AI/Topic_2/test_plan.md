# Test Plan: Retell AI Hands-On Beginner Course
## Topic 2: Configuring Agent Prompts & System Instructions

This document outlines the test cases and validation criteria to verify that a trainee can successfully design structured system prompts, enforce plain text guidelines, configure interruption sensitivity, and register custom vocabularies in Retell AI.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal and browser playground.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 1 and is logged into the Retell AI console.
*   **Pre-requisites:**
    *   Microphone and speaker connected.
    *   Browser mic access allowed.
    *   A pre-existing Agent and LLM configuration created in Topic 1.

---

### 2. Test Cases

Below is the list of test cases to verify the Agent Prompts & System Instructions learning objectives.

#### Test Case 1: Prompt Structure & Formatting
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee configures an LLM system prompt using a structured hierarchy.
*   **Steps:**
    1. Go to **LLMs** and click **Edit** on your receptionist LLM configuration.
    2. Format the prompt content with markdown section titles:
       *   `# Role & Identity`
       *   `# Core Objective`
       *   `# Style Guidelines`
       *   `# Constraints`
    3. Click **Save**.
*   **Expected Result:** The LLM configuration saves successfully with structured headings.
*   **Priority:** High

---

#### Test Case 2: Voice-Centric Constraint Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that negative constraints are added to prevent TTS formatting errors.
*   **Steps:**
    1. Under the `# Style Guidelines` and `# Constraints` headers, add:
       *   `"Do NOT output bullet points, hyphens, or numbered lists. Present multiple options or lists in a single flowing sentence using commas."`
       *   `"Do NOT use markdown bolding (**), italics (*), or backticks. Output flat plain text only."`
       *   `"Do NOT output emojis under any circumstances."`
    2. Click **Save**.
*   **Expected Result:** The styling constraints are saved successfully.
*   **Priority:** High

---

#### Test Case 3: Interruption Sensitivity Settings
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify agent interruption settings are configured.
*   **Steps:**
    1. Click on the **Agents** tab.
    2. Click on the receptionist agent profile to open settings.
    3. Scroll to the **Interruption Sensitivity** or **User Interruption** parameter.
    4. Set the toggle to **Enabled** (or set sensitivity level to **High**).
    5. Save the agent settings.
*   **Expected Result:** Interruption sensitivity is updated and saved.
*   **Priority:** High

---

#### Test Case 4: Custom Vocabulary Creation
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Register specialized brand terms in the vocabulary manager.
*   **Steps:**
    1. Navigate to the **Custom Vocabulary** section (typically found in dashboard settings, model config, or voice tabs).
    2. Add the custom term `"n8n"` and specify its spoken phonetic pronunciation (e.g. `n-eight-n` or alternative spellings).
    3. Add a specialized brand name `"Retell AI"`.
    4. Save the custom vocabulary.
*   **Expected Result:** Terms are registered and appear in the vocabulary list.
*   **Priority:** High

---

#### Test Case 5: Playground Speech Validation (Formatting & Persona)
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-002`, `REQ-006`
*   **Description:** Test that the agent follows style constraints during a live voice call.
*   **Steps:**
    1. Open the agent playground. Click **Start Call**.
    2. Speak clearly: `"What are three things I can do in n8n?"`
    3. Listen to the response.
*   **Expected Result:** 
    *   The agent does not speak out numbers (e.g. "one, two, three") in a list layout.
    *   The agent presents the response in a flat conversational paragraph (e.g., "In n8n you can connect triggers, map data fields, and execute workflows...").
*   **Priority:** High

---

#### Test Case 6: Playground Speech Validation (Vocabulary & Interruption)
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-003`, `REQ-005`
*   **Description:** Verify pronunciation of custom vocabulary and interruption behaviors.
*   **Steps:**
    1. During the call, ask: `"Is Retell AI compatible with n8n?"`
    2. Observe the transcription panel.
    3. While the agent is responding, speak clearly: `"Wait, tell me about the pricing instead."`
*   **Expected Result:**
    *   The transcription panel spells the acronyms correctly as `"n8n"` and `"Retell AI"`.
    *   The agent immediately stops speaking when interrupted by your voice, transitioning to the next topic.
*   **Priority:** High

---

#### Test Case 7: Call Logs Review
*   **Test Case ID:** `TC-007`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Audit the transcription results in the dashboard log.
*   **Steps:**
    1. Navigate to **Call Logs**.
    2. Open the log of the test call.
    3. Inspect the text transcript.
*   **Expected Result:**
    *   The transcript contains no markdown characters (`*` or `#`).
    *   The custom vocabulary acronym `"n8n"` is spelled correctly.
*   **Priority:** High
