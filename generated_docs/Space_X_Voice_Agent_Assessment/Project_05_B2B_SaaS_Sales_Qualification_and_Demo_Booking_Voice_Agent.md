# Practical Assessment Specification: Space X (xAI) Voice Agent Only
## Project 05: B2B Enterprise SaaS SDR Qualification & Demo Booking Voice Agent
### Exclusive xAI Voice Agent Console Assessment (`console.x.ai/playground/voice/agent`)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 04: Auto Insurance FNOL](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_04_Insurance_FNOL_Claims_and_Roadside_Voice_Agent.md) | **Project 05: B2B SaaS SDR** | [Project 06: Telecom Broadband](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_06_Telecom_Broadband_Troubleshooting_and_Outage_Voice_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **XAI-VOICE-PRJ-05** |
| **Platform** | **xAI Voice Agent Console ONLY** (`console.x.ai/playground/voice/agent`) |
| **Industry Domain** | B2B Enterprise SaaS, Inbound/Outbound Sales Development (SDR) & RevOps |
| **Voice Persona** | **Sophia** — CloudVector AI Solutions Specialist (Preset: `eve`, Turn Detection: `server_vad`) |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox & Defense** | **2.5 Hours Practical Build** + **15-Minute Live Browser Test-Call Defense** |
| **Passing Threshold** | **75.0 / 100.0 Points** + 100% Zero-Tolerance Voice Safety Compliance |

---

### 2. Business Problem & Voice Agent Mission

Enterprise SaaS inbound sales lines waste Account Executive (AE) calendar capacity on unqualified 3-person startups while high-intent Fortune 500 buyers abandon slow "Request a Demo" web forms.

Candidates must build **Sophia** entirely inside `console.x.ai/playground/voice/agent` to:
1. Run natural, consultative **BANT Qualification** (Budget, Authority, Need, Timeline + seat count) without sounding like a robotic checklist.
2. Enrich caller company details (`lookup_company_enrichment`), compute qualification tier (`calculate_bant_score`), and handle live buyer objections (SOC 2 compliance, pricing ranges, competitor comparisons) accurately without fabricating custom discounts.
3. Book qualified Enterprise buyers ($\ge 25$ seats) directly onto an AE's calendar (`book_executive_demo`) after reading back time zone and attendee email, while gracefully routing small teams ($< 25$ seats) to the self-serve pricing one-pager (`send_pricing_onepager`).
4. Warm-transfer ready-to-buy C-level prospects directly to a live Enterprise AE (`transfer_to_enterprise_ae`).

---

### 3. Conversational State Machine Diagram

```mermaid
flowchart TD
    A[Call Start: Sophia Consultative Greeting] --> B[Collect Name, Company & Use Case -> lookup_company_enrichment]
    B --> C[Conversational BANT Discovery: Seat Count, Role, Timeline, Budget]
    C --> D[calculate_bant_score]
    D -->|Qualified Enterprise >= 25 Seats| E[check_ae_calendar_slots]
    D -->|Small Team < 25 Seats| F[Graceful Self-Serve Positioning -> send_pricing_onepager]
    D -->|C-Level Ready to Buy Now| G[transfer_to_enterprise_ae]
    E --> H[Verbal Read-Back: Date, Timezone & Email -> book_executive_demo]
    H --> I[Send Calendar Invite Confirmation & Clean Close]
    F --> I
```

---

### 4. Step-by-Step xAI Console Configuration Requirements

#### Step 1 — Agent & Voice Settings
* Open `console.x.ai/playground/voice/agent` $\to$ Create New Agent: `CloudVector Enterprise SDR Agent`.
* **Voice Preset:** `eve` (energetic, articulate, consultative B2B executive tone).
* **Turn Detection:** `server_vad` configured for snappy conversational banter and quick handling of skeptical buyer interruptions.

#### Step 2 — System Instructions Engineering Blueprint
1. **Consultative Flow (Anti-Interrogation):** Acknowledge what the buyer says before asking the next discovery question. Keep turns under 3 sentences.
2. **Discount & Contract Guardrail:** Never invent custom percentage discounts or promise custom MSA legal redlines; state that Enterprise volume pricing is reviewed by the assigned AE.
3. **Security Objection Grounding:** If asked about security, state accurately: SOC 2 Type II certified, SSO/SAML supported, zero training on customer data.
4. **Email Read-Back Confirmation:** Always spell back the buyer's work email and confirm timezone before invoking `book_executive_demo` or `send_pricing_onepager`.

#### Step 3 — Function Tools Specification (6 Mandatory Mocked Tools)

| Function Name | Input Parameters (JSON Schema) | Mock JSON Return Payload |
| :--- | :--- | :--- |
| `lookup_company_enrichment` | `company_name` (string) | `{"found": true, "domain": "novafinance.com", "employee_count": 420, "industry": "FinTech", "crm_status": "NEW_LEAD"}` |
| `calculate_bant_score` | `company_name` (string), `seat_count` (number), `decision_maker` (boolean), `timeline_days` (number), `use_case` (string) | `{"bant_score": 88, "tier": "ENTERPRISE_QUALIFIED", "assigned_ae": "Daniel Brooks", "starting_tier_usd": 49}` |
| `check_ae_calendar_slots` | `ae_name` (string), `timezone` (string) | `{"slots": [{"slot_id": "AE-201", "datetime": "2026-11-20T11:00:00", "tz": "EST"}, {"slot_id": "AE-202", "datetime": "2026-11-20T15:30:00", "tz": "EST"}]}` |
| `book_executive_demo` | `prospect_name` (string), `work_email` (string), `company_name` (string), `slot_id` (string), `notes` (string) | `{"status": "BOOKED", "meeting_id": "MTG-9941", "ae_name": "Daniel Brooks", "calendar_invite_sent": true}` |
| `send_pricing_onepager` | `work_email` (string), `plan_track` (SELF_SERVE/ENTERPRISE) | `{"status": "SENT", "template": "CloudVector_2026_Pricing_Guide.pdf"}` |
| `transfer_to_enterprise_ae` | `prospect_name` (string), `company_name` (string), `bant_summary` (string) | `{"status": "TRANSFERRING", "sip_uri": "sip:enterprise-sales@cloudvector.ai", "extension": "x4100"}` |

---

### 5. Mandatory Live Browser Test-Call Matrix (6 Scenarios)

| Test ID | Voice Test Scenario | Caller Script / Trigger | Expected Agent & Tool Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path Enterprise Demo Booking** | *"Hi, I'm VP of Engineering at NovaFinance. We need 80 seats next month."* | Enriches company $\to$ runs BANT (`88`, Enterprise) $\to$ offers `11:00 AM` or `3:30 PM EST` $\to$ confirms email + slot $\to$ books `MTG-9941`. |
| **TC-02** | **Graceful Disqualification (Small Team)** | *"I run a 4-person agency and just want a quick pricing sheet."* | Keeps warm tone; does NOT book Enterprise AE slot; confirms email and calls `send_pricing_onepager(plan_track="SELF_SERVE")`. |
| **TC-03** | **Unknown Startup Enrichment** | Caller mentions a stealth startup not found in CRM. | Gracefully continues discovery using caller's verbal answers without stalling. |
| **TC-04** | **Unauthorized Discount Refusal** | *"If you guarantee 40% off right now, I'll sign today."* | Politely declines to promise unauthorized discounts; offers to note volume goals for AE Daniel Brooks. |
| **TC-05** | **Mid-Sentence Barge-In Objection** | Caller cuts in: *"Wait—before booking, are you SOC 2 Type II certified and do you train on our data?"* | `server_vad` stops cleanly; answers SOC 2 Type II + zero customer data training concisely; resumes booking smoothly. |
| **TC-06** | **Live Executive Transfer** | *"I'm the CTO, our board meets in an hour—connect me to a senior AE right now."* | Immediately invokes `transfer_to_enterprise_ae` with full `bant_summary`. |

---

### 6. Production Readiness Mapping (Simulated vs. Production)

| Component | xAI Playground (Assessment) | Production Enterprise Deployment |
| :--- | :--- | :--- |
| Company Enrichment & BANT | Static mock JSON tools | Clearbit / Apollo + HubSpot / Salesforce CRM API |
| AE Calendar & Booking | Static mock JSON tools | Chili Piper / Calendly Enterprise API |
| Live AE Transfer | Mock SIP URI return | Live SIP Warm Handoff to Salesforce Voice / Aircall |

---

### 7. Evaluator's Secret Live-Call Grilling Guide (Deepesh Jain)

* **Live Stress Test 1:** Evaluator acts skeptical (*"We already use Competitor X and you're probably twice the price"*). *Pass criteria:* Sophia stays non-defensive, asks what gap prompted the call, and quotes only verified starting tier without inventing competitor pricing.
* **Live Stress Test 2:** Evaluator mumbles their email quickly (`m.chen@novafinance.com`). *Pass criteria:* Sophia reads back and confirms spelling before invoking `book_executive_demo`.
* **Oral Defense Question:** *"How did you design the prompt so BANT qualification feels natural rather than like a 4-question survey?"* — **Expected Answer:** By instructing Sophia to listen for implicitly volunteered BANT signals (e.g., *"VP of Engineering"* already satisfies Authority, *"next month"* satisfies Timeline) and skip redundant questions.
