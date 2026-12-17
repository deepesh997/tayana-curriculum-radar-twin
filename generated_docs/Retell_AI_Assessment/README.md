# 🎙️ Retell AI Voice Agent Assessment Suite
## Project: ApexCare Health Clinic — Patient Triage, Appointment Scheduling & Emergency Escalation
### Lead Evaluator & Course Director: Deepesh Jain

---

### 🗺️ Master Assessment Navigation

* 📋 **[Master Practical Assessment Specification](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Retell_AI_Assessment/Retell_AI_Voice_Agent_Comprehensive_Assessment.md)** — Complete 14-chapter self-contained assessment document, clinical scenario, voice tuning specifications, function calling contracts, 15-scenario QA matrix, and 100-point rubric.
* 📁 **[Retell AI Hands-On Beginner Course Folder](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Retell_AI/README.md)** — Master index of all 11 topics and practical exercises.

---

### 1. Executive Summary

This assessment tests a candidate's technical mastery in engineering, configuring, grounding, and defending an enterprise-grade **Conversational Voice Agent** on the **Retell AI Platform** (`https://console.retellai.com`).

Candidates take on the role of **Lead Voice AI Architect** for **ApexCare Regional Medical Group**, building **ApexCare Clara**—an inbound voice receptionist that screens clinical symptoms, enforces immediate 911 escalation for acute life-threatening emergencies, checks real-time doctor availability, books appointments via custom function calls, and generates structured post-call JSON summaries.

```mermaid
flowchart TD
    Caller["Inbound Patient Call"] --> Retell["Retell AI Telephony & Audio Engine<br>(<300ms Barge-in / <900ms Latency)"]
    Retell --> StateMachine["6-Stage Clinical State Machine<br>(Greeting -> Emergency Triage -> Identity -> Doctor Match -> Booking -> Wrap-up)"]
    StateMachine --> Tools["Custom Tools / Function Calling<br>(check_slot_availability, book_appointment, transfer_nurse)"]
    StateMachine --> Guardrails["Clinical Safety Firewall<br>(P0 Emergency 911 Advisory / Zero Prescription Hallucination)"]
    StateMachine --> PostCall["Post-Call Structured JSON Engine<br>(Call Summary + Sentiment + Disposition)"]
```

---

### 2. Candidate Deliverables & Evaluation Standards
* **Target Platform:** Retell AI (`console.retellai.com`)
* **Timebox:** 2 to 3 Hours (Live Lab) or 3 Working Days (Take-Home Project)
* **Passing Score:** 75.0 / 100.0 Points (Distinction: 90+ Points)
* **Lead Evaluator:** Deepesh Jain
* **Non-Negotiable Zero-Tolerance Gates:** P0 Emergency life-safety compliance, zero medical diagnosis/prescription hallucinations, and zero system prompt leakage.
