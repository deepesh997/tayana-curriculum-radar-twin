# 🧪 Tools Hands-On Assessment — Project 9: Automated Code Scaffolding & Standardized Webhook Generators
## Project Code: `THO-PROJ-09` • Lead Evaluator & Course Director: Deepesh Jain

---

> [!IMPORTANT]
> **To the Learner:** This is a **detailed, production-grade practical assessment** for the **Tools Hands-On + n8n Course**. You are evaluated not only on happy-path connectivity, but on **idempotency, error-branch recovery, rate-limit handling, and zero-plaintext-secret hygiene**.

---

### 1. Executive Assessment Charter
| Parameter | Specification |
| :--- | :--- |
| **Project Title** | **Project 9: Automated Code Scaffolding & Standardized Webhook Generators** |
| **Project Code** | **`THO-PROJ-09`** |
| **Organization** | **DevPlatform Engineering** |
| **Tools & Stack** | **Hygen + ChatGPT + n8n** |
| **Course Topics Covered** | Topic 21 (Hygen), Topic 13 (ChatGPT) |
| **Expected Timebox** | **2 – 2.5 Hours** |
| **Passing / Distinction** | **75.0 / 100.0 Points** (Passing) \| **90.0 / 100.0 Points** (Distinction) |

---

### 2. Business Scenario & Operational Pain Points
**DevPlatform Engineering** requires a production-grade automation pipeline integrating **Hygen + ChatGPT + n8n**.

**Key Operational Failures You Must Solve:**
* Copy-pasting webhook boilerplate across 20+ microservices causes inconsistent error codes and missing input validation.
* Manual TypeScript/Zod schema authoring from sample JSON payloads slows down n8n integration sprints.

---

### 3. System Architecture & Data Flow
```mermaid
flowchart LR
    JSON["Sample Webhook Payload"] --> GPT["ChatGPT / n8n<br>Generate Zod/JSON Schema"]
    GPT --> HY["Hygen CLI<br>npx hygen n8n-webhook new"]
    HY --> F1["handler.ts (400/200/500)"]
    HY --> F2["schema.ts (Strict Validation)"]
    HY --> F3["handler.test.ts (Automated Tests)"]
```

---

### 4. Detailed Functional & Engineering Requirements

| Req ID | Capability | Detailed Technical Requirement | Priority |
| :---: | :--- | :--- | :---: |
| **REQ-01** | **Hygen Template Structure** | Author `_templates/n8n-webhook/new/` containing `handler.ejs.t`, `schema.ejs.t`, and `test.ejs.t`. | High |
| **REQ-02** | **Case Helpers** | Use Hygen `h.changeCase.pascal(name)` and `h.changeCase.kebab(name)` so `--name bolna-callback` generates `BolnaCallbackHandler` cleanly. | High |
| **REQ-03** | **Standard HTTP Contract** | Generated `handler.ts` must return `400` on schema validation failure, `200` on valid payload, and `500` on unhandled errors. | High |
| **REQ-04** | **ChatGPT Schema Assist** | Use **ChatGPT** (via n8n or prompt) to convert a sample n8n webhook payload into strict validation rules embedded in `schema.ts`. | Medium |
| **REQ-05** | **Automated Unit Tests** | Generated `handler.test.ts` must test both valid (`200`) and invalid (`400`) payloads and pass locally. | High |

---

### 5. Technical Contract: Sample Hygen Template Header (`_templates/n8n-webhook/new/handler.ejs.t`)
```javascript
---
to: src/webhooks/<%= h.changeCase.kebab(name) %>/handler.ts
---
import { validate<%= h.changeCase.pascal(name) %> } from './schema';

export async function handle<%= h.changeCase.pascal(name) %>(req: any, res: any) {
  const parsed = validate<%= h.changeCase.pascal(name) %>(req.body);
  if (!parsed.success) return res.status(400).json({ error: parsed.error });
  return res.status(200).json({ status: 'accepted', handler: '<%= name %>' });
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
| **T9-01** | **One-Command Generation** | Run `npx hygen n8n-webhook new --name invoice-sync` | Creates `handler.ts`, `schema.ts`, and `handler.test.ts` cleanly. | Functional | [ ] |
| **T9-02** | **Pascal/Kebab Transform** | Inspect generated class/function names | `invoice-sync` transforms to `handleInvoiceSync` & `validateInvoiceSync`. | Templates | [ ] |
| **T9-03** | **Valid Payload (200)** | POST valid JSON to generated handler | Returns HTTP `200` `{ status: 'accepted' }`. | Functional | [ ] |
| **T9-04** | **Malformed Payload (400)** | POST missing required field | Returns HTTP `400` with validation error. | Validation | [ ] |
| **T9-05** | **Generated Test Suite** | Run test runner on `handler.test.ts` | 100% of generated tests pass. | QA | [ ] |
| **T9-06** | **n8n Integration Call** | Call generated webhook from n8n HTTP Request | n8n receives `200` JSON cleanly. | Integration | [ ] |

---

### 8. Submission Deliverables & 100-Point Evaluation Rubric

#### Deliverables:
1. **Sanitized n8n Workflow JSON(s)** (Main workflow + any Sub-workflows / Error workflows).
2. **Supporting Artifacts:** SQL DDL (`schema.sql`), Docker/Hygen templates, or cURL/Postman test payloads where applicable.
3. **Verification Proof:** Annotated screenshots or a 3–5 minute walkthrough video demonstrating all 8 test scenarios (`T9-01` through `T9-08`).

#### 100-Point Scoring Rubric:
| Evaluation Pillar | Weight | Criteria |
| :--- | :---: | :--- |
| **1. Core Tool Integration & Data Contracts** | **30 pts** | Accurate API/node configs, schema mapping, and end-to-end execution across all project tools. |
| **2. n8n Architecture & Error Recovery** | **25 pts** | Clean expressions, per-node error branches, rate-limit `429` retries, and modular design. |
| **3. Idempotency & Edge-Case Resilience** | **20 pts** | Duplicate replay safety, missing-field fallbacks, and strict input validation (`400` responses). |
| **4. Security & Credential Hygiene** | **15 pts** | Zero-tolerance pass on plaintext keys/cookies, injection defenses, and opt-out/safety caps. |
| **5. QA Verification & Documentation** | **10 pts** | Complete evidence across all 8 test cases. |
| **TOTAL** | **100 pts** | **Passing: ≥ 75 pts \| Distinction: ≥ 90 pts** |
