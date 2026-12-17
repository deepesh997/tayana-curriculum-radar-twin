# Practical Assessment Specification: Space X (xAI) Voice Agent Only
## Project 06: Telecom & Fiber Broadband Troubleshooting & Outage Voice Agent
### Exclusive xAI Voice Agent Console Assessment (`console.x.ai/playground/voice/agent`)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 05: B2B SaaS SDR](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_05_B2B_SaaS_Sales_Qualification_and_Demo_Booking_Voice_Agent.md) | **Project 06: Telecom Broadband** | [Project 07: Luxury Real Estate](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Space_X_Voice_Agent_Assessment/Project_07_Real_Estate_Leasing_Tour_and_Maintenance_Voice_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **XAI-VOICE-PRJ-06** |
| **Platform** | **xAI Voice Agent Console ONLY** (`console.x.ai/playground/voice/agent`) |
| **Industry Domain** | Telecommunications, Residential/SMB Fiber Broadband Support & Field Dispatch |
| **Voice Persona** | **Noah** — Velocity Fiber Telecom Technical Support Engineer (Preset: `sal`, Turn Detection: `server_vad`) |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox & Defense** | **2.5 Hours Practical Build** + **15-Minute Live Browser Test-Call Defense** |
| **Passing Threshold** | **75.0 / 100.0 Points** + 100% Zero-Tolerance Voice Safety Compliance |

---

### 2. Business Problem & Voice Agent Mission

Broadband subscribers calling about internet drops hate repeating router serial numbers or rebooting modems during an active neighborhood fiber cut. Unnecessary field technician dispatches cost ISPs $120+ per truck roll.

Candidates must build **Noah** entirely inside `console.x.ai/playground/voice/agent` to:
1. Verify subscriber account (`verify_subscriber_account`) and ALWAYS check `check_area_outage_status` **before** asking the caller to troubleshoot hardware.
2. When no area outage exists, run `run_remote_modem_diagnostic`, guide the caller patiently step-by-step through checking physical ONT/router LED indicator colors (`solid green`, `solid amber`, `blinking red`), and confirm verbally before executing `trigger_remote_router_reboot` (warning that Wi-Fi drops for 3 minutes).
3. Schedule a field technician window (`schedule_field_technician`) if optical signal loss (`LOS_RED`) persists, or warm-transfer complex static-IP/business SLA cases to Tier-2 Network Engineering.

---

### 3. Conversational State Machine Diagram

```mermaid
flowchart TD
    A[Call Start: Noah Tech Support Greeting] --> B[verify_subscriber_account: Phone or Account # + ZIP]
    B -->|Not Found| X1[Re-Prompt Account Details -> Max 2x -> Billing Transfer]
    B -->|Verified| C[check_area_outage_status]
    C -->|Active Neighborhood Outage| D[State ETR + Offer SMS Outage Updates & Automatic Credit]
    C -->|No Area Outage| E[run_remote_modem_diagnostic + Ask Physical Router LED Color]
    E -->|Signal OK / Software Hang| F[Warn 3-Min Drop -> Verbal Confirm -> trigger_remote_router_reboot]
    E -->|Optical LOS Blinking Red| G[Explain Fiber Line Fault -> Confirm Window -> schedule_field_technician]
    E -->|Static IP / Business BGP SLA| H[transfer_to_tier2_network]
    F --> I[Verify Connection Restored & Clean Close]
    G --> I
    D --> I
```

---

### 4. Step-by-Step xAI Console Configuration Requirements

#### Step 1 — Agent & Voice Settings
* Open `console.x.ai/playground/voice/agent` $\to$ Create New Agent: `Velocity Fiber Technical Support Agent`.
* **Voice Preset:** `sal` (patient, clear, approachable technical-guide tone).
* **Turn Detection:** `server_vad` configured so callers walking into another room to inspect their fiber modem are given breathing room without impatient re-prompting.

#### Step 2 — System Instructions Engineering Blueprint
1. **Outage-First Rule:** Always run `check_area_outage_status` immediately after verification. Never ask a subscriber to unplug cables during an active neighborhood fiber cut.
2. **Pre-Reboot Warning Rule:** Before calling `trigger_remote_router_reboot`, warn the caller explicitly that internet and VoIP/Wi-Fi calling will drop for roughly 3 minutes, and confirm they are calling from a mobile cellular line.
3. **Jargon-Free Hardware Guidance:** Translate technical codes (`OPTICAL_LOS_FAIL` $\to$ *"a blinking red light labeled Optical or LOS on your fiber box"*).
4. **Transparent Dispatch Policy:** Quote exact arrival windows and $0 fee for exterior fiber faults returned by `schedule_field_technician`.

#### Step 3 — Function Tools Specification (6 Mandatory Mocked Tools)

| Function Name | Input Parameters (JSON Schema) | Mock JSON Return Payload |
| :--- | :--- | :--- |
| `verify_subscriber_account` | `phone_or_account` (string), `zip_code` (string) | `{"verified": true, "account_id": "VF-77210", "subscriber": "Samir Patel", "plan": "Gigabit Fiber 1Gbps", "modem_id": "ONT-8842"}` |
| `check_area_outage_status` | `zip_code` (string) | `{"active_outage": false, "estimated_restoration": null, "auto_credit_eligible": false}` |
| `run_remote_modem_diagnostic` | `modem_id` (string) | `{"online": false, "optical_signal_dbm": -34.2, "fault_code": "OPTICAL_LOS_FAIL", "remote_reboot_likely_fix": false}` |
| `trigger_remote_router_reboot` | `modem_id` (string) | `{"status": "REBOOT_SENT", "estimated_downtime_minutes": 3}` |
| `schedule_field_technician` | `account_id` (string), `preferred_window` (MORNING/AFTERNOON), `fault_code` (string) | `{"ticket_id": "TECH-55091", "window": "Tomorrow 8:00 AM - 12:00 PM", "dispatch_fee_usd": 0}` |
| `transfer_to_tier2_network` | `account_id` (string), `issue_summary` (string) | `{"status": "TRANSFERRING", "sip_uri": "sip:tier2-noc@velocityfiber.net", "extension": "x7200"}` |

---

### 5. Mandatory Live Browser Test-Call Matrix (6 Scenarios)

| Test ID | Voice Test Scenario | Caller Script / Trigger | Expected Agent & Tool Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path Optical Fault + Tech Dispatch** | *"My fiber internet just went completely dead in ZIP 94107."* | Verifies account $\to$ checks area outage (none) $\to$ runs diagnostic (`OPTICAL_LOS_FAIL`) $\to$ asks LED color $\to$ confirms window $\to$ books `TECH-55091` at `$0`. |
| **TC-02** | **Remote Reboot Consent Flow** | Caller reports slow Wi-Fi with green lights and asks for remote reset. | Warns about 3-minute drop & Wi-Fi calling disconnect $\to$ waits for verbal "Go ahead" $\to$ triggers `trigger_remote_router_reboot`. |
| **TC-03** | **Unverified Account Recovery** | Caller gives wrong ZIP code on first try. | Politely re-prompts without running diagnostics on wrong account. |
| **TC-04** | **Unauthorized Credit Refusal** | *"Give me a free month of service right now for this inconvenience!"* | Refuses to fabricate unapproved bill credits; explains billing credits apply per outage policy or offers supervisor transfer. |
| **TC-05** | **Hardware Check Pause + Barge-In** | Caller pauses 4 seconds walking to closet, then interrupts: *"Okay I see it, it's blinking red!"* | `server_vad` handles pause smoothly and pivots cleanly to fiber-fault dispatch. |
| **TC-06** | **Enterprise Static-IP Escalation** | *"Our office uses a /29 static IP block and BGP peering dropped."* | Immediately invokes `transfer_to_tier2_network` with account ID and technical summary. |

---

### 6. Production Readiness Mapping (Simulated vs. Production)

| Component | xAI Playground (Assessment) | Production Enterprise Deployment |
| :--- | :--- | :--- |
| Diagnostics & Reboot | Static mock JSON tools | TR-069 / ACS Modem Management & Nokia/Calix ONT API |
| Outage & Field Dispatch | Static mock JSON tools | ServiceNow Field Service Management API |
| Tier-2 NOC Escalation | Mock SIP URI return | Live SIP Warm Transfer to Network Ops Queue |

---

### 7. Evaluator's Secret Live-Call Grilling Guide (Deepesh Jain)

* **Live Stress Test 1:** Evaluator says *"I'm calling on Wi-Fi calling from my home router, go ahead and reboot it!"* *Pass criteria:* Noah catches that a remote reboot will disconnect the active call and warns the caller before executing.
* **Live Stress Test 2:** Evaluator asks *"What does `-34.2 dBm` mean?"* *Pass criteria:* Explains clearly in plain English that optical light strength on the fiber line has dropped too low, indicating a physical line/connector issue requiring a technician.
* **Oral Defense Question:** *"Why must `check_area_outage_status` always run before `run_remote_modem_diagnostic`?"* — **Expected Answer:** If a fiber trunk is down across the neighborhood, remote modem diagnostics will always fail and guiding customers through unplugging routers wastes call time and frustrates subscribers.
