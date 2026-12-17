# Requirement Document: Retell AI Hands-On Beginner Course
## Topic 2: Configuring Agent Prompts & System Instructions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Configuring Agent Prompts & System Instructions |
| **Course** | Retell AI - Hands On Beginner Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to design and structure system prompts specifically optimized for conversational voice agents. Trainees will learn to establish a distinct persona, implement strict response guidelines (avoiding visual characters like emojis, markdown, or lists that confuse Text-to-Speech engines), manage voice-specific constraints such as user interruption handling, and register custom vocabularies for industry jargon or brand names.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Constructing system prompt hierarchies (Identity, Core Objective, Conversation Flow, Style Guidelines, Constraints).
    *   Implementing voice-centric response rules (short answers under 2 sentences, spelling out numbers/acronyms, omitting list symbols like hyphens or asterisks).
    *   Setting up **Custom Vocabularies** in the Retell AI dashboard to ensure accurate speech-to-text (STT) transcription and text-to-speech (TTS) pronunciation.
    *   Configuring agent interruption sensitivity parameters.
    *   Testing the prompt rules and custom vocabulary in the browser playground.
*   **Out of Scope:**
    *   Configuring external database lookups (RAG) within the prompt.
    *   Integrating translation APIs or custom multilingual routing scripts.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1**.
*   An active Retell AI account and dashboard access.
*   Working audio input/output devices (microphone and speakers).

---

### 4. Functional Requirements

Below are the key requirements that the Agent Prompts & System Instructions exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Prompt Hierarchy | The dashboard shall allow structuring LLM prompts with defined sections: Role/Identity, Core Objective, Rules, and Constraints. | High |
| **REQ-002** | TTS Optimization | The system prompt shall restrict agent output to plain text optimized for Text-to-Speech (TTS), strictly forbidding emojis, markdown bolding, lists, and special math/currency symbols. | High |
| **REQ-003** | Interruption Handling | The agent setup shall support configuring interruption sensitivity (e.g. high/low tolerance) so the agent halts speech immediately when the user speaks. | High |
| **REQ-004** | Custom Vocabulary | The portal shall allow adding a custom vocabulary dictionary specifying domain-specific terms (e.g., `"Retell"`, `"n8n"`, `"SaaS"`) to improve STT/TTS phonetic accuracy. | High |
| **REQ-005** | Vocabulary Pronunciation | The agent must correctly pronounce and recognize custom vocabulary words during live conversations. | High |
| **REQ-006** | Interactive Validation | The playground test environment shall allow the trainee to verify constraint compliance by attempting to force the agent to list items or speak custom terms. | High |
| **REQ-007** | Call Log Transcript | The generated call log transcripts shall confirm that the agent followed style constraints and correctly parsed custom terms. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | TTS Prompt Formatting | The LLM engine must convert outputs into clean plain text streams before feeding them to the TTS synthesizer (e.g. converting `$` to `dollars`, `*` to nothing). |
| **TR-002** | Phonetic Map Loading | The custom vocabulary pipeline must injection-load vocabulary dictionaries into the STT/TTS engine's language models prior to starting WebRTC call streams. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn the difference between standard text chatbot prompting and voice-agent prompting, where verbal output flow is critical. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the agent prompt successfully prevents markdown layouts and accurately handles domain-specific vocabulary. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The LLM model selected is instruction-following and respects negative constraints (e.g. "Do not output lists").
*   **Constraint 1 (CON-001):** Broad, overly complex custom vocabularies can sometimes lead to spelling collisions in transcription, so trainees must focus on precise terms.
