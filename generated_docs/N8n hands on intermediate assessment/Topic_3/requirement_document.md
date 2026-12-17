# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 3: Data Validation, Cleaning & Duplicate Prevention

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 3: Data Validation, Cleaning & Duplicate Prevention Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Marketing Operations, CRM Administrators, Automation Engineers |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Construct a high-performance lead intake, data sanitization, and deduplication pipeline in n8n. The pipeline ingests multi-channel lead submissions, standardizes phone numbers into international E.164 format, validates emails against RFC standards, screens out disposable spam domains, detects duplicates within batch payloads as well as across historical execution records, and routes valid records to a CRM while logging rejected entries into a quarantine audit store.

#### 2.2 Learning Scope
* **In Scope:**
  * Phone number sanitization and E.164 normalization using regex.
  * Email format verification and disposable domain filtering (`mailinator.com`, `tempmail.com`, etc.).
  * Duplicate identification within an active batch and across past executions.
  * Conditional branching using IF nodes to quarantine defective leads.
  * Dispatching clean leads to a mock CRM lead capture endpoint.
* **Out of Scope:**
  * Paid third-party phone verification APIs (e.g. Twilio Lookup / Numverify).
  * Live Salesforce or HubSpot account provisioning.

---

### 3. Target Audience Requirements (Pre-requisites)
* Familiarity with n8n Code and IF nodes.
* Basic understanding of Regular Expressions (RegEx) for string pattern matching.
* A running n8n instance (v1.0+).

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Lead Intake | The workflow must ingest lead batches containing names, emails, phone numbers, and company names. | High |
| **FR-002** | Phone Normalization | Phone strings must be parsed, stripped of punctuation, and formatted into E.164 standards (e.g., `+15550192834`). | High |
| **FR-003** | Email Validation | Emails must match valid syntax; disposable email domains must be rejected immediately. | High |
| **FR-004** | Deduplication | Leads sharing an identical email or normalized phone number must be deduped, keeping only the first occurrence. | High |
| **FR-005** | Routing & Quarantine | Valid, unique leads must be pushed to the CRM; invalid or duplicate leads must be routed to an audit quarantine log. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | E.164 Format | Standardized phone string must begin with `+` followed by country code and subscriber digits. |
| **TR-002** | Disposable Domains | Blacklist check against common disposable domains: `mailinator.com`, `tempmail.com`, `10minutemail.com`. |
| **TR-003** | Mock CRM API | In-n8n mock receiver mimicking `POST /crm/v1/leads` returning HTTP 201 Created. |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **Marketing Ops Manager** | Lead Quality Owner | Clean CRM pipeline without duplicate contacts or junk email addresses. |
| **Sales Development Rep** | Lead Consumer | Correct phone numbers and verified contact details ready for immediate outreach. |

---

### 7. Assumptions & Constraints
* **ASM-001**: North American numbers missing country code default to US (+1).
* **CON-001**: All data validation and deduplication must execute without external billable microservices.
