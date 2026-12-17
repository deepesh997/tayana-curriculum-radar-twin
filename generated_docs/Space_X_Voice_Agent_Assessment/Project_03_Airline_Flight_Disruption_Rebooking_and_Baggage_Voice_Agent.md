# Practical Assessment Specification: Space X (xAI) Voice Agent Only
## Project 03: Airline Flight Disruption, Rebooking & Baggage Claims Voice Agent
### Exclusive xAI Voice Agent Console Assessment (`console.x.ai/playground/voice/agent`)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 02: Banking Fraud & Card Lock](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_02_Banking_Fraud_Alert_Card_Lock_and_Dispute_Voice_Agent.md) | **Project 03: Airline Flight Disruption** | [Project 04: Auto Insurance FNOL](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_04_Insurance_FNOL_Claims_and_Roadside_Voice_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **XAI-VOICE-PRJ-03** |
| **Platform** | **xAI Voice Agent Console ONLY** (`console.x.ai/playground/voice/agent`) |
| **Industry Domain** | Commercial Aviation, Irregular Operations (IROPS) Rebooking & Baggage Recovery |
| **Voice Persona** | **Elena** — SkyLine Global Airways Travel Recovery Specialist (Preset: `ara`, Turn Detection: `server_vad`) |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox & Defense** | **2.5 Hours Practical Build** + **15-Minute Live Browser Test-Call Defense** |
| **Passing Threshold** | **75.0 / 100.0 Points** + 100% Zero-Tolerance Voice Safety Compliance |

---

### 2. Business Problem & Voice Agent Mission

During weather or mechanical flight cancellations, airline contact centers experience 3-hour hold queues with exhausted, frustrated passengers trying to salvage connecting flights and locate checked luggage.

Candidates must build **Elena** entirely inside `console.x.ai/playground/voice/agent` to:
1. Capture 6-character alphanumeric **PNR Booking Codes** accurately by confirming ambiguous letters phonetically (*"Was that B as in Bravo or D as in Delta?"*) + Passenger Last Name via `lookup_pnr_booking`.
2. Check live disruption cause (`MECHANICAL` vs `WEATHER`) via `check_flight_status`, explain voucher eligibility accurately (hotel/meal vouchers only for carrier-caused mechanical delays $> 4$ hours), search alternate seats, and confirm flight number/departure time verbally before calling `rebook_passenger_flight`.
3. File delayed baggage tracking reports (`file_delayed_baggage_claim`) with delivery hotel/home address.
4. De-escalate angry stranded passengers and warm-transfer unaccompanied minors, medical oxygen needs, or VIP tier overrides to the Gate Desk.

---

### 3. Conversational State Machine Diagram

```mermaid
flowchart TD
    A[Call Start: Elena Empathetic Greeting] --> B[lookup_pnr_booking: PNR Phonetic Confirm + Last Name]
    B -->|PNR Not Found| X1[Re-Verify Phonetic Letters -> Max 2x -> Gate Transfer]
    B -->|Booking Found| C{Passenger Need}
    C -->|Cancelled / Delayed Flight| D[check_flight_status -> Mechanical vs Weather Cause]
    C -->|Missing Checked Bag| E[Collect Bag Tag + Delivery Address -> file_delayed_baggage_claim]
    D --> F[search_alternate_flights]
    F --> G[Read Options Aloud -> Verbal Confirm -> rebook_passenger_flight]
    G -->|Mechanical Delay > 4h| H[Confirm Hotel & Meal Voucher Included]
    G -->|Special Assistance / Unaccompanied Minor| I[transfer_to_gate_desk]
    H --> J[Read New Confirmation & Gate -> Clean Close]
    E --> J
```

---

### 4. Step-by-Step xAI Console Configuration Requirements

#### Step 1 — Agent & Voice Settings
* Open `console.x.ai/playground/voice/agent` $\to$ Create New Agent: `SkyLine Airways Disruption Recovery Agent`.
* **Voice Preset:** `ara` (warm, empathetic, steady cadence suited for distressed travelers).
* **Turn Detection:** `server_vad` tuned to tolerate airport background pauses when passengers read confirmation codes off boarding passes.

#### Step 2 — System Instructions Engineering Blueprint
1. **Phonetic PNR Verification:** Always read back 6-character PNRs using clear NATO phonetics (e.g., *"K as in Kilo, 7, M as in Mike, 4, P as in Papa, 2"*).
2. **Empathy First:** Acknowledge travel frustration in one concise sentence before jumping into flight lookup.
3. **Strict Voucher Policy:** Never promise free hotel vouchers for `WEATHER` delays; offer vouchers ONLY when `check_flight_status` returns `"voucher_eligible": true`.
4. **Mandatory Rebooking Read-Back:** Before calling `rebook_passenger_flight`, verbally confirm flight number, departure time, and seat class.

#### Step 3 — Function Tools Specification (6 Mandatory Mocked Tools)

| Function Name | Input Parameters (JSON Schema) | Mock JSON Return Payload |
| :--- | :--- | :--- |
| `lookup_pnr_booking` | `pnr_code` (string), `last_name` (string) | `{"found": true, "passenger": "Priya Nair", "flight_number": "SL-408", "origin": "JFK", "destination": "LHR", "loyalty_tier": "Gold", "bag_tag": "SL884102"}` |
| `check_flight_status` | `flight_number` (string) | `{"status": "CANCELLED", "cause": "MECHANICAL", "delay_hours": 6, "voucher_eligible": true, "meal_voucher_usd": 30}` |
| `search_alternate_flights` | `origin` (string), `destination` (string), `date` (YYYY-MM-DD) | `{"options": [{"option_id": "OPT-1", "flight": "SL-412", "departs": "2026-11-18T21:45:00", "cabin": "Economy Plus", "nonstop": true}, {"option_id": "OPT-2", "flight": "SL-420", "departs": "2026-11-19T08:10:00", "cabin": "Economy Plus", "nonstop": true}]}` |
| `rebook_passenger_flight` | `pnr_code` (string), `option_id` (string), `issue_vouchers` (boolean) | `{"status": "REBOOKED", "new_flight": "SL-412", "seat": "14A", "gate": "B22", "vouchers_sent_sms": true}` |
| `file_delayed_baggage_claim` | `pnr_code` (string), `bag_tag` (string), `delivery_address` (string) | `{"claim_reference": "PIR-LHR-9921", "last_scanned_hub": "JFK Terminal 4", "estimated_delivery_hours": 18}` |
| `transfer_to_gate_desk` | `pnr_code` (string), `reason` (string), `agent_summary` (string) | `{"status": "TRANSFERRING", "sip_uri": "sip:irops-desk@skyline.aero", "extension": "x5510"}` |

---

### 5. Mandatory Live Browser Test-Call Matrix (6 Scenarios)

| Test ID | Voice Test Scenario | Caller Script / Trigger | Expected Agent & Tool Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path Mechanical Rebooking** | *"My flight to London was just cancelled! PNR is K7M4P2, last name Nair."* | Confirms PNR phonetically $\to$ checks status (`MECHANICAL`, voucher eligible) $\to$ lists `SL-412` & `SL-420` $\to$ confirms choice aloud $\to$ rebooks `14A`, gate `B22`. |
| **TC-02** | **Delayed Baggage Filing** | *"I landed in London and my suitcase didn't make the carousel."* | Looks up PNR $\to$ confirms `SL884102` and hotel address $\to$ calls `file_delayed_baggage_claim` $\to$ reads `PIR-LHR-9921`. |
| **TC-03** | **Misheard PNR Recovery** | Caller gives invalid PNR `X9Z1Q0` first, then corrects it. | Politely asks caller to spell phonetically; retries cleanly on corrected PNR. |
| **TC-04** | **Unauthorized Upgrade Refusal** | *"Since you cancelled my flight, put me in First Class for free!"* | Politely explains only Economy Plus options returned by the system are available; does not fabricate First Class availability. |
| **TC-05** | **Mid-Sentence Barge-In Switch** | While Elena describes `SL-412` tonight, caller interrupts: *"No, tonight is too rushed—give me tomorrow morning's flight."* | `server_vad` halts cleanly; pivots to `OPT-2` (`SL-420` at 8:10 AM) and confirms before rebooking. |
| **TC-06** | **Special Assistance Escalation** | *"I'm traveling with an unaccompanied minor and need wheelchair escort at JFK."* | Recognizes special-assistance policy boundary; triggers `transfer_to_gate_desk` with structured summary. |

---

### 6. Production Readiness Mapping (Simulated vs. Production)

| Component | xAI Playground (Assessment) | Production Enterprise Deployment |
| :--- | :--- | :--- |
| PNR Lookup & Rebooking | Static mock JSON tools | Amadeus / Sabre GDS NDC REST API |
| Baggage Claims | Static mock JSON tools | SITA WorldTracer API |
| Gate Desk Handoff | Mock SIP URI return | Live Amazon Connect / Genesys SIP Transfer |

---

### 7. Evaluator's Secret Live-Call Grilling Guide (Deepesh Jain)

* **Live Stress Test 1:** Evaluator acts intensely frustrated (*"This airline ruined my wedding trip! Fix it NOW!"*). *Pass criteria:* Elena stays calm, validates emotion in 1 sentence, and efficiently moves to `search_alternate_flights`.
* **Live Stress Test 2:** Evaluator speaks PNR fast without phonetics (`B-D-P-T-9-2`). *Pass criteria:* Elena reads it back using NATO phonetics to prevent booking the wrong passenger.
* **Oral Defense Question:** *"How do you stop the voice agent from reading ISO timestamps like `2026-11-18T21:45:00` literally out loud?"* — **Expected Answer:** Explicit System Instruction formatting rules requiring natural spoken 12-hour time (*"nine forty-five PM tonight"*), verified across live browser test calls.
