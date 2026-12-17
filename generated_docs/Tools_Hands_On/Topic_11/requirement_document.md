# Requirement Document: Tools Hands-On Course
## Topic 11: Apollo Integration (B2B Sales Prospecting & Email Sequencing)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_11/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 11 - Apollo Integration (B2B Sales Prospecting & Email Sequencing) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building an automated B2B sales development representative (SDR) pipeline. Trainees will integrate Apollo's sales intelligence platform, execute structured searches to find target SaaS companies and verified decision-makers, extract contact data, log them into custom campaigns, and programmatically add prospects to personalized multi-step email sequences.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering an Apollo developer account and generating API access credentials.
    *   Querying the Apollo database via REST APIs to search for companies based on industry vertical (SaaS/Software).
    *   Extracting profile records of target decision-makers (CTOs, VPs of Engineering, IT Directors).
    *   Fetching and validating email status fields (`verified`, `guessed`, `unverified`).
    *   Adding qualified contact IDs programmatically to pre-configured email sequences.
    *   Configuring webhook notifications to trigger alerts when emails are opened or replied to.
    *   Implementing credit check parameters to avoid budget exhaustions.
*   **Out of Scope:**
    *   Sending emails directly using custom SMTP routing configurations outside of Apollo.
    *   Designing email message body copy within the programmatic script (handled within Apollo Sequencer templates).
    *   Integrating third-party list cleaning/scrubbing engines.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to Postman, cURL, or a workflow automation platform (n8n).
*   A valid email address to complete Apollo platform registration.
*   An active Google or Microsoft email account connected to Apollo to send sequence messages.
*   Basic familiarity with JSON schemas, POST requests, and parameters filtering.

---

### 4. Functional Requirements

Below are the key functional requirements that the Apollo B2B sales automation exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a free developer account on Apollo and generate an API key. | High |
| **REQ-002** | Mailbox Connection | The trainee shall connect a test Gmail or Outlook account to their Apollo account for sequence delivery. | High |
| **REQ-003** | Company Prospecting | The system shall support querying companies in the "Software" industry with a size filter of "50-200" employees. | High |
| **REQ-004** | Contact Discovery | The system shall search for contacts inside those companies holding specified titles (CTO or VP of Engineering). | High |
| **REQ-005** | Email Extraction | The API response shall retrieve contact profiles with verified corporate email addresses. | High |
| **REQ-006** | Sequence Enrollment | The trainee shall add discovered contact IDs programmatically to an active email outreach campaign. | High |
| **REQ-007** | Sequence Verification | The system shall trigger sequence step runs sending the first email template to the enrolled contact. | High |
| **REQ-008** | Webhook Logging | The system shall send POST notifications to automation servers when target contacts open messages. | Medium |
| **REQ-009** | Credit Checking | The system shall check available credits before sending contact queries to prevent run blocks. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Authentication | Access must validate using either a request header: `X-Api-Key: <APOLLO_API_KEY>` or query parameter: `?api_key=<KEY>`. |
| **TR-002** | REST Endpoints | Outbound runs must invoke: `POST https://api.apollo.io/v1/people/search` and sequence enrollment: `POST https://api.apollo.io/v1/emailer_campaigns/{campaignId}/add_contact_ids`. |
| **TR-003** | Request Filters | The search body must accept JSON inputs mapping: `{"q_organization_domains": [...], "person_titles": [...]}`. |
| **TR-004** | Webhook Response Structure | Webhook logs must deliver JSON containing event labels (`email_open`), timestamp, and the recipient email. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to search databases via API, manage email enrichment states, and enroll contacts in campaigns programmatically. |
| **SDR Team Lead** | Marketing manager | Needs automated pipelines to feeding qualified prospects directly from domain lists into sequence flows. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's connected email client does not trigger spam filters during low-frequency test deliveries.
*   **Assumption 2 (ASM-002):** The sequence templates are pre-configured in the Apollo dashboard before program runs.
*   **Constraint 1 (CON-001):** Free Apollo accounts limit profile extraction searches to a small monthly credit quota.
*   **Constraint 2 (CON-002):** Email deliverability rates drop significantly if domains are cold or lack SPF/DKIM verification.
