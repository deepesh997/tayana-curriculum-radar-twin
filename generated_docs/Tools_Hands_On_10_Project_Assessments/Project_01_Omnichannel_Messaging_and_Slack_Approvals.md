# 🧪 Tools Hands-On Assessment — Project 1: Omnichannel Social & Messaging Hub with Slack Approval Gates
## Project Code: `THO-PROJ-01` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 1: Omnichannel Social & Messaging Hub with Slack Approval Gates** |
| **Project Code** | **`THO-PROJ-01`** |
| **Organization** | **OmniReach Customer & Revenue Ops** |
| **Tools & Stack** | **Unipile (LinkedIn, WhatsApp, Instagram, Messenger) + Slack + n8n** |
| **Course Topics Covered** | Topic 1 (Unipile), Topic 2 (Slack) |
| **Expected Timebox** | **2.5 – 3 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**OmniReach Customer & Revenue Ops** requires a production-grade automation pipeline integrating **Unipile (LinkedIn, WhatsApp, Instagram, Messenger) + Slack + n8n**.

**Key Operational Failures You Must Solve:**
* Support & SDR teams switch between 4 separate tabs (LinkedIn, WhatsApp, Instagram, Messenger), missing 28% of VIP inquiries.
* Unreviewed AI/auto-replies previously sent incorrect pricing quotes to enterprise prospects.
* Failed API dispatches (`401` expired DSN session or `500` upstream errors) failed silently with zero ops visibility.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    UNI_IN["Unipile Inbound Webhook<br>(LI / WA / IG / Messenger)"] --> NORM["n8n Edit Fields<br>Normalize Channel Schema"]
    NORM --> VIP{"VIP / High-Intent?"}
    VIP -- "Yes" --> SLK["Slack Block Kit<br>#vip-approvals (Approve/Reject)"]
    SLK --> WAIT["n8n Wait / Callback"]
    WAIT -- "Approved" --> UNI_OUT["Unipile Send Message"]
    WAIT -- "Rejected" --> LOG_REJ["Log Rejection to Audit"]
    VIP -- "Standard" --> TRIAGE["Route to Standard Queue"]
    UNI_OUT -- "Error Branch" --> ERR["Slack #n8n-ops-alerts<br>+ Error Log"]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **Inbound Webhook Normalization** | Receive Unipile `message_received` webhooks and map `provider`, `chat_id`, `sender_name`, `text`, and `timestamp` using n8n expressions (`{{ $json.body... }}`). | High |
| **REQ-02** | **4-Channel Support** | Handle payloads identically across `LINKEDIN`, `WHATSAPP`, `INSTAGRAM`, and `MESSENGER` without duplicating downstream nodes. | High |
| **REQ-03** | **VIP Classification Gate** | Classify messages containing keywords (`enterprise`, `pricing`, `contract`, `urgent`) or matching VIP sender IDs for mandatory human approval. | High |
| **REQ-04** | **Slack Block Kit Approval** | Post an interactive Block Kit message to `#vip-approvals` showing channel badge, sender, original text, proposed reply, and `Approve` / `Reject` action buttons. | High |
| **REQ-05** | **Wait & Callback Correlation** | Use an n8n `Wait` node (or dedicated Slack Interaction Webhook) correlating `chat_id` + `execution_id` before dispatching. | High |
| **REQ-06** | **Outbound Unipile Dispatch** | Send approved replies via Unipile `POST /api/v1/chats/{chat_id}/messages` using encrypted Credentials (`X-API-KEY` + DSN). | High |
| **REQ-07** | **Per-Node Error Branching** | Enable `Continue Using Error Output` on the Unipile Send node; route `4xx/5xx` failures to `#n8n-ops-alerts` with error code and payload. | High |
| **REQ-08** | **Credential Security** | Zero plaintext Unipile API keys, DSN URLs, or Slack Bot tokens in workflow JSON. | Critical |

---

### 5. Technical Contract: Normalized Payload & Slack Block Kit Contract
```json
{
  "normalized_message": {
    "event_id": "msg_99481a",
    "channel": "WHATSAPP",
    "account_id": "acc_wa_01",
    "chat_id": "chat_77210",
    "sender": "Maya Lin",
    "is_vip": true,
    "text": "Need enterprise pricing for 250 seats by Friday.",
    "proposed_reply": "Hi Maya, I have routed your 250-seat enterprise quote to our Solutions Lead."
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
| **T1-01** | **WhatsApp Happy Path** | Send WhatsApp VIP webhook | Posts Block Kit to `#vip-approvals`; clicking Approve triggers Unipile send (`200 OK`). | Functional | [ ] |
| **T1-02** | **LinkedIn Rejection** | Send LinkedIn VIP webhook & click Reject | Marks rejected; Unipile Send node is NOT executed. | Control | [ ] |
| **T1-03** | **Instagram Standard Route** | Send non-VIP Instagram DM | Routes to standard queue without blocking `#vip-approvals`. | Routing | [ ] |
| **T1-04** | **Messenger Normalization** | Send Messenger payload with missing sender_name | Uses expression fallback `'Unknown User'`; workflow does not crash. | Edge | [ ] |
| **T1-05** | **Expired Unipile DSN (401)** | Simulate `401` on Unipile Send | Error branch fires alert to `#n8n-ops-alerts` with `chat_id` and status `401`. | Error Handling | [ ] |
| **T1-06** | **Malformed Webhook Body** | POST `{}` missing `chat_id` | Returns HTTP `400 Bad Request` via Respond to Webhook; stops execution. | Validation | [ ] |
| **T1-07** | **Duplicate Slack Click** | Click Approve button twice rapidly | Idempotency check prevents sending the Unipile message twice. | Idempotency | [ ] |
| **T1-08** | **Credential & Secret Audit** | Inspect exported `.json` workflow | Zero hardcoded `xoxb-` Slack tokens or Unipile keys in text fields. | Zero-Tolerance | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T1-01` through `T1-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
