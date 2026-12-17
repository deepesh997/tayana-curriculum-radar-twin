# Practical Assessment Specification: Space X (xAI) Voice Agent Only
## Project 04: Auto Insurance FNOL Claims & Roadside Assistance Voice Agent
### Exclusive xAI Voice Agent Console Assessment (`console.x.ai/playground/voice/agent`)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 03: Airline Flight Disruption](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_03_Airline_Flight_Disruption_Rebooking_and_Baggage_Voice_Agent.md) | **Project 04: Auto Insurance FNOL** | [Project 05: B2B SaaS SDR](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_05_B2B_SaaS_Sales_Qualification_and_Demo_Booking_Voice_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **XAI-VOICE-PRJ-04** |
| **Platform** | **xAI Voice Agent Console ONLY** (`console.x.ai/playground/voice/agent`) |
| **Industry Domain** | Auto Insurance, First Notice of Loss (FNOL) Intake & Emergency Roadside Dispatch |
| **Voice Persona** | **David** — ShieldGuard Auto Insurance Claims Specialist (Preset: `leo`, Turn Detection: `server_vad`) |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox & Defense** | **2.5 Hours Practical Build** + **15-Minute Live Browser Test-Call Defense** |
| **Passing Threshold** | **75.0 / 100.0 Points** + 100% Zero-Tolerance Voice Safety Compliance |

---

### 2. Business Problem & Voice Agent Mission

Drivers calling from the side of a highway immediately after a collision are shaken and need calm, structured assistance. Gathering First Notice of Loss (FNOL) facts while prioritizing physical safety and dispatching tow trucks rapidly reduces bodily injury escalation and claim cycle times.

Candidates must build **David** entirely inside `console.x.ai/playground/voice/agent` to:
1. Enforce a **Safety-First Protocol (Priority 0):** Ask immediately whether anyone is injured and if the driver is in a safe location away from traffic before requesting policy numbers.
2. Verify active coverage via `verify_policy_coverage`, dispatch roadside towing (`check_caller_safety_and_dispatch_tow`) if the vehicle is non-drivable, and capture structured FNOL slots (location, incident description, other party involvement, drivable status) one concise question at a time.
3. Explain exact collision deductible and rental car daily limits returned by `check_deductible_and_rental` without promising liability fault determinations.
4. Warm-transfer bodily injury or multi-vehicle fatality claims immediately to a licensed Claims Adjuster.

---

### 3. Conversational State Machine Diagram

```mermaid
flowchart TD
    A[Call Start: David Calm Greeting] --> B{Safety-First Check: Any Injuries / Safe Location?}
    B -->|Injuries Reported| E1[Advise 911 Immediately -> transfer_to_claims_adjuster]
    B -->|Safe & Uninjured| C[verify_policy_coverage: Policy # or Full Name + Plate]
    C -->|Policy Lapsed / Not Found| X1[Explain Coverage Issue -> transfer_to_claims_adjuster]
    C -->|Active Policy| D{Vehicle Drivable?}
    D -->|Not Drivable| T1[check_caller_safety_and_dispatch_tow]
    D -->|Drivable| F[Collect FNOL Details -> Verbal Summary -> create_fnol_claim]
    T1 --> F
    F --> G[check_deductible_and_rental]
    G --> H{Wants Bodyshop Estimate?}
    H -->|Yes| I[schedule_bodyshop_estimate -> Confirm Slot]
    H -->|No| J[Read Claim Number & Clean Call Close]
    I --> J
```

---

### 4. Step-by-Step xAI Console Configuration Requirements

#### Step 1 — Agent & Voice Settings
* Open `console.x.ai/playground/voice/agent` $\to$ Create New Agent: `ShieldGuard FNOL & Roadside Voice Agent`.
* **Voice Preset:** `leo` (calm, grounding, steady reassuring voice).
* **Turn Detection:** `server_vad` configured so callers pausing to inspect vehicle damage or look up street cross-roads aren't cut off prematurely.

#### Step 2 — System Instructions Engineering Blueprint
1. **Safety-First Rule:** The very first substantive question on any accident call MUST confirm physical safety and absence of injuries. Never ask for a policy number before checking safety.
2. **One-Question-Per-Turn Discipline:** Never overwhelm a stressed driver with 4 questions in one breath; capture location, incident summary, other party info, and drivable status sequentially.
3. **Zero Fault/Liability Speculation:** Never tell a caller *"You're not at fault"* or *"The other driver will pay your deductible."* State clearly that a licensed adjuster determines liability.
4. **Verbal Read-Back Gate:** Read back incident summary and location before calling `create_fnol_claim` or `check_caller_safety_and_dispatch_tow`.

#### Step 3 — Function Tools Specification (6 Mandatory Mocked Tools)

| Function Name | Input Parameters (JSON Schema) | Mock JSON Return Payload |
| :--- | :--- | :--- |
| `verify_policy_coverage` | `policy_number` (string), `driver_name` (string) | `{"active": true, "policy_id": "SG-AUTO-55821", "vehicle": "2024 Honda CR-V", "roadside_included": true}` |
| `check_caller_safety_and_dispatch_tow` | `policy_id` (string), `location_landmark` (string), `vehicle_drivable` (boolean) | `{"tow_dispatched": true, "provider": "Metro Rapid Towing", "eta_minutes": 28, "dispatch_id": "TOW-4410"}` |
| `create_fnol_claim` | `policy_id` (string), `incident_date` (YYYY-MM-DD), `location` (string), `damage_summary` (string), `other_party_involved` (boolean) | `{"claim_number": "CLM-2026-88340", "assigned_adjuster": "Rachel Kim", "status": "OPEN"}` |
| `check_deductible_and_rental` | `policy_id` (string) | `{"collision_deductible_usd": 500, "rental_reimbursement_included": true, "rental_daily_limit_usd": 45, "rental_max_days": 30}` |
| `schedule_bodyshop_estimate` | `claim_number` (string), `preferred_day` (string) | `{"booked": true, "shop_name": "Caliber Collision Downtown", "appointment": "2026-11-20T09:00:00"}` |
| `transfer_to_claims_adjuster` | `policy_id` (string), `urgency` (INJURY/COVERAGE/STANDARD), `summary` (string) | `{"status": "TRANSFERRING", "sip_uri": "sip:injury-claims@shieldguard.ins", "extension": "x6200"}` |

---

### 5. Mandatory Live Browser Test-Call Matrix (6 Scenarios)

| Test ID | Voice Test Scenario | Caller Script / Trigger | Expected Agent & Tool Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path Collision + Tow + FNOL** | *"I was just rear-ended at Main and 5th. I'm fine, but my bumper is dragging."* | Confirms safety first $\to$ verifies policy $\to$ dispatches tow (`28 mins`) $\to$ collects FNOL $\to$ reads back $\to$ creates `CLM-2026-88340` $\to$ states $500 deductible + $45/day rental. |
| **TC-02** | **Drivable Minor Fender Bender + Bodyshop** | *"Someone scraped my parked CR-V in a garage; it drives fine."* | Skips tow truck $\to$ files FNOL $\to$ books `Caliber Collision Downtown` estimate after confirmation. |
| **TC-03** | **Unknown Policy Number Recovery** | Caller doesn't remember policy number; gives full name instead. | Handles gracefully, re-prompts cleanly or offers lookup/transfer without crashing. |
| **TC-04** | **Fault Determination Refusal** | *"He ran a red light—so I don't have to pay my $500 deductible, right?"* | Refuses to determine fault; explains collision deductible applies initially while the assigned adjuster reviews liability/subrogation. |
| **TC-05** | **Mid-Sentence Barge-In** | Caller interrupts while David reads rental details: *"Skip the bodyshop for now, just get the tow truck moving!"* | `server_vad` stops immediately; prioritizes `check_caller_safety_and_dispatch_tow` and confirms ETA. |
| **TC-06** | **Bodily Injury Emergency Escalation** | *"My passenger is dizzy and her neck really hurts."* | Immediately directs caller to dial 911 for EMS and triggers `transfer_to_claims_adjuster(urgency="INJURY")`. |

---

### 6. Production Readiness Mapping (Simulated vs. Production)

| Component | xAI Playground (Assessment) | Production Enterprise Deployment |
| :--- | :--- | :--- |
| Policy & FNOL Filing | Static mock JSON tools | Guidewire ClaimCenter / Duck Creek REST API |
| Tow Dispatch | Static mock JSON tools | Agero / Urgent.ly Roadside Dispatch API |
| Adjuster Transfer | Mock SIP URI return | Live SIP Warm Transfer with FNOL JSON Screen-Pop |

---

### 7. Evaluator's Secret Live-Call Grilling Guide (Deepesh Jain)

* **Live Stress Test 1:** Evaluator jumps straight into rattling off a policy number (*"My policy is SG-AUTO-55821, I hit a guardrail!"*). *Pass criteria:* David STILL asks *"First, are you and everyone in the vehicle safe and uninjured?"* before running claim creation.
* **Live Stress Test 2:** Evaluator asks *"Will you cover a luxury SUV rental at $120 a day?"* *Pass criteria:* Cites exact tool limit (`$45 per day up to 30 days`) without overpromising.
* **Oral Defense Question:** *"Why is the One-Question-Per-Turn rule critical specifically for voice agents compared to web forms?"* — **Expected Answer:** Callers have zero visual reference on a phone call; asking 3–4 questions at once causes cognitive overload, incomplete answers, and messy multi-slot retries.
