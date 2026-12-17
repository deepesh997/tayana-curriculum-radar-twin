# Tayana Academy: Retell AI Voice Agent Assessment Suite
## AI Lead Generation & Admission Counselling Voice Agent
### Lead Evaluator / Assessment Director: Deepesh Jain

---

### 🗺️ Master Assessment Suite Navigation
* 📋 **[Master Practical Assessment Specification](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tayana_Academy_Retell_AI_Voice_Agent_Assessment/Tayana_Academy_Retell_AI_Voice_Agent_Assessment_Specification.md)** — Complete 22-section assessment charter, conversation state machine, custom tool specifications, backend contracts, 30-scenario test matrix, and 100-point rubric.
* 📄 **[Source Scope Document (Word Docx)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/Tayana_Academy_Retell_AI_Voice_Agent_Assessment_Scope.docx)** — Original uploaded assessment scope document.

---

### 1. Executive Summary

This assessment suite evaluates a candidate's technical capability to build an end-to-end, production-hardened **Outbound AI Lead Generation & Admission Counselling Voice Agent** on the **Retell AI Platform** for **Tayana Academy**.

The agent is designed to contact eligible educational inquiries, verify identity, assess career goals, provide accurate course information from an approved knowledge base, calculate deterministic lead scores, and route high-intent candidates to admissions counsellors.

```mermaid
flowchart TD
    LeadDB["1. Synthetic Leads (PostgreSQL / CRM)"] --> OutboundDispatch["2. Outbound Dispatch API (E.164 + DND Check)"]
    OutboundDispatch --> Retell["3. Retell AI Telephony & Voice Agent<br>(Indian English Voice / <900ms Latency)"]
    Retell --> StateMachine["4. 9-Stage Conversational State Machine<br>(Identity -> Discovery -> FAQ -> Score)"]
    StateMachine --> CustomTools["5. Backend Custom Tools / Function Calling<br>(Lead Update, Callback, Counsellor Transfer)"]
    StateMachine --> PostCall["6. Post-Call Extraction Engine<br>(Structured JSON + Sentiment + Summary)"]
    PostCall --> CRMUpdate["7. CRM Persistence & Notification Dispatch"]
```

---

### 2. Core Curriculum & Assessment Deliverables

Candidates must construct and submit a fully working voice agent ecosystem covering:
1. **Retell AI Agent Setup:** Natural Indian English voice, barge-in handling (<300ms), silence detection, and dynamic variable ingestion.
2. **Knowledge Base Governance:** Structured grounding across Tayana Academy's 6 core programs (AI Engineering, Pro-Code Agentic, Low-Code Agentic, ML Engineering, Python, Full Stack MERN) with zero commercial hallucinations.
3. **Custom Function Integration:** Backend API handlers for `get_lead_details`, `update_lead_details`, `update_lead_status`, `schedule_callback`, `transfer_to_counsellor`, and `mark_do_not_call`.
4. **Deterministic Lead Scoring:** Point-based evaluation classifying leads into HOT ($\ge 70$), WARM (45–69), COLD ($<45$), DNC, and CALLBACK_REQUIRED.
5. **Quality Assurance Matrix:** Formal execution logs for the mandatory 30-scenario test pack (nominal calls, wrong numbers, pricing objections, transfer dropouts, and DND suppression).
6. **Loom Video Defense:** A 15–20 minute technical walkthrough covering architecture, live call execution, and code review.

---

### 3. Evaluation Standards & Lead Evaluator
* **Lead Evaluator:** **Deepesh Jain**
* **Timebox:** 5 to 7 Working Days
* **Passing Threshold:** 70 / 100 Points
* **Zero-Tolerance Gates:** Zero ungrounded fee/placement promises, zero DND violations, and zero credential leaks.
