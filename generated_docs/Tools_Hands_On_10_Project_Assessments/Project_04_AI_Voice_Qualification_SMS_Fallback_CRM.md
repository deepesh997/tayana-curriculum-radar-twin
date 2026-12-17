# 🧪 Tools Hands-On Assessment — Project 4: AI Voice Qualification, Twilio SMS Fallback & HubSpot Deal Sync
## Project Code: `THO-PROJ-04` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 4: AI Voice Qualification, Twilio SMS Fallback & HubSpot Deal Sync** |
| **Project Code** | **`THO-PROJ-04`** |
| **Organization** | **RevVelocity Inbound Sales** |
| **Tools & Stack** | **Bolna.ai + Twilio + HubSpot + n8n** |
| **Course Topics Covered** | Topic 12 (Bolna.ai), Topic 3 (Twilio), Topic 7 (HubSpot) |
| **Expected Timebox** | **3 – 3.5 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**RevVelocity Inbound Sales** requires a production-grade automation pipeline integrating **Bolna.ai + Twilio + HubSpot + n8n**.

**Key Operational Failures You Must Solve:**
* Speed-to-lead averages 4 hours; 60% of inbound demo leads go cold before a rep calls.
* When automated voice calls hit voicemail or busy signals, leads receive zero follow-up.
* Sending SMS to prospects who previously replied `STOP` violates TCPA compliance.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    LEAD["Inbound Demo Webhook"] --> HUB_UP["HubSpot Upsert<br>Contact + Deal"]
    HUB_UP --> DNC{"Opt-Out / STOP?"}
    DNC -- "Yes" --> BLOCK["Block Call & SMS"]
    DNC -- "No" --> BOLNA["Bolna.ai Outbound Call"]
    BOLNA -- "Webhook: Qualified" --> HUB_WIN["HubSpot: Meeting Qualified<br>+ Transcript Note"]
    BOLNA -- "Webhook: No-Answer/Busy" --> WAIT["Wait 2 Min"] --> TWI["Twilio SMS Fallback"]
    TWI_IN["Twilio Inbound 'STOP'"] --> SET_DNC["Mark do_not_contact=true"]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **Idempotent HubSpot Upsert** | Upsert Contact by `email` and associate a Deal in **HubSpot** (`Demo Requested`) without creating duplicate contacts. | High |
| **REQ-02** | **Pre-Call Opt-Out Check** | Verify `do_not_contact != true` before initiating any Bolna.ai call or Twilio SMS. | Critical |
| **REQ-03** | **Bolna.ai Outbound Trigger** | Trigger **Bolna.ai** voice agent via API passing `recipient_phone_number` and dynamic `user_data` (`first_name`, `company`, `use_case`). | High |
| **REQ-04** | **Post-Call Webhook Router** | Parse Bolna.ai `call_completed` webhook: extract `call_status`, `qualified` boolean, and `summary`. | High |
| **REQ-05** | **Deal Stage Automation** | If `qualified == true`, update HubSpot Deal stage to `Meeting Qualified` and attach call summary as a Contact/Deal Note. | High |
| **REQ-06** | **Twilio SMS Fallback** | If `call_status` is `no-answer` or `busy`, wait 2 minutes (`Wait` node) and send a **Twilio** SMS booking link. | High |
| **REQ-07** | **Inbound `STOP` Compliance** | Handle Twilio inbound SMS webhook: if body matches `STOP` / `UNSUBSCRIBE`, update Contact `do_not_contact = true` in HubSpot/DB. | Critical |
| **REQ-08** | **Credential Security** | Store Bolna.ai Bearer token, Twilio Account SID/Auth Token, and HubSpot OAuth/Private App token in n8n Credentials. | Critical |

---

### 5. Technical Contract: Bolna.ai Call Trigger & Post-Call Webhook Payload
```json
{
  "agent_id": "bolna_qual_v2",
  "recipient_phone_number": "+14155550192",
  "user_data": {
    "first_name": "Alex",
    "company": "FinEdge",
    "inquiry": "Enterprise Plan"
  }
}
```

---

### 6. Mandatory n8n & Security Governance Gates
1. **Zero Hardcoded Secrets:** All API keys, OAuth tokens, DB passwords, and session cookies must be stored in n8n's encrypted **Credentials** store (or `.env` on DigitalOcean).
2. **Error Branching (`Continue Using Error Output`):** Every external HTTP/API node must route `4xx/5xx` failures to a dead-letter log or Slack alert—never silent crashes.
3. **Expressions First:** Prefer n8n expressions (`{{ }} `) and `Edit Fields` over unnecessary `Code` nodes; reserve `Code` for multi-source deduplication or complex transforms.
4. **Pre-Publish Validation:** Verify every connection and node configuration (`validate_workflow`) before final submission.

---

### 7. 8-Scenario QA, Edge-Case & Adversarial Test Matrix

| Test ID | Scenario | Input / Trigger | Expected System Behavior & Pass Criteria | Gate | Pass/Fail |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **T4-01** | **Qualified Call -> HubSpot** | Bolna webhook `status=completed, qualified=true` | Deal moves to `Meeting Qualified`; transcript note attached. | Functional | [ ] |
| **T4-02** | **No-Answer -> Twilio SMS** | Bolna webhook `status=no-answer` | Waits 2 min, then sends Twilio SMS follow-up. | Fallback | [ ] |
| **T4-03** | **Twilio STOP Opt-Out** | Inbound Twilio SMS body `STOP` | Sets `do_not_contact=true`; future leads with same phone are blocked. | Zero-Tolerance | [ ] |
| **T4-04** | **Duplicate Email Replay** | Submit same lead email twice | Updates existing HubSpot Contact; zero duplicate Contacts. | Idempotency | [ ] |
| **T4-05** | **Invalid E.164 Phone** | Submit phone `'123-abc'` | Validation rejects with HTTP `400` before calling Bolna.ai. | Validation | [ ] |
| **T4-06** | **Twilio 400/500 Error** | Simulate invalid Twilio `To` number | Error branch logs failure to ops alert without crashing. | Error Handling | [ ] |
| **T4-07** | **Busy Signal Handling** | Bolna webhook `status=busy` | Routes identically to SMS fallback path. | Edge | [ ] |
| **T4-08** | **Credential Audit** | Inspect exported JSON | Zero plaintext Twilio Auth Tokens or Bolna keys. | Zero-Tolerance | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T4-01` through `T4-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
