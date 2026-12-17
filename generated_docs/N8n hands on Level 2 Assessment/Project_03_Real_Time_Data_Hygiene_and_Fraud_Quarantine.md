# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 03: Real-Time Data Hygiene, Lead Sanitization & Fraud Quarantine Gateway (Topic 3)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Project 02: PDF Extractor](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_02_Intelligent_Document_and_PDF_Invoice_Extractor.md) | **Project 03: Lead Hygiene** | [Project 04: Support Router](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_04_Intelligent_Support_Ticket_Triage_and_SLA_Router.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Real-Time Data Hygiene, Lead Sanitization & Fraud Quarantine Gateway |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 3: Data Validation, Cleaning & Duplicate Prevention** |
| **Project Code** | **N8N-L2-PRJ-03** |
| **Level / Complexity** | Intermediate (Data Engineering, Cybersecurity & Bot Quarantine) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **2.0 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Enterprise marketing and fintech onboarding funnels receive thousands of inbound lead submissions daily. Malicious bots and fraudulent actors flood webhooks with invalid international phone formats, disposable burner email addresses (`mailinator.com`, `tempmail.com`), and duplicated form submissions. When uncleaned data flows into CRM systems (Salesforce, HubSpot), sales representatives waste 25% of their working hours calling fake numbers, and CRM licensing costs inflate dramatically.

#### 2.2 The Automation Goal
Build an enterprise real-time data hygiene and fraud quarantine firewall in n8n strictly using **Topic 3** competencies:
1. **International Phone Sanitization:** Standardize arbitrary telephone strings (e.g. `(555) 234-5678`, `+1 555-234-5678`, `0015552345678`) into canonical international `+E.164` format.
2. **RFC Email Regex Validation:** Enforce strict RFC-5322 regex checks to reject malformed email structures.
3. **Disposable Domain Filtering:** Check domain against an array of known disposable/temporary email providers.
4. **Cryptographic SHA-256 Fingerprint Deduplication:** Compute candidate identity fingerprint `hash(email + sanitizedPhone)` and suppress duplicate submissions.
5. **Conditional Branching:** Clean leads route to the validated CRM queue; tainted/fraudulent submissions route to an isolated Quarantine holding store with forensic audit metadata.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Webhook Trigger: Inbound Lead Submission POST /v1/leads] --> B[Code Node: Phone Sanitizer to +E.164]
    B --> C[Code Node: RFC-5322 Email Validator & Disposable Domain Check]
    C --> D[Code Node: SHA-256 Identity Fingerprinting]
    D --> E{IF Node: Is Lead Clean, Valid & Unique?}
    E -->|Clean & Valid| F[HTTP Request: Post to Mock CRM Valid Leads API]
    E -->|Disposable Email / Malformed / Duplicate| G[Code Node: Route to Quarantine Store with Fraud Flags]
```

---

### 4. Input Schema & Disposable Domain Blacklist

#### Inbound Webhook Payload (`POST /v1/leads`)
```json
{
  "leadId": "LEAD-1004",
  "fullName": "   Alex Morgan  ",
  "rawPhone": "+1 (555) 432-8899",
  "email": "alex.morgan@tempmail.com",
  "company": "Enterprise Tech",
  "ipAddress": "192.168.1.50"
}
```

#### Disposable Domain Blacklist
```javascript
const DISPOSABLE_DOMAINS = [
  'tempmail.com', 'mailinator.com', 'guerrillamail.com', '10minutemail.com', 'throwaway.email'
];
```

---

### 5. Detailed Functional Requirements (FR)

* **FR-HYG-301 (Phone Sanitization Engine):**
  * Strip all non-digit characters except leading `+`.
  * Validate length (10 to 15 digits). Prefix default country code `+1` if exactly 10 digits provided without international prefix. Format strictly as `+E.164`.
* **FR-HYG-302 (RFC Email Validation & Disposable Domain Check):**
  * Validate email format with standard RFC regex `/^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/`.
  * Extract domain: `domain = email.split('@')[1].toLowerCase()`.
  * If `DISPOSABLE_DOMAINS.includes(domain)`, assign `isDisposable = true`.
* **FR-HYG-303 (SHA-256 Duplicate Suppression):**
  * Generate SHA-256 fingerprint: `hash(email.toLowerCase() + sanitizedPhone)`.
  * Compare against in-memory `$getWorkflowStaticData('global').leadCache`.
* **FR-HYG-304 (Quarantine Decision Routing):**
  * If valid, unique, and non-disposable $\rightarrow$ tag `status: 'VERIFIED'` and route to CRM.
  * If any check fails $\rightarrow$ tag `status: 'QUARANTINED'`, attach `quarantineReasons: []`, and record audit trace.

---

### 6. Test Verification Matrix

* **TC-001 (Clean Valid Corporate Lead):** Submit valid US lead with messy phone number `(555) 882-9900` and corporate email `user@acme.com`. Verify phone becomes `+15558829900` and lead routes to CRM.
* **TC-002 (Disposable Domain Quarantine):** Submit lead with email `hacker@mailinator.com`. Verify lead is diverted to quarantine with reason `DISPOSABLE_DOMAIN_BLOCKED`.
* **TC-003 (Duplicate Lead Fingerprint):** Submit identical clean lead twice. Verify first attempt succeeds; second attempt is quarantined with reason `DUPLICATE_IDENTITY_DETECTED`.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] No external dependencies; all regex and hashing run inside native n8n Code nodes.
- [ ] Clean string trimming applied to all text inputs (removing leading/trailing whitespace).
- [ ] Defense conducted with **Deepesh Jain** showing live execution IDs and quarantine audit trails.
