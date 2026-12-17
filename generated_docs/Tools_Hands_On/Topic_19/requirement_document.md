# Requirement Document: Tools Hands-On Course
## Topic 19: Firecrawl Integration (Web Crawling & AI Structured Extraction)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 19 - Firecrawl Integration (Web Crawling & AI Structured Extraction) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building an automated Knowledge Base Sourcing Agent. Trainees will integrate Firecrawl's scraping and crawling platform, execute asynchronous site crawls programmatically via REST APIs, parse raw HTML pages to extract clean main text while stripping navigation menus, convert page outputs into structured AI-ready Markdown, retrieve structured JSON metadata datasets, and format payloads to feed RAG (Retrieval-Augmented Generation) pipeline vector indexers.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a Firecrawl account and generating developer API keys.
    *   Triggering asynchronous crawling jobs programmatically for target domains.
    *   Configuring crawl limits: page counts, URL match filters, and maximum crawler depth.
    *   Extracting page content into clean, semantic Markdown formats (omitting headers, footers, scripts).
    *   Retrieving structured JSON metadata properties (page titles, descriptions, source URLs).
    *   Listening to webhook completion triggers (`crawl.completed`).
    *   Structuring n8n workflows to fetch and chunk crawled text blocks for vector database ingestion.
*   **Out of Scope:**
    *   Implementing custom semantic text chunking algorithms inside the scraping script (handled via n8n/Python).
    *   Bypassing strict enterprise anti-bot gateways (like Cloudflare Turnstile blocks).
    *   Configuring local vector database indexing models (e.g. Pinecone endpoints).

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to Postman, cURL, or a workflow automation platform (n8n).
*   A valid email address to complete Firecrawl platform registration.
*   Basic understanding of REST request structures, JSON lists, and text parsing methods.

---

### 4. Functional Requirements

Below are the key functional requirements that the Firecrawl crawling exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a developer account on Firecrawl and locate their API token. | High |
| **REQ-002** | Health Verification | The trainee shall confirm credential health and plan limits via API checks. | High |
| **REQ-003** | Crawl Initiation | The trainee shall trigger an asynchronous crawl task for target documentation sites via POST request. | High |
| **REQ-004** | Limit Configuration | The system shall accept crawl limits (e.g. max page limit = 5, max depth = 2). | High |
| **REQ-005** | HTML Cleaning | The crawler engine shall strip HTML page layouts, navigation lists, and footer links. | High |
| **REQ-006** | Markdown Conversion | The crawler engine shall convert remaining text headers and tables into clean Markdown format. | High |
| **REQ-007** | Metadata Extraction | The API response shall include structured metadata JSON (page title, description, URL). | High |
| **REQ-008** | Webhook Completion Hook | The platform shall post a completion status payload to the registered webhook URL when runs finish. | High |
| **REQ-009** | Rate-Limit Handling | The workflow must incorporate retries with exponential backoffs to manage 429 rate limit triggers. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Authentication | Access must validate using standard token headers: `Authorization: Bearer <FIRECRAWL_API_KEY>`. |
| **TR-002** | REST Endpoints | Outbound tasks must invoke: `POST https://api.firecrawl.dev/v1/crawl` and status queries: `GET https://api.firecrawl.dev/v1/crawl/{crawlId}`. |
| **TR-003** | Request Body Structure | The crawl request must accept parameter: `{"url": "string", "crawlerOptions": {"limit": 5}}`. |
| **TR-004** | Markdown Output Schema | Page results must deliver JSON lists: `[{"markdown": "# header\ncontent", "metadata": {"title": "page"}}]`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to crawl sites asynchronously, strip layouts, convert HTML to clean Markdown, and structure data for vector databases. |
| **AI Systems Engineer** | RAG developer | Needs a clean, automated source of structured markdown docs to index into vector stores for AI chatbot retrieval. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Target documentation pages are public and do not require authenticated user logins to view.
*   **Assumption 2 (ASM-002):** The trainee's API key has active crawling credits available.
*   **Constraint 1 (CON-001):** Free account trials restrict crawler rates and enforce small monthly limits on page extractions.
*   **Constraint 2 (CON-002):** Crawling complex, dynamically-rendered SPAs can take longer and may return incomplete pages if Javascript execution times out.
