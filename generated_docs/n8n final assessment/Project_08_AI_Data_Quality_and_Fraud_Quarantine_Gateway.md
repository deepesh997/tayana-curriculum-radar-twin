# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 08: AI-Powered Data Quality & Fraud Quarantine Gateway
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 07: RFP Intelligence](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_07_Enterprise_RFP_and_Proposal_Intelligence_System.md) | **Project 08: Data Quality & Fraud Gateway** | [Project 09: Voice AI Platform](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_09_Voice_AI_Appointment_and_Followup_Platform.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 08: AI-Powered Data Quality & Fraud Quarantine Gateway |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-08** |
| **Difficulty Level** | Very Hard (Enterprise Data Engineering & Fraud Quarantine Architecture) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Data Quality Integration Service (₹75,000–₹2,00,000/month) for CRM & ERP Systems |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, Code nodes, Switch & PostgreSQL nodes
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker) with `pg_trgm` Extension
 [3] SECURITY ALGORITHMS: Shannon Entropy Engine & Bitwise CIDR Subnet Parser (JavaScript Code Node)
 [4] FUZZY ENGINE      : PostgreSQL Trigram (`similarity()`) or Levenshtein Distance
 [5] DOWNSTREAM APIS   : Mock Enterprise CRM & ERP REST Endpoints
 [6] TEAM COLLABORATION: Slack Webhook / Microsoft Teams (Quarantine alerts & reviewer cards)
 [7] HUMAN APPROVAL    : n8n Form Trigger / Webhook Approval Callback Node (Quarantine Resolution)
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Enterprise CRM, ERP, and customer master systems accumulate millions of dirty, duplicate, invalid, or fraudulent records. Direct API writes without rigorous pre-ingestion firewalls result in severe data pollution:
1. **Silent Record Deletion:** Naive data cleaning scripts silently drop malformed or suspicious records, losing valuable customer inquiries without audit trails.
2. **Fuzzy Duplicate Contamination:** Customers register under slightly altered names or company spellings (e.g., `Infosys Technologies Ltd` vs `Infosys Ltd`), generating duplicate sales opportunities and split billing ledgers.
3. **Bot Account Poisoning:** Fraudulent card-testing botnets and synthetic identity rings inject thousands of burner records with randomized usernames and residential proxy IPs.

#### 2.2 The Automation Solution
Candidates must build an **AI-Powered Data Quality & Fraud Quarantine Gateway** in n8n that:
* Ingests records via authenticated webhooks and scheduled imports.
* Enforces strict schema validation (data types, mandatory fields, enumerations).
* Normalizes telephone numbers to `+E.164`, emails to RFC 5322, and standardizes company names.
* Evaluates incoming records against PostgreSQL using fuzzy trigram matching (`pg_trgm`) to detect duplicate accounts ($\ge 85\%$ match).
* Runs an algorithmic fraud evaluation: Bitwise CIDR subnet matching + Shannon entropy calculation ($H \ge 3.4$) on usernames.
* Safely quarantines suspicious or dirty records into a persistent **Quarantine Holding Store** with full raw payloads, reason codes, and audit histories.
* Provides an interactive **Human Quarantine Review UI** (Form/Slack) allowing data stewards to approve, correct, or reject quarantined records.
* Retries downstream API writes with exponential backoff and Dead Letter Queue (DLQ) safeguards.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook POST /v1/gateway/ingest] -->|Raw Record JSON| B[Phase 1: Strict JSON Schema & Type Validator Code Node]
    B -->|Schema Violation| X1[Quarantine: SCHEMA_VALIDATION_ERROR]
    B -->|Schema Valid| C[Phase 2: Contact Hygiene Normalizer +E.164 & RFC Email]
    
    C -->|Sanitized Profile| D[Phase 3: Fuzzy Duplicate Detection pg_trgm in PostgreSQL]
    D -->|Fuzzy Match >= 85%| X2[Quarantine: FUZZY_DUPLICATE_DETECTED]
    D -->|Unique Record| E[Phase 4: Algorithmic Fraud Engine Shannon Entropy & CIDR Subnet]
    
    E --> F{Composite Risk Score >= 65?}
    F -->|Yes: High Fraud Risk| X3[Quarantine: FRAUD_ANOMALY_SUSPECTED]
    F -->|No: Clean Record| G[Phase 5: Forward to Downstream Enterprise CRM/ERP API]
    
    X1 --> H[Phase 6: Persist into PostgreSQL Quarantine Master Table]
    X2 --> H
    X3 --> H
    
    H --> I[Phase 7: Interactive Human Reviewer Approval Card Slack/Form]
    I -->|Data Steward Corrects & Approves| G
    I -->|Data Steward Confirms Rejection| J[Mark REJECTED_BY_STEWARD & Archive]
    
    G -->|Downstream Call Succeeded| K[Phase 8: Persist to Clean Master Records Ledger]
    G -->|Downstream API Failure 5xx| L[Phase 9: Retry with Backoff & Route to DLQ on Failure]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- 1. Clean Master Enterprise Records Table
CREATE TABLE master_enterprise_records (
    record_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone_e164 VARCHAR(50) NOT NULL,
    company_name VARCHAR(255) NOT NULL,
    country_code VARCHAR(10) NOT NULL,
    cleansed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Index for Fuzzy Trigram Matching
CREATE INDEX idx_company_name_trgm ON master_enterprise_records USING gin (company_name gin_trgm_ops);

-- 2. Quarantine Holding Store Table (Zero Silent Loss)
CREATE TABLE data_quarantine (
    quarantine_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    raw_payload JSONB NOT NULL,
    quarantine_reason VARCHAR(100) NOT NULL, -- SCHEMA_ERROR, FUZZY_DUPLICATE, FRAUD_ANOMALY, BURNER_EMAIL
    risk_score INT NOT NULL,
    detected_issues JSONB NOT NULL,
    status VARCHAR(50) DEFAULT 'PENDING_REVIEW', -- PENDING_REVIEW, CORRECTED_APPROVED, REJECTED
    reviewed_by VARCHAR(100),
    review_notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Ingestion Audit Telemetry
CREATE TABLE ingestion_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    batch_id VARCHAR(100),
    total_ingested INT NOT NULL,
    clean_passed INT NOT NULL,
    quarantined_count INT NOT NULL,
    execution_time_ms INT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1 & 2: Schema Validation & Contact Hygiene
* **Trigger:** Webhook `POST /v1/gateway/ingest`.
* **Code Node Schema Validator:**
  * Validate mandatory fields: `firstName`, `lastName`, `email`, `phone`, `companyName`, `countryCode`.
  * Validate `countryCode` against ISO 3166-1 alpha-2 list (e.g. `IN`, `US`, `GB`, `DE`).
  * Normalize phone into strict `+E.164` format.
  * Check email against RFC 5322 regex.

#### Phase 3: PostgreSQL Trigram Fuzzy Duplicate Detection
* **Fuzzy Database Query:**
  * Execute query using `pg_trgm`:
    ```sql
    SELECT record_id, company_name, email, similarity(company_name, $companyName) AS sim 
    FROM master_enterprise_records 
    WHERE similarity(company_name, $companyName) >= 0.85 OR email = $email 
    ORDER BY sim DESC LIMIT 1;
    ```
  * If matching record returned with similarity $\ge 0.85$:
    * Do NOT insert. Route to Quarantine with reason `FUZZY_DUPLICATE_DETECTED` and record existing `record_id`.

#### Phase 4: Algorithmic Fraud Engine (Entropy & Subnet)
* **Algorithmic Code Node:**
  1. **Shannon Entropy Math:**
     * Calculate entropy on email local part: $H = -\sum p_i \log_2 p_i$.
     * If $H \ge 3.4$, flag as `ALGORITHMIC_BOT_NAME` (+35 risk pts).
  2. **Bitwise CIDR Subnet Parser:**
     * Check `clientIp` against malicious subnets (`["198.51.100.0/24", "203.0.113.0/28"]`) using 32-bit unsigned bitwise math (`(ipInt & mask) === (subnetInt & mask)`).
     * If match, flag `MALICIOUS_SUBNET` (+40 risk pts).
  3. **Composite Gate:**
     * If total risk points $\ge 65$, route to Quarantine.

#### Phase 5 & 6: Quarantine Persistence & Human Review Gate
* **Quarantine Store:**
  * Save raw JSON payload into `data_quarantine` table with detected issue codes.
* **Human-in-the-Loop Review Form:**
  * Send interactive alert via Slack or n8n Form to Data Steward.
  * Steward can:
    1. Correct malformed fields directly in form.
    2. Click `[APPROVE CORRECTED RECORD]`, which routes the corrected payload back to Phase 5 for downstream insertion.
    3. Click `[REJECT & PURGE]`, marking status `REJECTED`.

#### Phase 7 & 8: Downstream Write & Audit Logging
* **Safe Ingestion:**
  * For approved records, call Mock CRM API (`POST /v1/crm/contacts`).
  * Insert into `master_enterprise_records`.
  * Update `ingestion_audit_log` with processing metrics.

---

### 6. Synthetic Mock Payloads & Test Assets

#### Inbound Ingestion Payload (`POST /v1/gateway/ingest`)
```json
{
  "firstName": "Siddharth",
  "lastName": "Mehta",
  "email": "siddharth.m@infosys-tech.com",
  "phone": "(080) 4123-9912",
  "companyName": "Infosys Technologies Limited",
  "countryCode": "IN",
  "clientIp": "198.51.100.22",
  "submittedAt": "2026-10-28T11:00:00Z"
}
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Clean Record Ingestion** | Valid schema, unique company name, clean IP, low entropy. | Sanitized to +E.164; passes fuzzy duplicate check; risk score = 0; inserted into Master DB and CRM API. |
| **TC-02** | **Fuzzy Duplicate Interception** | Ingestion of "Infosys Technologies Limited" when "Infosys Ltd" exists in DB. | Trigram similarity > 0.85 detected; quarantined as `FUZZY_DUPLICATE`; zero duplicate DB records. |
| **TC-03** | **High-Entropy Bot Quarantine** | Email `x89fqz2a0p91@domain.com` ($H \ge 3.4$) from blacklisted CIDR IP. | Entropy + Subnet flags trip risk score > 65; quarantined as `FRAUD_ANOMALY`; security Slack alerted. |
| **TC-04** | **Human Quarantine Correction** | Malformed phone number quarantined; steward corrects to `+919820144829`. | Steward submits corrected form; record re-validated; inserted into clean master database. |
| **TC-05** | **Zero Silent Loss Proof** | 100 mixed records ingested (20 bad schema, 30 duplicates, 50 clean). | 50 inserted to master; 50 saved to quarantine; audit log confirms exactly 100 records accounted for. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is it vital to preserve the complete raw JSON payload in the Quarantine table rather than just discarding the record?"*
  * **Expected Answer:** Discarding records silently causes permanent business data loss (e.g. losing a $100k client inquiry because a junior clerk entered a 9-digit phone number). Quarantining preserves the original payload for human correction, audit compliance, and forensic analysis.
* **Question 2:** *"Explain why PostgreSQL trigram similarity (`pg_trgm`) is superior to standard `LIKE` or `=` queries for company name deduplication."*
  * **Expected Answer:** `LIKE` requires exact substring matches and fails on minor variations (e.g., "Infosys Ltd" vs "Infosys Limited" or slight typographical errors). Trigram matching breaks strings into 3-character slices and computes Jaccard-like similarity, allowing robust matching of real-world corporate names.

