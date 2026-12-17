# 🧪 Tools Hands-On Assessment — Project 2: Scalable Web Scraping, SERP Intelligence & AI Markdown Extraction
## Project Code: `THO-PROJ-02` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 2: Scalable Web Scraping, SERP Intelligence & AI Markdown Extraction** |
| **Project Code** | **`THO-PROJ-02`** |
| **Organization** | **MarketPulse Competitive Intelligence** |
| **Tools & Stack** | **Apify + SERP API + Firecrawl + n8n** |
| **Course Topics Covered** | Topic 9 (Apify), Topic 16 (SERP API), Topic 19 (Firecrawl) |
| **Expected Timebox** | **3 – 3.5 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**MarketPulse Competitive Intelligence** requires a production-grade automation pipeline integrating **Apify + SERP API + Firecrawl + n8n**.

**Key Operational Failures You Must Solve:**
* Analysts manually Google competitors, copy URLs, and paste messy HTML pricing tables into spreadsheets.
* Standard HTTP scrapers capture navigation bars, cookie banners, and script tags, wasting 70% of downstream LLM tokens.
* Large Apify runs truncate after page 1 when pagination (`offset`/`limit`) is misconfigured.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    WH["Webhook: POST /research/discover"] --> SERP["SERP API<br>Google Organic Results"]
    WH --> APIFY["Apify Actor Run<br>(Async + Dataset Pagination)"]
    SERP & APIFY --> MERGE["n8n Merge & Dedupe<br>Unique Root Domains"]
    MERGE --> FC["Firecrawl /v1/scrape<br>(formats: markdown, onlyMainContent)"]
    FC -- "Success" --> OUT["Clean JSON + Pricing Markdown"]
    FC -- "404 / 429 Error Branch" --> RETRY["Backoff / Error Log"]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **Discovery Webhook Contract** | Accept `POST /research/discover` with `{ "keyword": string, "location": string, "max_domains": number }` and validate required fields. | High |
| **REQ-02** | **SERP API Organic Extraction** | Call SERP API (`engine=google`), filter out paid ads (`ads`), and extract clean root domains from `organic_results`. | High |
| **REQ-03** | **Apify Async Run & Pagination** | Start an Apify Actor run, wait for `SUCCEEDED` status, and fetch all dataset items using pagination (`limit` & `offset`). | High |
| **REQ-04** | **Domain Deduplication** | Merge SERP and Apify URLs, strip `utm_*` params/paths, and deduplicate by root domain before crawling. | High |
| **REQ-05** | **Firecrawl Clean Markdown** | Invoke Firecrawl `/v1/scrape` with `onlyMainContent: true` and `formats: ['markdown']` on each domain's `/pricing` page. | High |
| **REQ-06** | **Rate-Limit & Retry Policy** | Configure Retry On Fail (max 3 tries, exponential wait) for HTTP `429` across SERP, Apify, and Firecrawl. | Medium |
| **REQ-07** | **Dead-End Site Handling** | If `/pricing` returns `404` or Cloudflare block, route via error branch to a skipped-domains log without aborting the batch. | High |
| **REQ-08** | **Credential Hygiene** | Store SERP API key, Apify token, and Firecrawl Bearer key strictly in n8n Credentials. | Critical |

---

### 5. Technical Contract: Firecrawl Scrape Request & Clean Output Schema
```json
{
  "url": "https://competitor.example/pricing",
  "formats": ["markdown"],
  "onlyMainContent": true,
  "waitFor": 1500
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
| **T2-01** | **End-to-End Discovery** | Query `'B2B CRM software'` in `'United States'` | Merges SERP + Apify domains and returns clean Markdown pricing pages. | Functional | [ ] |
| **T2-02** | **Apify Multi-Page Dataset** | Actor returns 75 items (page size 25) | All 75 items retrieved via pagination loop; zero silent truncation. | Pagination | [ ] |
| **T2-03** | **Duplicate Domain Removal** | Both SERP and Apify return `acme.com` | Firecrawl is invoked only ONCE for `acme.com`. | Efficiency | [ ] |
| **T2-04** | **Missing `/pricing` (404)** | Domain lacks `/pricing` route | Error branch logs `{ domain, status: 404 }` and continues batch. | Resilience | [ ] |
| **T2-05** | **HTML Boilerplate Stripping** | Inspect Firecrawl Markdown output | Contains pricing tiers/tables with zero `<script>` or footer nav links. | Quality | [ ] |
| **T2-06** | **HTTP 429 Backoff** | Simulate `429` from Firecrawl | Retries with increasing delay before succeeding or logging failure. | Rate Limit | [ ] |
| **T2-07** | **Invalid Webhook Input** | POST `{ "keyword": "" }` | Returns HTTP `400` immediately without burning paid SERP/Apify credits. | Validation | [ ] |
| **T2-08** | **Credential Audit** | Inspect exported workflow JSON | Zero plaintext API keys in headers or URL query strings. | Zero-Tolerance | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T2-01` through `T2-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
