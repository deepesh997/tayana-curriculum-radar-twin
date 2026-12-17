# Requirement Document: Retell AI Hands-On Beginner Course
## Topic 8: Call Disconnection & Post-Call Summaries

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Call Disconnection & Post-Call Summaries |
| **Course** | Retell AI - Hands On Beginner Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to manage call termination parameters and configure post-call AI analysis schemas to extract structured conversational metadata. Trainees will learn to control silence timeouts, configure user reminders, tune voice activity detection (VAD) settings, and extract custom JSON keys (like customer sentiment, caller satisfaction, and lead eligibility) directly from transcripts.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Configuring agent-level silence disconnect rules, specifically `end_call_after_silence_ms`.
    *   Setting up user inactivity warnings using `reminder_trigger_ms` and `reminder_max_count`.
    *   Tuning Voice Activity Detection (VAD) settings such as Interruption Sensitivity and Denoising Modes (No denoising, Remove noise, Remove noise + background speech).
    *   Identifying call disconnect reasons (`user_hangup`, `inactivity`, `agent_hangup`) in call debug logs.
    *   Configuring a custom post-call analysis schema in the Retell dashboard using four data types:
        *   **Boolean:** True/False values (e.g., `is_lead_qualified`).
        *   **Text:** Custom text parameters (e.g., `caller_main_issue`).
        *   **Number:** Numeric scores (e.g., `satisfaction_score`).
        *   **Selector (Enum):** A predefined list of categories (e.g., `caller_sentiment`).
    *   Writing an analysis prompt to instruct Retell's post-call LLM on how to resolve the custom keys.
    *   Testing call disconnections via the playground and verifying the resulting post-call JSON payload.
*   **Out of Scope:**
    *   Setting up external databases or warehouse tables to store the extracted analysis payloads.
    *   Configuring complex CRM workflow integrations (covered in advanced integration courses).

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 7**.
*   An active Retell AI developer account.
*   A configured agent profile (`Trainee_Sarah_Receptionist`).

---

### 4. Functional Requirements

Below are the key requirements that the Call Disconnection & Post-Call Summaries exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Inactivity Timeout | The system shall automatically terminate the call if the caller remains silent for a duration exceeding the configured silence limit (`end_call_after_silence_ms`). | High |
| **REQ-002** | User Reminders | The system shall play a designated warning prompt if the user goes silent for a set duration after the AI speaks, up to a specified count. | High |
| **REQ-003** | VAD Tuning | The dashboard shall allow the trainee to adjust Voice Activity Detection parameters (interruption sensitivity and denoising) to optimize speech detection. | High |
| **REQ-004** | Schema Setup | The dashboard shall support defining custom analysis schema variables (Boolean, Text, Number, Selector). | High |
| **REQ-005** | Prompt Configuration | The dashboard shall support custom LLM prompts instructing the post-call analyzer how to extract the schema values. | High |
| **REQ-006** | API Retrieval | The Get Call API and webhook events shall return the structured custom keys inside a unified analysis JSON block. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Silence Timer Precision | The system must track user silence duration and initiate call disconnect within 500ms of reaching the `end_call_after_silence_ms` threshold. |
| **TR-002** | VAD Turn-Taking Analysis | The voice pipeline must use Voice Activity Detection (VAD) algorithms to distinguish caller pauses from user completion, matching the Interruption Sensitivity coefficient. |
| **TR-003** | Structured JSON Formatting | The post-call processor must compile the extracted variables into a structured JSON payload nested within the `call_analysis` property of the response. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to prevent infinite calling loops due to silence and how to extract business intelligence from call recordings. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee configured disconnect rules, silence reminders, VAD sensitivity, and successfully extracted custom analysis variables. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's test calls generate transcripts of sufficient length (at least one conversational turn) to trigger the post-call analysis processing.
*   **Assumption 2 (ASM-002):** The trainee understands basic JSON formatting and property extraction techniques.
*   **Constraint 1 (CON-001):** Retell's post-call analysis can take up to 10 seconds to execute after the call terminates before data is fully populated in the logs or dispatched via webhooks.
*   **Constraint 2 (CON-002):** If a call fails to establish audio (e.g., immediate user hangup or network connect failure under 2 seconds), post-call LLM analysis is skipped to conserve resources.
