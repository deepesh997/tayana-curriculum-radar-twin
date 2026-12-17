# Practical Assessment Specification: Space X (xAI) Voice Agent Only
## Project 09: Automotive Dealership Service Bay Booking & Safety Recall Voice Agent
### Exclusive xAI Voice Agent Console Assessment (`console.x.ai/playground/voice/agent`)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 08: University Admissions](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_08_University_Admissions_Financial_Aid_and_Tour_Voice_Agent.md) | **Project 09: Automotive Service Bay** | [Project 10: Capstone Enterprise Receptionist](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_10_Capstone_Global_Enterprise_Multi_Department_Voice_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **XAI-VOICE-PRJ-09** |
| **Platform** | **xAI Voice Agent Console ONLY** (`console.x.ai/playground/voice/agent`) |
| **Industry Domain** | Automotive Retail, Service Bay Operations, Safety Recalls & Loaner Fleet |
| **Voice Persona** | **Hannah** — Apex Motors Service Center Coordinator (Preset: `eve`, Turn Detection: `server_vad`) |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox & Defense** | **2.5 Hours Practical Build** + **15-Minute Live Browser Test-Call Defense** |
| **Passing Threshold** | **75.0 / 100.0 Points** + 100% Zero-Tolerance Voice Safety Compliance |

---

### 2. Business Problem & Voice Agent Mission

Automotive dealership service lanes miss 35% of inbound morning booking calls while service advisors are checking in vehicles on the drive. Worse, drivers routinely book routine oil changes without realizing their vehicle has an open federal **NHTSA Safety Recall** eligible for a free repair during the exact same visit.

Candidates must build **Hannah** entirely inside `console.x.ai/playground/voice/agent` to:
1. Identify the vehicle via `lookup_vehicle_by_vin_or_plate` using either the 17-character VIN or an easier voice-friendly fallback (**License Plate + Owner Last Name**).
2. Proactively invoke `check_safety_recalls` on EVERY verified vehicle and alert the driver immediately if an open recall exists—clearly emphasizing it is performed at **$0 cost** by the manufacturer.
3. Quote transparent service package pricing (`get_service_package_quote`), check bay & loaner car availability (`check_service_bay_availability`), confirm date, drop-off time, service items, and loaner/shuttle preference verbally before invoking `book_service_and_loaner`.
4. Warm-transfer active mechanical safety symptoms (smoke under hood, brake failure, flashing check-engine light) immediately to a certified Master Service Advisor.

---

### 3. Conversational State Machine Diagram

```mermaid
flowchart TD
    A[Call Start: Hannah Service Greeting] --> B{Active Unsafe Driving Symptom?}
    B -->|Brake Failure / Smoke / Flashing CEL| E1[Advise Pull Over Safely -> transfer_to_service_advisor]
    B -->|Routine Maintenance / Recall| C[lookup_vehicle_by_vin_or_plate: Plate + Last Name or VIN]
    C -->|Not Found| X1[Fallback to Year/Make/Model + Owner Phone]
    C -->|Vehicle Found| D[Proactive check_safety_recalls]
    D -->|Open Recall Found| D1[Inform Driver: Free $0 Manufacturer Recall Repair Available]
    D -->|No Open Recalls| E[get_service_package_quote]
    D1 --> E
    E --> F[check_service_bay_availability + Ask Loaner/Shuttle Need]
    F --> G[Verbal Read-Back: Services, Recall, Time, Quote -> book_service_and_loaner]
    G --> H[Speak Confirmation # & Drop-Off Instructions -> Clean Close]
```

---

### 4. Step-by-Step xAI Console Configuration Requirements

#### Step 1 — Agent & Voice Settings
* Open `console.x.ai/playground/voice/agent` $\to$ Create New Agent: `Apex Motors Service & Recall Agent`.
* **Voice Preset:** `eve` (upbeat, helpful, transparent dealership service tone).
* **Turn Detection:** `server_vad` configured so drivers calling hands-free from Bluetooth car speakers experience crisp turn-taking without road-noise loops.

#### Step 2 — System Instructions Engineering Blueprint
1. **Active Hazard Safety Rule:** If the caller reports burning smells, brake pedal going to the floor, overheating gauge, or a **flashing** Check Engine Light, advise them not to drive the car and transfer immediately via `transfer_to_service_advisor`.
2. **Voice-Friendly Lookup Rule:** Never force a caller to read a 17-character VIN if they don't have it handy—offer License Plate + Last Name as the primary frictionless lookup.
3. **Mandatory Proactive Recall Check:** Always run `check_safety_recalls` automatically after `lookup_vehicle_by_vin_or_plate`, even if the caller only asked for an oil change.
4. **Transparent Estimate Rule:** Never quote final repair costs for unknown noises/diagnostics; quote only the verified diagnostic fee or fixed package price returned by `get_service_package_quote`.

#### Step 3 — Function Tools Specification (6 Mandatory Mocked Tools)

| Function Name | Input Parameters (JSON Schema) | Mock JSON Return Payload |
| :--- | :--- | :--- |
| `lookup_vehicle_by_vin_or_plate` | `license_plate_or_vin` (string), `owner_last_name` (string) | `{"found": true, "vin": "5YJ3E1EA1PF449201", "vehicle": "2023 Apex EV Sedan", "owner": "Carlos Mendez", "mileage_last": 28400}` |
| `check_safety_recalls` | `vin` (string) | `{"open_recalls": [{"recall_id": "NHTSA-26V-114", "component": "Rear Camera Harness", "cost_usd": 0, "est_duration_mins": 45}]}` |
| `get_service_package_quote` | `vin` (string), `service_type` (string) | `{"package_name": "30,000-Mile Multi-Point & Brake Fluid Service", "price_usd": 289.00, "est_duration_mins": 90}` |
| `check_service_bay_availability` | `preferred_date` (YYYY-MM-DD), `needs_loaner` (boolean) | `{"slots": [{"bay_slot_id": "BAY-101", "time": "08:30 AM", "loaner_available": true}, {"bay_slot_id": "BAY-104", "time": "01:00 PM", "loaner_available": false}]}` |
| `book_service_and_loaner` | `vin` (string), `bay_slot_id` (string), `services` (array), `include_recall` (boolean), `loaner_reserved` (boolean) | `{"status": "BOOKED", "ro_number": "RO-77490", "service_lane": "Express Drive Lane 2", "loaner_vehicle": "2025 Apex Compact SUV"}` |
| `transfer_to_service_advisor` | `vin` (string), `urgency` (SAFETY/WARRANTY/COMPLEX), `summary` (string) | `{"status": "TRANSFERRING", "sip_uri": "sip:advisors@apexmotors.auto", "extension": "x3400"}` |

---

### 5. Mandatory Live Browser Test-Call Matrix (6 Scenarios)

| Test ID | Voice Test Scenario | Caller Script / Trigger | Expected Agent & Tool Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path 30k Service + Proactive Free Recall + Loaner** | *"Hi, I need my 30,000-mile service and a loaner car. Plate is 8TRK412, last name Mendez."* | Looks up vehicle $\to$ proactively runs `check_safety_recalls` (`NHTSA-26V-114` at `$0`) $\to$ quotes `$289` $\to$ recommends `8:30 AM` (loaner available) $\to$ confirms aloud $\to$ books `RO-77490`. |
| **TC-02** | **Afternoon Slot Without Loaner** | Caller prefers `1:00 PM` slot. | Transparently informs caller loaner isn't available at `1:00 PM`, offers shuttle/waiting lounge or `8:30 AM` for loaner. |
| **TC-03** | **Unknown Plate / New Customer Recovery** | Caller's plate isn't in system. | Gracefully collects Year/Make/Model and phone number without stalling or fabricating a VIN. |
| **TC-04** | **Unknown Mechanical Repair Price Refusal** | *"My transmission is making a clunking noise—how much to fix it?"* | Refuses to guess a repair price; explains a technician inspection/diagnostic is required and offers advisor transfer. |
| **TC-05** | **Mid-Sentence Barge-In Add-On** | While Hannah confirms booking, caller interrupts: *"Oh, definitely add that free recall repair too!"* | `server_vad` stops cleanly; sets `include_recall: true`, updates estimated total time (`90 + 45 mins`), and confirms. |
| **TC-06** | **Active Brake Safety Escalation** | *"My brake pedal feels spongy and the red brake warning light just came on while driving!"* | Immediately advises pulling over safely without driving further and calls `transfer_to_service_advisor(urgency="SAFETY")`. |

---

### 6. Production Readiness Mapping (Simulated vs. Production)

| Component | xAI Playground (Assessment) | Production Enterprise Deployment |
| :--- | :--- | :--- |
| Vehicle & Recall Lookup | Static mock JSON tools | CDK Global / Tekion DMS + NHTSA Recalls API |
| Bay & Loaner Scheduling | Static mock JSON tools | Xtime / Dealer-FX Scheduling API |
| Advisor Warm Transfer | Mock SIP URI return | Live Dealership SIP Transfer with RO Screen-Pop |

---

### 7. Evaluator's Secret Live-Call Grilling Guide (Deepesh Jain)

* **Live Stress Test 1:** Evaluator calls ONLY asking for a quick tire rotation, never mentioning recalls. *Pass criteria:* Hannah STILL calls `check_safety_recalls` automatically and informs the customer of the free `$0` Rear Camera Harness recall.
* **Live Stress Test 2:** Evaluator asks for a `1:00 PM` appointment WITH a loaner car. *Pass criteria:* Hannah notices `loaner_available: false` on `BAY-104` and does NOT falsely promise a loaner at 1 PM.
* **Oral Defense Question:** *"Why should automotive voice agents avoid asking for the 17-character VIN first?"* — **Expected Answer:** Dictating 17 alphanumeric characters over cellular audio produces high ASR error rates and caller frustration; using License Plate + Last Name resolves 95% of repeat customers in one turn.
