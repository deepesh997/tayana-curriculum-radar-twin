# 🧪 Tools Hands-On Assessment — Project 3: Automated B2B LinkedIn Prospecting, Enrichment & Safe Outreach
## Project Code: `THO-PROJ-03` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 3: Automated B2B LinkedIn Prospecting, Enrichment & Safe Outreach** |
| **Project Code** | **`THO-PROJ-03`** |
| **Organization** | **TalentBridge B2B Recruiting** |
| **Tools & Stack** | **Phantombuster + Scrupp + Apollo + n8n** |
| **Course Topics Covered** | Topic 10 (Phantombuster), Topic 15 (Scrupp), Topic 11 (Apollo) |
| **Expected Timebox** | **3 – 3.5 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**TalentBridge B2B Recruiting** requires a production-grade automation pipeline integrating **Phantombuster + Scrupp + Apollo + n8n**.

**Key Operational Failures You Must Solve:**
* Unthrottled LinkedIn automation triggers immediate session lockouts and 7-day invitation bans.
* Blank `#company#` or `#firstName#` fields produce embarrassing outreach messages like `'Hi , noticed you work at .'`
* Without Apollo work-email verification, multi-channel follow-ups bounce at 35%+.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    SRC["Scrupp / Phantombuster<br>Search Export ('HR Manager')"] --> SCRAPE["Phantombuster<br>Profile Scraper (<=80/day)"]
    SCRAPE --> APOLLO["Apollo /v1/people/match<br>Work Email Enrichment"]
    APOLLO --> DEDUPE{"Already Contacted<br>or Missing Fields?"}
    DEDUPE -- "Skip / Fallback" --> QUEUE["Log / Defer Queue"]
    DEDUPE -- "Clean & <=20/day" --> BOOST["Phantombuster Network Booster<br>POST /v1/agent/{id}/launch"]
    BOOST -- "Completion Webhook" --> LOG["Update Sheet / Ledger"]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **Search & Scrupp Ingestion** | Harvest LinkedIn `'HR Manager'` leads via **Scrupp** CSV/JSON feed and **Phantombuster Search Export**. | High |
| **REQ-02** | **Profile Scraping Cap** | Run **Phantombuster Profile Scraper** strictly capped at **<= 80 profiles per day**. | High |
| **REQ-03** | **Apollo Email Enrichment** | Enrich leads via **Apollo** (`/v1/people/match`) filtering for `email_status == 'verified'` and corporate domains. | High |
| **REQ-04** | **EJS Template & Fallback** | Render invite: `"Hi #firstName#, noticed you manage HR at #company#. Let's connect!"`. If `#company#` is empty, route to a safe fallback or skip. | High |
| **REQ-05** | **Invite Cap & Deduplication** | Enforce **<= 20 connection invites/day** and skip any `linkedin_url` already logged in the contacted store. | Critical |
| **REQ-06** | **REST Launch & Webhook** | Launch Booster via `POST https://api.phantombuster.com/v1/agent/{agentId}/launch` (`X-Phantombuster-Key`) and parse completion webhook. | High |
| **REQ-07** | **Expired `li_at` Recovery** | Detect expired LinkedIn session cookie errors in webhook/GET status and halt batch + alert ops. | High |
| **REQ-08** | **Cookie & Key Security** | Zero plaintext `li_at` cookies, `X-Phantombuster-Key`, or Apollo keys in exports/screenshots. | Critical |

---

### 5. Technical Contract: Phantombuster Launch Payload & EJS Guard
```json
{
  "id": "AGENT_ID_FROM_CREDENTIAL",
  "argument": {
    "numberOfAddsPerLaunch": 20,
    "message": "Hi #firstName#, noticed you manage HR at #company#. Let's connect!"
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
| **T3-01** | **Full Enrich -> Invite** | Valid `firstName` + `company` + Apollo match | Sends personalized invite and logs completion webhook. | Functional | [ ] |
| **T3-02** | **Missing `#company#` Guard** | Lead has `companyName: ''` | Fallback prevents `'at .'` broken text; skips or uses generic greeting. | Data Quality | [ ] |
| **T3-03** | **Daily 80/20 Cap Check** | Queue 35 invites in one run | Only 20 dispatched; remaining 15 deferred to next-day queue. | Safety Cap | [ ] |
| **T3-04** | **Duplicate URL Replay** | Re-submit already-invited LinkedIn URL | Deduplication skips lead; zero duplicate invite. | Idempotency | [ ] |
| **T3-05** | **Apollo No-Match Handling** | Profile returns `person: null` from Apollo | Logs `email_not_found` without crashing downstream nodes. | Edge | [ ] |
| **T3-06** | **Expired `li_at` Cookie** | Simulate cookie invalidation error | Halts batch immediately and triggers ops alert. | Error Handling | [ ] |
| **T3-07** | **HTTP 429 Backoff** | Simulate Apollo/Phantombuster 429 | Retries with exponential backoff. | Rate Limit | [ ] |
| **T3-08** | **Cookie & Key Audit** | Inspect workflow JSON + screenshots | Zero plaintext `li_at` or API keys exposed. | Zero-Tolerance | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T3-01` through `T3-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
