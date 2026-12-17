# Concept Guide: Tools Hands-On Course
## Topic 12: Bolna.ai Integration (AI Voice Calling Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_12/test_plan.md)

---

This concept guide details the components of conversational AI voice platforms and maps the architecture of outbound calling campaigns.

---

### 1. Conversational AI Voice Architecture
Outbound calling platforms integrate multiple distinct technologies (Speech-to-Text, LLMs, Text-to-Speech) into a real-time stream.

```mermaid
graph TD
    subgraph Webhook Pipeline
        n8n[n8n Automation Engine]
    end
    subgraph Bolna.ai Orchestrator
        API[API Gateway]
        STT[STT: Whisper / Deepgram]
        LLM[LLM Prompt Router]
        TTS[TTS: ElevenLabs / Cartesia]
        Webhook[Webhook Dispatcher]
    end
    subgraph Telephony Provider
        SIP[SIP / Twilio Trunk]
    end
    subgraph End User
        Phone[Customer Phone]
    end

    n8n -->|1. POST /calls| API
    API -->|2. Dial Phone| SIP
    SIP -->|3. Establish Audio| Phone
    Phone -->|4. Customer Speech| SIP
    SIP -->|5. Raw Audio Stream| STT
    STT -->|6. Convert Text| LLM
    LLM -->|7. Generate Response| TTS
    TTS -->|8. Synthesize Audio| SIP
    SIP -->|9. Voice Playback| Phone
    SIP -->|10. Hang Up| Webhook
    Webhook -->|11. POST call.completed| n8n
```

---

### 2. Core Concepts & Definitions

#### 2.1 Conversational Voice Stack
*   **Speech-to-Text (STT):** Converts raw audio from the customer's microphone into text in real-time.
*   **Large Language Model (LLM):** Evaluates the parsed text against system prompts to determine the next conversational step.
*   **Text-to-Speech (TTS):** Converts the generated response back into a natural, synthesized voice.

#### 2.2 System Prompts and Conversational Steering
The system prompt defines how the agent handles dialogue:
*   **Persona:** e.g., "You are Ava, a helpful assistant at Apex Clinic."
*   **Objective:** e.g., "Confirm if the caller can attend their appointment tomorrow at 3 PM."
*   **Rules:** e.g., "If they request to reschedule, instruct them to call back during business hours. Do not make up dates."

#### 2.3 Post-Call Metadata Extraction
Once the call hangs up, the LLM processes the complete transcript to extract key-value variables:
*   `confirmed`: `true` or `false`
*   `notes`: "Caller stated they might be 5 minutes late."
This structured metadata is sent to webhook receivers, allowing databases to be updated without needing to parse raw text transcripts.

---

### 3. API Payload Structuring
Standard formats for API requests and webhook payloads:

#### 3.1 Outbound Call Request (POST)
*   Endpoint: `POST https://api.bolna.ai/v1/calls`
*   Body:
    ```json
    {
      "recipient_phone": "+15559988",
      "agent_id": "agent_1082",
      "custom_variables": {
        "name": "Steve",
        "appointment_time": "July 26 at 3:00 PM"
      }
    }
    ```

#### 3.2 Webhook Completion Event
```json
{
  "call_id": "call_9921abcf",
  "status": "completed",
  "duration_seconds": 42,
  "transcript": "Agent: Hi Steve... User: Yes I will be there.",
  "extractions": {
    "attendance_confirmed": true,
    "reschedule_requested": false
  }
}
```

---

### 4. Constraints & Best Practices
*   **First Word Latency:** A delay of more than 1 second after a user stops speaking can make the conversation feel unnatural. Use fast STT/TTS models to minimize latency.
*   **Answering Machine Detection (AMD):** Outbound calls should automatically detect voicemail systems, either leaving a message or hanging up to save credits.
