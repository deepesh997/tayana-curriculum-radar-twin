# 🧪 Tools Hands-On Assessment — Project 7: Headless Browser Automation & Meta Ads ROAS/Lead Correlator
## Project Code: `THO-PROJ-07` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 7: Headless Browser Automation & Meta Ads ROAS/Lead Correlator** |
| **Project Code** | **`THO-PROJ-07`** |
| **Organization** | **GrowthLab Performance Marketing** |
| **Tools & Stack** | **Browserflow + Meta (Ads & Business) + Airtable + Slack + n8n** |
| **Course Topics Covered** | Topic 20 (Browserflow), Topic 22 (Meta), Topic 5 (Airtable), Topic 2 (Slack) |
| **Expected Timebox** | **2.5 – 3 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**GrowthLab Performance Marketing** requires a production-grade automation pipeline integrating **Browserflow + Meta (Ads & Business) + Airtable + Slack + n8n**.

**Key Operational Failures You Must Solve:**
* Competitor partner portals render pricing/promos via client-side React/SPA, returning empty HTML to standard HTTP nodes.
* Ad spend spikes go unnoticed over weekends when CPL exceeds `$45`, wasting thousands in ad budget.
* Meta Lead Ads sit in CSV exports for 24 hours instead of syncing immediately.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    BF["Browserflow Cloud/Local<br>(JS Portal Scrape)"] --> WH1["n8n Webhook: Promo Sync"]
    META_L["Meta Lead Ads Webhook"] --> AIR["Airtable: Leads & Ads Base"]
    CRON["Daily Schedule (8 AM)"] --> META_API["Meta Marketing API<br>(Spend, Leads, CPL)"]
    META_API --> AIR
    META_API --> CPL{"CPL > $45?"}
    CPL -- "Yes" --> SLK["Slack #marketing-ops Alert"]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **Browserflow Session Flow** | Build a **Browserflow** flow that navigates to a JS-rendered directory, waits for selector load, extracts rows, and POSTs JSON to an n8n Webhook. | High |
| **REQ-02** | **Meta Lead Ads Ingestion** | Ingest **Meta Lead Ads** payloads (`leadgen_id`, `form_id`, `full_name`, `email`) and store them in **Airtable**. | High |
| **REQ-03** | **Daily Meta Insights Pull** | Schedule a daily pull from Meta Graph API (`/act_{ad_account_id}/insights`) fetching `campaign_name`, `spend`, and `actions`. | High |
| **REQ-04** | **CPL Calculation & Alert** | Compute `CPL = spend / leads` (guarding against divide-by-zero when `leads == 0`) via n8n expression; alert `#marketing-ops` on **Slack** if `CPL > 45` or `spend > 100 && leads == 0`. | High |
| **REQ-05** | **Airtable Daily Log** | Upsert daily campaign metrics into Airtable (`Ad_Performance`). | High |
| **REQ-06** | **Meta Token Expiry Alert** | Catch Meta OAuth `190` (expired token) on error branch and notify `#n8n-ops-alerts`. | High |
| **REQ-07** | **Credential Security** | Store Meta Access Token, Airtable PAT, and Slack token in n8n Credentials. | Critical |

---

### 5. Technical Contract: n8n Expression for Safe CPL Calculation
```javascript
{{ $json.leads > 0 ? Number(($json.spend / $json.leads).toFixed(2)) : ($json.spend > 0 ? 9999 : 0) }}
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
| **T7-01** | **Browserflow JS Extraction** | Run Browserflow against dynamic page | n8n Webhook receives populated JSON array. | Functional | [ ] |
| **T7-02** | **Meta Lead -> Airtable** | Send Meta Lead Ads test payload | Lead row created in Airtable within 10s. | Functional | [ ] |
| **T7-03** | **High CPL Alert (`$52`)** | Campaign `spend=520, leads=10` | Slack `#marketing-ops` receives high-CPL alert. | Alerting | [ ] |
| **T7-04** | **Zero-Lead Spend Guard** | Campaign `spend=120, leads=0` | No `Infinity`/`NaN` crash; triggers zero-lead spend alert. | Edge | [ ] |
| **T7-05** | **Expired Meta Token (190)** | Simulate Meta OAuth error `190` | Error branch alerts `#n8n-ops-alerts` cleanly. | Error Handling | [ ] |
| **T7-06** | **Browserflow Empty Result** | Selector returns 0 rows | Skips Airtable write and logs warning. | Edge | [ ] |
| **T7-07** | **Duplicate Leadgen ID** | Replay same `leadgen_id` | Airtable upsert prevents duplicate lead row. | Idempotency | [ ] |
| **T7-08** | **Credential Audit** | Inspect exported JSON | Zero plaintext Meta tokens or Airtable keys. | Zero-Tolerance | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T7-01` through `T7-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
