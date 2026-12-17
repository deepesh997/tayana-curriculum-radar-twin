# Requirement Document: Tools Hands-On Course
## Topic 10: Phantombuster Integration (LinkedIn Outreach Automation)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - Phantombuster Integration (LinkedIn Outreach Automation) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building an automated, safe LinkedIn lead prospecting and outreach pipeline. Trainees will register developer keys, configure three distinct Phantoms (LinkedIn Search Export, LinkedIn Profile Scraper, and LinkedIn Network Booster), execute run container launches programmatically using REST endpoints, parse output files, and implement webhook notifications.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a Phantombuster account and retrieving the API key.
    *   Extracting the `li_at` session cookie from the browser to authenticate automated browser agents.
    *   Setting up the **LinkedIn Search Export Phantom** to harvest search result URLs for "HR Manager".
    *   Setting up the **LinkedIn Profile Scraper Phantom** to extract names, emails, and company details.
    *   Setting up the **LinkedIn Network Booster Phantom** to send personalized invite messages utilizing EJS tags (e.g. `#firstName#`, `#company#`).
    *   Invoking Phantom executions programmatically via POST REST endpoints.
    *   Integrating and testing completion webhooks to update Google Sheets.
    *   Implementing safety guidelines (delay limits, execution throttling) to protect the LinkedIn profile.
*   **Out of Scope:**
    *   Circumventing weekly invitation limits enforced directly by LinkedIn.
    *   Bypassing security checkpoints (email verification codes or phone verification blocks).
    *   Scraping profiles outside the user's 3rd-degree network.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to Postman, cURL, or a workflow automation platform (n8n).
*   An active LinkedIn account to retrieve session cookies and verify connection invites.
*   The Phantombuster Chrome extension installed.
*   Basic understanding of REST request headers, query limits, and JSON arrays.

---

### 4. Functional Requirements

Below are the key functional requirements that the Phantombuster LinkedIn outreach exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Provisioning | The trainee shall register a free trial account on Phantombuster and retrieve their API key. | High |
| **REQ-002** | Session Cookie Setup | The configuration shall retrieve and store the active `li_at` browser cookie to authorize LinkedIn agents. | High |
| **REQ-003** | Search Harvesting | The system shall execute the Search Export Phantom using the query "HR Manager" and save profile links. | High |
| **REQ-004** | Profile Extraction | The system shall crawl individual profile URLs to extract the first name, last name, biography, and current company name. | High |
| **REQ-005** | Outreach Delivery | The system shall send personalized connection invites using a custom template: `"Hi #firstName#, noticed you manage HR at #company#. Let's connect!"` | High |
| **REQ-006** | REST Trigger Launch | The trainee shall programmatically launch a specific Phantom run using the container trigger API. | High |
| **REQ-007** | Webhook Notification | The Phantombuster runner shall post a payload upon successful container completion containing result file links. | High |
| **REQ-008** | Pacing & Safety limits | The system configuration shall enforce safety limits, restricted to 80 scrapes and 20 invites daily. | High |
| **REQ-009** | Rate-Limit Handling | The workflow must incorporate retries with exponential backoffs to manage 429 rate limit triggers. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Authentication | Access must use the custom header key format: `X-Phantombuster-Key: <PHANTOMBUSTER_API_KEY>`. |
| **TR-002** | REST Endpoints | Outbound runs must invoke: `POST https://api.phantombuster.com/v1/agent/{agentId}/launch` and query results: `GET https://api.phantombuster.com/v1/agent/{agentId}`. |
| **TR-003** | Custom Variables | The message template must use Phantombuster native EJS brackets matching: `#firstName#` and `#company#` derived from scraped data columns. |
| **TR-004** | Webhook Payload Format | The webhook must post container metrics including status, execution duration, and the URL to the output JSON/CSV file. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to understand how browser automation engines work, session cookies, rate-limiting, and how to safely orchestrate social API calls. |
| **Recruiter / Marketer** | Operations lead | Needs automated B2B prospecting systems to send personalized connection requests to HR managers without getting banned. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's LinkedIn profile is in good standing and has enough network links to view target profiles.
*   **Assumption 2 (ASM-002):** The `li_at` cookie remains active throughout the duration of the testing cycle.
*   **Constraint 1 (CON-001):** Free Phantombuster trial accounts limit automation run time to 2 hours in total.
*   **Constraint 2 (CON-002):** LinkedIn uses advanced heuristic tracking; running automation without delays or during off-hours can trigger instant account lockouts.
