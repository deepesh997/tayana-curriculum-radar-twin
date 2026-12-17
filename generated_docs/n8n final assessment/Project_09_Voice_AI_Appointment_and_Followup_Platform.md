# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 09: Voice AI Appointment & Follow-Up Platform
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 08: Fraud Quarantine](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_08_AI_Data_Quality_and_Fraud_Quarantine_Gateway.md) | **Project 09: Voice AI Platform** | [Project 10: Enterprise Knowledge](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_10_Enterprise_Knowledge_and_Workflow_Agent_Platform.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 09: Voice AI Appointment & Follow-Up Platform |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-09** |
| **Difficulty Level** | Very Hard (Voice Agent Telephony & Real-Time Scheduling Architecture) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Usage-Based (₹5–₹15/minute) + Monthly Clinic/Agency Subscription |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, Cron Poller, Code nodes & PostgreSQL nodes
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker)
 [3] VOICE TELEPHONY   : Retell AI, Vapi, or Twilio Voice API / Inbound-Outbound Webhooks
 [4] CALENDAR ENGINE   : Google Calendar API (OAuth2) with Real-Time Free/Busy Availability Check
 [5] LLM & STRUCTURING : OpenAI API (`gpt-4o-mini`) for Structured Call Transcript Classification
 [6] FALLBACK MESSAGING: WhatsApp Business API / Twilio SMS (Unanswered call follow-up texts)
 [7] TEAM ESCALATIONS  : Slack Webhook / Microsoft Teams (Cancellation & rescheduling alerts)
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Healthcare clinics, legal practices, and high-ticket sales teams lose 20% to 35% of their monthly revenue due to patient/client no-shows and missed appointments. Staff spend hours manually dialing reminder calls:
1. **Inefficient Manual Calling:** Receptionists cannot reach patients who work during business hours; calls go to voicemail without structured follow-ups.
2. **Double-Booking During Phone Rescheduling:** When callers ask to reschedule over the phone, agents without synchronized calendar validation double-book physician slots.
3. **Unstructured Call Outcomes:** Voice notes and voicemail statuses remain trapped in call logs without updating internal CRM or scheduling databases.

#### 2.2 The Automation Solution
Candidates must build an autonomous **Voice AI Appointment & Follow-Up Platform** in n8n that:
* Polls PostgreSQL for upcoming appointments scheduled within the next 24 hours.
* Initiates an outbound interactive phone call via a Voice AI Provider (Retell AI, Vapi, or Twilio Voice).
* Supplies the voice agent with personalized patient details, physician name, and original appointment time.
* Handles real-time appointment outcomes: Confirmation, Cancellation, or Rescheduling.
* Validates Google Calendar in real time before confirming a rescheduled slot (preventing conflicts).
* Ingests call end-of-call webhooks and uses structured LLM outputs to parse transcripts into standardized database fields.
* Sends automated fallback SMS / WhatsApp messages when calls go unanswered, busy, or to voicemail.
* Logs call recordings, transcripts, and status updates into PostgreSQL.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Scheduled Cron Every Morning at 08:00 AM] -->|Query DB| B[Phase 1: Fetch Appointments Scheduled in Next 24h]
    B --> C[Phase 2: Check Idempotency: Has Call Already Been Made?]
    
    C -->|Already Called Today| X1[Skip Record & Suppress Duplicate Dialing]
    C -->|Pending Call| D[Phase 3: Trigger Outbound Voice Call API Retell/Vapi/Twilio]
    
    D -->|Patient Answers Phone| E[Phase 4: Voice Agent Interactive Dialogue]
    D -->|Call Failed: Busy / Voicemail / No-Answer| F[Phase 5: Automated Fallback SMS / WhatsApp Dispatch]
    
    E -->|Patient Requests Reschedule| G[Phase 6: Real-Time Google Calendar Slot Check Tool Call]
    G -->|Slot Verified Free| H[Reserve New Slot in Calendar & Confirm to Caller]
    
    E -->|Call Concludes| I[Trigger: Voice Provider Webhook POST /v1/voice/call-completed]
    I -->|Raw Call Audio & Transcript| J[Phase 7: LLM Call Outcome Structuring Engine]
    
    J -->|Extracted JSON: CONFIRMED / CANCELLED / RESCHEDULED| K{Outcome Classification}
    
    K -->|CONFIRMED| L[Update PostgreSQL Status: CONFIRMED & Send Confirmation SMS]
    K -->|CANCELLED| M[Release Google Calendar Slot & Alert Clinic Staff on Slack]
    K -->|RESCHEDULED| N[Update PostgreSQL with New Timestamp & Update Calendar Event]
    
    L --> O[Phase 8: Persist Full Transcript & Recording URL into Database]
    M --> O
    N --> O
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Practitioners Master Table
CREATE TABLE practitioners (
    doctor_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    specialty VARCHAR(100) NOT NULL,
    calendar_id VARCHAR(255) NOT NULL,
    clinic_room VARCHAR(50)
);

-- 2. Patient Appointments Master Table
CREATE TABLE patient_appointments (
    appointment_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    patient_name VARCHAR(100) NOT NULL,
    patient_phone VARCHAR(50) NOT NULL,
    patient_email VARCHAR(255) NOT NULL,
    doctor_id VARCHAR(50) REFERENCES practitioners(doctor_id),
    scheduled_time TIMESTAMP WITH TIME ZONE NOT NULL,
    google_calendar_event_id VARCHAR(255) UNIQUE,
    appointment_status VARCHAR(50) DEFAULT 'SCHEDULED', -- SCHEDULED, CONFIRMED, RESCHEDULED, CANCELLED, NO_ANSWER
    call_attempts_count INT DEFAULT 0,
    last_call_timestamp TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Voice Call History & Telemetry Table
CREATE TABLE voice_call_logs (
    call_log_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    appointment_id UUID REFERENCES patient_appointments(appointment_id),
    telephony_call_id VARCHAR(100) UNIQUE NOT NULL,
    call_status VARCHAR(50) NOT NULL, -- COMPLETED, BUSY, NO_ANSWER, FAILED, VOICEMAIL
    call_duration_seconds INT DEFAULT 0,
    recording_url VARCHAR(500),
    full_transcript TEXT,
    classified_outcome VARCHAR(50), -- CONFIRMED, CANCELLED, RESCHEDULED, NEEDS_STAFF_FOLLOWUP
    sentiment VARCHAR(50),
    confidence_score NUMERIC(3, 2),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1 & 2: Scheduled Poller & Deduplication Check
* **Trigger:** Scheduled Cron node running daily at 08:00 AM (or manual test trigger).
* **Database Query:** Fetch all appointments where `scheduled_time` is between `NOW() + INTERVAL '2 hours'` and `NOW() + INTERVAL '26 hours'` and `appointment_status = 'SCHEDULED'`.
* **Idempotency Check:** If `call_attempts_count >= 2`, do not dial; route directly to human receptionist.

#### Phase 3 & 4: Outbound Voice AI Agent Integration
* **API Call:** Call Voice API (Retell AI, Vapi, or Twilio Voice) to initiate outbound phone call to `patient_phone`.
* **Dynamic Context Injection:**
  * Supply prompt variables: `patientName`, `doctorName`, `appointmentDate`, `appointmentTime`.
  * Define Voice Agent Objective: *"Politely confirm the appointment. If patient asks to reschedule, check available slots. If cancelling, ask for brief reason."*

#### Phase 5: Unanswered Call Fallback (SMS / WhatsApp)
* **Telephony Status Webhook:** If status is `NO_ANSWER`, `BUSY`, or `VOICEMAIL`:
  * Update `call_attempts_count = call_attempts_count + 1`.
  * Dispatch automated WhatsApp / SMS message:
    *"Hi {{ patient_name }}, we tried calling regarding your appointment with {{ doctor_name }} tomorrow at {{ time }}. Please reply '1' to Confirm or '2' to Reschedule."*

#### Phase 6: Real-Time Calendar Rescheduling Tool
* **Google Calendar Integration:**
  * When patient requests a new slot during the call:
    * Query Google Calendar API for free/busy intervals on requested day.
    * Ensure candidate slot does not overlap with existing events.
    * Update `google_calendar_event_id` with new start and end timestamps.

#### Phase 7 & 8: Post-Call Webhook & LLM Transcript Structuring
* **Webhook Receiver:** Listen at `POST /v1/voice/call-completed`.
* **LLM Structuring Node:**
  * Ingest `transcript`. Prompt `gpt-4o-mini` to extract structured JSON:
    ```json
    {
      "classifiedOutcome": "CONFIRMED | CANCELLED | RESCHEDULED | UNRESOLVED",
      "rescheduledTimestampUtc": "ISO_STRING or null",
      "cancellationReason": "string or null",
      "patientSentiment": "COOPERATIVE | FRUSTRATED | CONFUSED",
      "summary": "Patient confirmed attendance and asked about parking facilities."
    }
    ```
  * Update PostgreSQL `patient_appointments` and insert into `voice_call_logs`.
  * If `CANCELLED`, send immediate alert to clinic reception Slack channel to open up slot.

---

### 6. Synthetic Mock Payloads & Test Assets

#### Outbound Appointment Ingestion Record (`patient_appointments`)
```json
{
  "appointmentId": "APT-2026-99214",
  "patientName": "Sunita Rao",
  "patientPhone": "+91 98450 77123",
  "patientEmail": "sunita.rao@gmail.com",
  "doctorId": "DOC-CARDIOLOGY-01",
  "scheduledTime": "2026-10-29T10:30:00Z"
}
```

#### Mock Call Completed Webhook Payload (`POST /v1/voice/call-completed`)
```json
{
  "callId": "CALL-VAPI-883019",
  "appointmentId": "APT-2026-99214",
  "callStatus": "COMPLETED",
  "durationSeconds": 68,
  "recordingUrl": "https://api.vapi.ai/recordings/call-883019.mp3",
  "transcript": "Agent: Hello Sunita, this is Dr. Sharma's clinic calling to confirm your cardiology checkup tomorrow at 10:30 AM. Will you be attending?\nPatient: Yes, I will definitely be there! Thank you for the reminder.\nAgent: Wonderful! Please arrive 10 minutes early. Have a great day!"
}
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Successful Voice Confirmation** | Call completed; patient says *"Yes, I will attend"*. | LLM classifies `CONFIRMED`; DB status updated to `CONFIRMED`; confirmation SMS sent. |
| **TC-02** | **Voice Reschedule with Calendar Check** | Patient asks to reschedule to Thursday 3:00 PM. | Tool checks Google Calendar; slot is open; calendar event moved; DB updated to `RESCHEDULED`. |
| **TC-03** | **Voice Cancellation & Slot Release** | Patient says *"I need to cancel my appointment"*. | LLM classifies `CANCELLED`; Google Calendar event deleted; clinic Slack alerted of open slot. |
| **TC-04** | **Unanswered Call Fallback SMS** | Telephony returns `NO_ANSWER`. | Attempt counter incremented; fallback WhatsApp template dispatched; status marked `NO_ANSWER`. |
| **TC-05** | **Calendar Double-Booking Defense** | Patient requests slot already occupied on Google Calendar. | Voice agent informs caller slot is taken; suggests next alternative open window. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"How do you prevent duplicate phone calls if the cron job runs while an outbound call is still actively ringing?"*
  * **Expected Answer:** We update `appointment_status = 'CALL_IN_PROGRESS'` and set `last_call_timestamp = NOW()` inside an atomic SQL transaction before dispatching the telephony API call. Any concurrent query ignores records with active call flags.
* **Question 2:** *"What happens if the telephony webhook delivers the call transcript with background noise or speech-to-text garbling?"*
  * **Expected Answer:** The LLM structuring node includes a confidence score. If the model cannot determine intent with $> 0.80$ confidence, it marks the outcome as `UNRESOLVED` and routes the transcript to human clinic staff for manual follow-up.

