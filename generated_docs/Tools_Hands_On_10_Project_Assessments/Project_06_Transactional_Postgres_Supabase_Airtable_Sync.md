# 🧪 Tools Hands-On Assessment — Project 6: Idempotent PostgreSQL Ledger, Supabase RLS & Airtable Ops Sync
## Project Code: `THO-PROJ-06` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 6: Idempotent PostgreSQL Ledger, Supabase RLS & Airtable Ops Sync** |
| **Project Code** | **`THO-PROJ-06`** |
| **Organization** | **FinOps Warehouse & Fulfillment** |
| **Tools & Stack** | **PostgreSQL + Supabase + Airtable + n8n** |
| **Course Topics Covered** | Topic 14 (PostgreSQL), Topic 20 (Supabase), Topic 5 (Airtable) |
| **Expected Timebox** | **3 – 3.5 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**FinOps Warehouse & Fulfillment** requires a production-grade automation pipeline integrating **PostgreSQL + Supabase + Airtable + n8n**.

**Key Operational Failures You Must Solve:**
* Webhook retries create duplicate financial rows in PostgreSQL when `INSERT` is used instead of `ON CONFLICT`.
* Operations teams need Airtable views for fulfillment tracking, while multi-tenant user access requires Supabase Row-Level Security (RLS).
* Unvalidated string concatenation in SQL nodes exposes the database to SQL injection.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    WH["Order Event Webhook"] --> PG_UP["PostgreSQL Parameterized Upsert<br>(ON CONFLICT order_ref DO UPDATE)"]
    PG_UP --> SB["Supabase Query<br>Assign Regional Ops Owner (RLS)"]
    SB --> AIR["Airtable Update or Create<br>(Fulfillment_Tracker)"]
    PG_UP & SB & AIR -- "Error Branch" --> DLQ[("PostgreSQL<br>dead_letter_queue")]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **PostgreSQL Schema & DLQ** | Create `order_ledger` (`event_id UUID PRIMARY KEY`, `order_ref TEXT UNIQUE`, `tenant_id TEXT`, `amount NUMERIC`, `status TEXT`) and `dead_letter_queue`. | High |
| **REQ-02** | **Idempotent Upsert** | Use parameterized `INSERT ... ON CONFLICT (order_ref) DO UPDATE SET status = EXCLUDED.status, amount = EXCLUDED.amount`. | Critical |
| **REQ-03** | **Parameterized SQL Only** | Never interpolate `$json` directly into raw SQL strings; use n8n Postgres query parameters (`$1, $2`). | Critical |
| **REQ-04** | **Supabase RLS Configuration** | Enable Row-Level Security (`ALTER TABLE ... ENABLE ROW LEVEL SECURITY`) on `tenant_ops` in **Supabase** so regional tokens only read their own `region`. | High |
| **REQ-05** | **Airtable Upsert Sync** | Sync order fulfillment status to **Airtable** (`Fulfillment_Tracker`) using `Update or Create` matched on `order_ref`. | High |
| **REQ-06** | **Dead-Letter Persistence** | Route any Postgres/Supabase/Airtable failure into `dead_letter_queue` with `node_name`, `error_message`, and `raw_payload JSONB`. | High |
| **REQ-07** | **Negative Amount Guard** | Reject negative `amount` values at webhook validation with HTTP `400`. | Medium |
| **REQ-08** | **Credential Security** | Store Postgres DB password, Supabase Service/Anon keys, and Airtable PAT in n8n Credentials. | Critical |

---

### 5. Technical Contract: PostgreSQL Idempotent DDL & Upsert Query
```sql
CREATE TABLE IF NOT EXISTS order_ledger (
  event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_ref TEXT UNIQUE NOT NULL,
  tenant_id TEXT NOT NULL,
  amount NUMERIC(12,2) NOT NULL CHECK (amount >= 0),
  status TEXT NOT NULL,
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

INSERT INTO order_ledger (order_ref, tenant_id, amount, status)
VALUES ($1, $2, $3, $4)
ON CONFLICT (order_ref)
DO UPDATE SET amount = EXCLUDED.amount, status = EXCLUDED.status, updated_at = NOW();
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
| **T6-01** | **Idempotent 3x Replay** | POST same `order_ref: 'ORD-101'` 3 times | Exactly 1 row in `order_ledger` and 1 record in Airtable. | Idempotency | [ ] |
| **T6-02** | **Status Update Sync** | POST `ORD-101` with `status='shipped'` | Updates existing Postgres row and Airtable record. | Functional | [ ] |
| **T6-03** | **Supabase RLS Isolation** | Query Supabase with `EMEA` scoped JWT | Returns only EMEA rows; APAC/US rows hidden by RLS. | Security | [ ] |
| **T6-04** | **SQL Injection Attempt** | POST `order_ref: "'; DROP TABLE order_ledger; --"` | Parameterized query stores literal string safely; table intact. | Zero-Tolerance | [ ] |
| **T6-05** | **Negative Amount Rejection** | POST `amount: -50` | Returns HTTP `400`; rejected before DB write. | Validation | [ ] |
| **T6-06** | **Airtable 422 Error -> DLQ** | Simulate invalid Airtable select option | Error branch inserts full context into `dead_letter_queue`. | Error Handling | [ ] |
| **T6-07** | **Postgres Connection Loss** | Simulate DB timeout | Global Error Trigger fires ops alert. | Resilience | [ ] |
| **T6-08** | **Credential Audit** | Inspect exported workflow JSON | Zero plaintext DB passwords or Supabase keys. | Zero-Tolerance | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T6-01` through `T6-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
