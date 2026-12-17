# Test Plan: Retell AI Hands-On Beginner Course
## Topic 10: Analytics, Monitoring, and Latency Optimization

This document outlines the test cases and validation criteria to verify that a trainee can successfully read latency diagnostic graphs, track call billing metrics, compare LLM model latency performance, optimize prompt token allocations, and achieve target end-to-end voice delay thresholds.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** Retell AI developer portal, latency graphs debugger, and billing reports module.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topics 1 through 9, and is logged into the Retell AI console.
*   **Pre-requisites:**
    *   An active receptionist agent profile (`Trainee_Sarah_Receptionist`).
    *   Standard browser microphone setup configured for playground calling.

---

### 2. Test Cases

Below is the list of test cases to verify the Latency Optimization and Monitoring learning objectives.

#### Test Case 1: Render Latency Waterfall Graph
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Open a call log and inspect the components of the latency waterfall diagram.
*   **Steps:**
    1. Navigate to **Call Logs** in the dashboard.
    2. Click on a recent call record.
    3. Click **View Debugger** or **Latency Graph**.
    4. Confirm the visual rendering of STT, LLM, TTS, and network latency phases.
*   **Expected Result:** The latency dashboard opens, displaying waterfall graphs with millisecond values for each phase.
*   **Priority:** High

---

#### Test Case 2: Monitor Call Billing Costs
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that telephony, api base rates, and token counts are logged and visible.
*   **Steps:**
    1. Select a call entry from the logs.
    2. Scroll to the cost calculation card.
    3. Verify the display of input tokens, output tokens, calling minutes, and total price.
*   **Expected Result:** The call log details display precise token counts and monetary costs of the conversation.
*   **Priority:** High

---

#### Test Case 3: Switched Model Latency Validation
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `REQ-005`
*   **Description:** Swapping the LLM model to verify reduction in Time-to-First-Token (TTFT) latency.
*   **Steps:**
    1. In the agent configuration, switch the model from `gpt-4o` to `gpt-4o-mini`. Save settings.
    2. Place a playground test call, record the LLM phase latency.
*   **Expected Result:** Swapping to the optimized model successfully routes calls, resulting in a measurable drop in LLM phase latency (TTFT under 250ms).
*   **Priority:** High

---

#### Test Case 4: Prompt Length Optimization
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `REQ-005`
*   **Description:** Compress the system prompt size and verify input token reduction.
*   **Steps:**
    1. Replace the bloated 110-word receptionist prompt with the optimized 33-word system prompt.
    2. Save and execute a playground call.
    3. Check the call logs billing summary.
*   **Expected Result:** The input token count logged for LLM queries is significantly reduced, decreasing latency and cost.
*   **Priority:** High

---

#### Test Case 5: Low-Latency TTS Selection
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-003`, `REQ-005`
*   **Description:** Switch TTS voice to a turbo/low-latency model and measure synthesis duration.
*   **Steps:**
    1. In the agent voice settings, select **ElevenLabs Turbo** (or a native Retell Low-Latency voice).
    2. Run a test call and analyze the TTS segment on the waterfall graph.
*   **Expected Result:** TTS voice generation latency is reduced compared to standard synthesized voice baselines.
*   **Priority:** High

---

#### Test Case 6: Target End-to-End Performance Validation
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-002`
*   **Description:** Verify that the fully optimized agent achieves an End-to-End latency of under 800ms.
*   **Steps:**
    1. Conduct a multi-turn conversation with the fully optimized agent in the playground.
    2. Review the latency graph stats.
    3. Check the P90 total latency value (E2E sum of STT + LLM + TTS + RTT).
*   **Expected Result:** The aggregate P90 E2E voice response latency is validated to be under 800ms.
*   **Priority:** High
