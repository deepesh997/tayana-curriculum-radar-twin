# 🧪 Tools Hands-On Assessment — Project 8: Zero-to-Production Cloud Deployment (DigitalOcean + Nodeshub.io)
## Project Code: `THO-PROJ-08` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 8: Zero-to-Production Cloud Deployment (DigitalOcean + Nodeshub.io)** |
| **Project Code** | **`THO-PROJ-08`** |
| **Organization** | **CloudScale Platform Ops** |
| **Tools & Stack** | **DigitalOcean + Nodeshub.io + PostgreSQL + n8n** |
| **Course Topics Covered** | Topic 18 (DigitalOcean), Topic 17 (Nodeshub.io), Topic 14 (PostgreSQL) |
| **Expected Timebox** | **3 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**CloudScale Platform Ops** requires a production-grade automation pipeline integrating **DigitalOcean + Nodeshub.io + PostgreSQL + n8n**.

**Key Operational Failures You Must Solve:**
* Running n8n on a developer's laptop breaks all webhooks whenever the laptop sleeps.
* Using default SQLite in production causes database lock errors under concurrent webhook load.
* Exposing port `5678` over plain HTTP leaks credentials and webhook payloads.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    INET["HTTPS Traffic (Port 443)"] --> CADDY["Caddy / Nginx Reverse Proxy<br>(Auto-TLS)"]
    CADDY --> N8N["n8n Container (:5678)<br>N8N_ENCRYPTION_KEY"]
    N8N --> PG[("PostgreSQL Container (:5432)<br>Persistent Volume")]
    N8N -- "HTTPS API Call" --> NH["Nodeshub.io<br>Zero-DevOps Micro-Node"]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **DigitalOcean Droplet & Firewall** | Provision Ubuntu Droplet (or full reproducible IaC) with UFW allowing ONLY ports `22`, `80`, `443` (blocking public `5678` & `5432`). | High |
| **REQ-02** | **Docker Compose + Postgres** | Deploy n8n backed by **PostgreSQL** (`DB_TYPE=postgresdb`) with named persistent Docker volumes (`n8n_data`, `pg_data`). | Critical |
| **REQ-03** | **Encryption Key & TLS** | Set `N8N_ENCRYPTION_KEY` in `.env` and terminate HTTPS via Caddy or Nginx + Let's Encrypt. | Critical |
| **REQ-04** | **Nodeshub.io Deployment** | Deploy a helper service/node on **Nodeshub.io** without manual server setup and invoke its HTTPS endpoint from your DigitalOcean n8n. | High |
| **REQ-05** | **Restart Persistence Test** | Verify `docker compose restart` retains all workflows, credentials, and execution history. | High |
| **REQ-06** | **Timeout & Error Handling** | Configure `timeout: 5000` on the Nodeshub.io HTTP Request node with an error branch alert. | Medium |
| **REQ-07** | **Secret Isolation** | Ensure `.env` is in `.gitignore` and never committed to source control. | Critical |

---

### 5. Technical Contract: Production `docker-compose.yml` Blueprint (DigitalOcean)
```yaml
services:
  postgres:
    image: postgres:16-alpine
    restart: unless-stopped
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: n8n
    volumes:
      - pg_data:/var/lib/postgresql/data

  n8n:
    image: docker.n8n.io/n8nio/n8n:latest
    restart: unless-stopped
    ports:
      - "127.0.0.1:5678:5678"
    environment:
      - DB_TYPE=postgresdb
      - DB_POSTGRESDB_HOST=postgres
      - N8N_ENCRYPTION_KEY=${N8N_ENCRYPTION_KEY}
      - WEBHOOK_URL=https://${DOMAIN_NAME}/
    volumes:
      - n8n_data:/home/node/.n8n
    depends_on:
      - postgres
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
| **T8-01** | **HTTPS Access & Port Lock** | Access `https://your-domain` vs `http://ip:5678` | HTTPS succeeds; direct `:5678` and `:5432` are blocked by UFW/bind. | Security | [ ] |
| **T8-02** | **Container Restart Persistence** | Run `docker compose down && docker compose up -d` | All workflows and credentials intact in Postgres. | Persistence | [ ] |
| **T8-03** | **Nodeshub.io Live Call** | Trigger n8n workflow calling Nodeshub.io URL | Receives HTTP `200` JSON response. | Integration | [ ] |
| **T8-04** | **Nodeshub.io Timeout** | Simulate slow/unreachable endpoint (`>5s`) | Error branch catches timeout cleanly. | Error Handling | [ ] |
| **T8-05** | **Postgres Healthcheck** | Inspect `docker compose ps` | Both `n8n` and `postgres` containers report `Up / healthy`. | Infra | [ ] |
| **T8-06** | **Git Secret Scan** | Check `.gitignore` & repo files | `.env` is excluded; zero passwords in `docker-compose.yml`. | Zero-Tolerance | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T8-01` through `T8-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
