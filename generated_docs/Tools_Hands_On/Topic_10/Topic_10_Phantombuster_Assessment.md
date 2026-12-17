# 🧪 Practical Assessment: Tools Hands-On Course — Topic 10
## Project: Automated B2B LinkedIn Prospecting & Outreach Pipeline (`Phantombuster` + REST API + Webhooks)
### Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This practical assessment evaluates your mastery of **Tools Hands-On Topic 10 (Phantombuster Integration — LinkedIn Outreach Automation)**. You must configure, orchestrate, throttle, and verify a complete 3-Phantom prospecting pipeline triggered programmatically via REST API and finalized via completion webhooks—with strict account-safety and credential-security guardrails.

---

### 🗺️ Quick Document Navigation
* [1. Assessment Charter & Overview](#1-assessment-charter--overview)
* [2. Business Scenario & Architecture](#2-business-scenario--architecture)
* [3. Mandatory Technical & Safety Specifications](#3-mandatory-technical--safety-specifications)
* [4. Step-by-Step Practical Assessment Tasks](#4-step-by-step-practical-assessment-tasks)
* [5. 12-Scenario QA, Edge-Case & Safety Test Matrix](#5-12-scenario-qa-edge-case--safety-test-matrix)
* [6. Submission Deliverables & 100-Point Rubric](#6-submission-deliverables--100-point-rubric)

---

### 1. Assessment Charter & Overview

| Parameter | Specification |
| :--- | :--- |
| **Assessment Title** | Tools Hands-On Topic 10 — Phantombuster LinkedIn Automation |
| **Project Code** | **TOOLS-10-PB** |
| **Course Reference** | [Topic 10 Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/requirement_document.md) |
| **Core Stack** | **Phantombuster** (`Search Export`, `Profile Scraper`, `Network Booster`) + **n8n / REST API** + **Webhooks / Google Sheets** |
| **Lead Evaluator** | **Deepesh Jain** |
| **Expected Timebox** | **2 to 3 Hours (Live Lab)** or **2 Working Days (Take-Home)** |
| **Passing Score** | **75.0 / 100.0 Points** (100% pass on Credential Hygiene & Daily Safety Caps) |
| **Distinction Score** | **90.0 / 100.0 Points** |

---

### 2. Business Scenario & Architecture

**Organization:** TalentBridge B2B Recruiting  
**Operational Challenge:** Recruiters spend 3+ hours daily searching LinkedIn for `"HR Manager"` leads, copying profile URLs into spreadsheets, and manually sending connection invites. Manual outreach is unscalable, yet naive scraping scripts trigger immediate LinkedIn session bans and duplicate invites.

```mermaid
flowchart LR
    T["n8n / REST Trigger<br>POST /v1/agent/{id}/launch"] --> P1["Phantom 1:<br>LinkedIn Search Export<br>(Query: 'HR Manager')"]
    P1 --> P2["Phantom 2:<br>LinkedIn Profile Scraper<br>(Cap: <= 80 scrapes/day)"]
    P2 --> Dedupe["Deduplication & Fallback<br>(Handle missing #company#)"]
    Dedupe --> P3["Phantom 3:<br>LinkedIn Network Booster<br>(Cap: <= 20 invites/day)"]
    P3 -- "Completion Webhook" --> WH["n8n Webhook Receiver"]
    WH --> Sheet["Google Sheets / DB<br>Log Status + Result CSV/JSON URL"]
```

---

### 3. Mandatory Technical & Safety Specifications

1. **API Authentication (`TR-001`):**
   * All programmatic calls must authenticate via the custom header `X-Phantombuster-Key: <PHANTOMBUSTER_API_KEY>` stored in an encrypted **n8n Credential** (or `.env` secret)—**never** hardcoded in workflow JSON or scripts.
2. **Session Cookie Handling (`REQ-002`):**
   * Configure the `li_at` browser session cookie safely inside Phantombuster's agent settings. Never commit or screenshot your live `li_at` token in public repos or submission PDFs (mask it as `li_at=AQED...****`).
3. **Programmatic REST Execution (`TR-002`):**
   * Launch containers via `POST https://api.phantombuster.com/v1/agent/{agentId}/launch`.
   * Inspect/poll container status via `GET https://api.phantombuster.com/v1/agent/{agentId}`.
4. **EJS Personalization & Fallback (`REQ-005` / `TR-003`):**
   * Connection invite template must use exact Phantombuster EJS placeholders:
     `"Hi #firstName#, noticed you manage HR at #company#. Let's connect!"`
   * Implement a fallback check so profiles missing `#company#` do not send broken text like `"HR at ."`.
5. **Daily Safety Pacing & `429` Backoff (`REQ-008` / `REQ-009`):**
   * Enforce strict daily caps: **max 80 profile scrapes/day** and **max 20 connection invites/day**.
   * Implement retry with exponential backoff on HTTP `429` rate-limit responses.

---

### 4. Step-by-Step Practical Assessment Tasks

* **Task 1 — Configure the 3 Phantoms:** Set up *LinkedIn Search Export* (`"HR Manager"`), *LinkedIn Profile Scraper*, and *LinkedIn Network Booster* with daily caps (`80` / `20`) and masked `li_at` cookie.
* **Task 2 — Build Programmatic Launch & Webhook Receiver:** Create an n8n workflow (or REST client + webhook server) that triggers `POST .../launch`, handles `429` retries, and receives the Phantombuster completion webhook payload (`status`, `executionDuration`, `resultObject` JSON/CSV URL).
* **Task 3 — Parse, Deduplicate & Persist:** Parse the result JSON/CSV from the webhook URL, skip any profile already contacted, validate `#firstName#` & `#company#`, and log final outreach status to Google Sheets or PostgreSQL.

---

### 5. 12-Scenario QA, Edge-Case & Safety Test Matrix

| ID | Category | Test Scenario | Expected Behavior & Pass Criteria | Pass/Fail |
| :---: | :--- | :--- | :--- | :---: |
| **PB-01** | **Search Export** | Launch Search Export for `"HR Manager"` via `POST .../launch`. | Returns HTTP `200`, container ID, and extracts valid LinkedIn profile URLs. | [ ] |
| **PB-02** | **Profile Scraper** | Scrape 5 exported profile URLs. | Extracts `firstName`, `lastName`, `headline/bio`, and `companyName` cleanly. | [ ] |
| **PB-03** | **EJS Personalization** | Render invite for `firstName="Ananya"`, `company="FinTech Corp"`. | Outputs `"Hi Ananya, noticed you manage HR at FinTech Corp. Let's connect!"`. | [ ] |
| **PB-04** | **Missing `#company#`** | Profile has `firstName="Rohan"`, `company=""` (blank). | Fallback triggers (skips or uses safe alternate message); never sends `"HR at ."`. | [ ] |
| **PB-05** | **Webhook Parsing** | Phantombuster finishes container and posts completion webhook. | Receiver parses status + result JSON/CSV URL and updates Google Sheets/DB. | [ ] |
| **PB-06** | **Daily Scrape Cap** | Attempt to queue 120 profiles in a single day. | Enforces `<= 80` scrapes/day cap and queues/defers remaining 40 profiles. | [ ] |
| **PB-07** | **Daily Invite Cap** | Attempt to send 35 invites in one batch. | Enforces `<= 20` invites/day cap to protect LinkedIn account health. | [ ] |
| **PB-08** | **Duplicate Prevention** | Re-run pipeline with already-invited LinkedIn URL. | Deduplication check skips profile; zero duplicate invites sent. | [ ] |
| **PB-09** | **Expired `li_at` Cookie** | Simulate expired/invalid `li_at` session (`401`/`403` or cookie error). | Error branch halts pipeline gracefully and sends alert; no crash loop. | [ ] |
| **PB-10** | **`429` Rate Limit** | Simulate HTTP `429 Too Many Requests` from API. | Executes exponential backoff retry rather than failing silently. | [ ] |
| **PB-11** | **Security Checkpoint** | LinkedIn triggers email/phone verification challenge. | Agent pauses safely per Out-of-Scope rule; does not attempt to bypass checkpoint. | [ ] |
| **PB-12** | **Credential Audit** | Inspect exported n8n workflow JSON / scripts. | **Zero-Tolerance:** Zero plaintext `X-Phantombuster-Key` or `li_at` cookies exposed. | [ ] |

---

### 6. Submission Deliverables & 100-Point Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON** (or REST + Webhook script) with `X-Phantombuster-Key` in Credentials.
2. **Screenshots** of the 3 configured Phantoms (showing daily `80`/`20` limits and masked `li_at`), webhook payload receipt, and populated Google Sheet / CSV output.
3. **Completed QA Matrix** (`PB-01` through `PB-12`) with observed outputs.

#### 100-Point Evaluation Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. 3-Phantom Pipeline & EJS Personalization** | **25 pts** | Search Export, Profile Scraper, Network Booster, and missing-field fallback (`PB-01`–`PB-04`). |
| **2. REST Trigger & Webhook Orchestration** | **25 pts** | Programmatic `POST .../launch`, status `GET`, and automated webhook-to-Sheet logging (`PB-05`). |
| **3. Account Safety & Throttling Governance** | **25 pts** | Strict `80` scrape / `20` invite daily caps, deduplication, and `429` backoff (`PB-06`–`PB-10`). |
| **4. Credential Security & Checkpoint Compliance** | **25 pts** | Zero plaintext API keys or `li_at` cookies; safe halt on security checkpoints (`PB-11`–`PB-12`). |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
