# Requirement Document: Tools Hands-On Course
## Topic 9: Apify Integration (Web Scraping & Actor Automation)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Apify Integration (Instagram Lead Scraping & Enrichment Scenario) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building a multi-stage web scraping and profile enrichment pipeline using Apify Actors. Trainees will establish developer access to Apify, set up two distinct Actors—the **Instagram Hashtag Scraper** and the **Instagram Profile Scraper**—and configure an automation flow to extract poster profiles matching a specific keyword/hashtag, and then automatically query the Profile Scraper to enrich the leads with biographies, email addresses, and metrics.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering an Apify developer account and extracting the API Personal Token.
    *   Configuring an Instagram Hashtag Scraper task to collect posts by keyword/hashtag (e.g. `#growthmarketing`).
    *   Extracting usernames programmatically from the initial post datasets.
    *   Configuring an Instagram Profile Scraper task to enrich targets (fetching follower count, biography, category, and public business email).
    *   Linking the two scraper stages using webhooks and an external automation tool (n8n or Postman loop).
    *   Handling rate limits (429) and cookie session expirations safely.
*   **Out of Scope:**
    *   Scraping private Instagram accounts that require approval or following.
    *   Bypassing Instagram login verification blockages via custom visual solvers.
    *   Building automated comment/outreach bots directly within Instagram.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to Postman, cURL, or a workflow automation platform (n8n).
*   A valid email address to complete Apify platform registration.
*   An active webhook receiver url (e.g., n8n webhook trigger) to link the scraping stages.
*   Basic familiarity with JSON structures, array parsing, and REST HTTP request headers.

---

### 4. Functional Requirements

Below are the key functional requirements that the Apify Instagram scraping exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a free developer account on Apify and extract their Personal API Token. | High |
| **REQ-002** | Scraper Task 1 Setup | The trainee shall create a task from the **Instagram Hashtag Scraper** Actor to scrape posts by hashtag. | High |
| **REQ-003** | Username Extraction | The automation workflow shall parse the post dataset JSON to extract the list of unique poster `ownerUsername` fields. | High |
| **REQ-004** | Scraper Task 2 Setup | The trainee shall configure a task from the **Instagram Profile Scraper** Actor to fetch profile metadata. | High |
| **REQ-005** | Chained Trigger | The system shall support programmatically triggering Task 2 using the extracted usernames from Task 1. | High |
| **REQ-006** | Webhook Notification | Task 1 shall trigger a webhook POST request to the automation platform upon run completion. | High |
| **REQ-007** | Enrichment Parsing | The workflow shall parse the final profile dataset to extract follower counts, biographies, and contact details. | High |
| **REQ-008** | Session Management | The configuration must include session cookies (`sessionid`) configurations to authenticate the automated requests. | Medium |
| **REQ-009** | Rate-Limit Handling | The workflow must incorporate retries with exponential backoffs to manage 429 rate limit triggers. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Authentication | Access must use the standard token-based header format: `Authorization: Bearer <APIFY_API_TOKEN>`. |
| **TR-002** | REST Endpoints | Outbound runs must invoke: `POST https://api.apify.com/v2/actor-tasks/{taskId}/runs` and dataset queries: `GET https://api.apify.com/v2/datasets/{datasetId}/items`. |
| **TR-003** | Webhook Hook Filter | The task integration must listen for the completion event: `ACTOR_RUN.SUCCEEDED` to trigger n8n processing. |
| **TR-004** | Profile Scraper Inputs | Task 2 request body must accept a JSON list of usernames matching: `{"usernames": ["user1", "user2"]}`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to link multiple cloud scraping agents, handle parameters handover, and enrich leads programmatically. |
| **Growth Marketer** | Lead Prospector | Needs automated systems to discover active profiles in niche hashtags and retrieve email contacts for outreach. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Instagram posts retrieved contain public poster usernames that are readable by scraping agents.
*   **Assumption 2 (ASM-002):** The trainee has configured an active automation pipeline (n8n or Postman loop) to connect the two stages.
*   **Constraint 1 (CON-001):** Instagram enforces strict request blockages; session cookies must be periodically updated to prevent 401/403 authorization failures.
*   **Constraint 2 (CON-002):** Free-tier execution credits allow running small test crawls (e.g. 10 posts and 10 profiles) before depletion.
