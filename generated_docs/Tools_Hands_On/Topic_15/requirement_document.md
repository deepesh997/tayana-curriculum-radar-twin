# Requirement Document: Tools Hands-On Course
## Topic 15: Scrupp Integration (LinkedIn Lead & Email Extraction)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 15 - Scrupp Integration (LinkedIn Lead & Email Extraction) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through integrating Scrupp's lead extraction and email validation platform. Trainees will establish developer access to Scrupp, submit LinkedIn Sales Navigator search URLs programmatically via REST APIs to extract candidate profiles, configure email enrichment lookups to discover business email addresses, parse output payloads, and log results into databases for recruitment review.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a Scrupp account and retrieving API credentials.
    *   Submitting LinkedIn Sales Navigator search queries programmatically.
    *   Extracting candidate details: first name, last name, job title, company name, and location.
    *   Enabling corporate email discovery lookups (`enrich_emails`).
    *   Filtering extracted leads based on email verification status (`verified`).
    *   Configuring webhook completion triggers to log finished jobs.
    *   Structuring n8n workflows to download finished CSV/JSON records.
*   **Out of Scope:**
    *   Creating Sales Navigator query URLs programmatically (handled manually within LinkedIn).
    *   Sending candidate connection requests or message sequences directly via Scrupp.
    *   Scraping profiles that reside outside of visible networks.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to Postman, cURL, or a workflow automation platform (n8n).
*   An active LinkedIn Sales Navigator account to copy search query URLs.
*   A valid email address to complete Scrupp platform registration.
*   Basic understanding of REST headers, webhook routing, and JSON arrays.

---

### 4. Functional Requirements

Below are the key functional requirements that the Scrupp recruitment automation exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a developer account on Scrupp and locate their API token. | High |
| **REQ-002** | Health Verification | The trainee shall confirm API credentials by querying account and balance details. | High |
| **REQ-003** | Search URL Submission | The trainee shall submit a valid LinkedIn Sales Navigator search link to trigger profile extraction. | High |
| **REQ-004** | Email Sourcing | The system shall perform email lookup searches for extracted profiles using corporate domain structures. | High |
| **REQ-005** | Validation Screening | The system shall check candidate profiles and return verification parameters (`email_status`). | High |
| **REQ-006** | Export Retrieval | The trainee shall download the final candidate list payload once the extraction task status is complete. | High |
| **REQ-007** | Webhook Completion Hook | The Scrupp platform shall post a completion status payload to the registered webhook URL when runs finish. | High |
| **REQ-008** | Database Storage | The trainee shall parse JSON results and log profiles into recruitment tables. | High |
| **REQ-009** | Rate-Limit Handling | The workflow must handle query timeouts and throttling triggers gracefully. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Authentication | Access must validate using standard token headers: `Authorization: Bearer <SCRUPP_API_KEY>`. |
| **TR-002** | REST Endpoints | Outbound tasks must invoke: `POST https://api.scrupp.com/v1/exports` and status queries: `GET https://api.scrupp.com/v1/exports/{exportId}`. |
| **TR-003** | Request Body Structure | The export request must accept parameters: `{"search_url": "string", "enrich_emails": true}`. |
| **TR-004** | Webhook Payload Schema | Webhooks must deliver JSON containing `export_id`, `status: "completed"`, and number of candidate records. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to submit search payloads, verify business email status fields, and automate data extraction workflows. |
| **Recruitment Lead** | HR coordinator | Needs automated pipelines to extract candidates matching hiring criteria and enrich them with email addresses. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The LinkedIn search URL is valid and contains active candidate profile records.
*   **Assumption 2 (ASM-002):** The trainee has active export credits in their Scrupp subscription.
*   **Constraint 1 (CON-001):** Profile extraction crawls run asynchronously and can take 5–20 minutes depending on list size.
*   **Constraint 2 (CON-002):** Mailbox domain check algorithms cannot guarantee 100% email validity due to catch-all mail configurations.
