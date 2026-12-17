# Requirement Document: Tools Hands-On Course
## Topic 5: Airtable Integration (No-Code Database & Inventory Tracking)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Airtable Integration (No-Code Database & Inventory Tracking) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 15, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through integrating Airtable's relational database capabilities with automated workflow systems. Trainees will register a sandbox Airtable account using temporary email credentials, build a relational database base mapping Products and Suppliers, configure a Personal Access Token (PAT) with granular scopes, execute REST operations to manipulate records (including attachments and linked records), write formula-based filters to query data, and deploy Airtable's native automation webhooks to trigger external flows.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a free Airtable Account and Workspace using a temporary email generated via **Email on Deck** (`emailondeck.com`).
    *   Constructing a base containing two tables: `Inventory` and `Suppliers`, and establishing a relational link (One-to-Many) between them.
    *   Configuring a Personal Access Token (PAT) on Airtable's Developer Hub with scopes `data.records:read` and `data.records:write`.
    *   Creating records with diverse property schemas (Text, Numbers, single select, relational link references, and file attachment arrays).
    *   Querying Airtable records using the `filterByFormula` query parameter.
    *   Setting up Airtable's native **Automations** engine to trigger outbound HTTP webhooks to automation receivers when record statuses change.
*   **Out of Scope:**
    *   Configuring complex OAuth2 web flows (Standard PAT token integration will be used).
    *   Managing Airtable Enterprise Admin controls or advanced SAML user provisioning.
    *   Setting up premium external Sync integrations within Airtable interfaces.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to an API testing tool (Postman) or a workflow automation platform (n8n).
*   A public-facing HTTPS webhook URL (using n8n webhook or an ngrok tunnel pointing to a local workspace) to receive real-time webhook updates from Airtable.
*   Temporary email access via the **Email on Deck** app to complete Airtable registration.
*   A publicly accessible image file URL (hosted on a public domain, such as raw GitHub content or a test site) to test file attachments.

---

### 4. Functional Requirements

Below are the key functional requirements that the Airtable integration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a new Airtable Account using a temporary email address generated via the **Email on Deck** web tool. | High |
| **REQ-002** | Token Provisioning | The trainee shall configure a Personal Access Token (PAT) on Airtable's developer console, extracting the token and assigning scopes `data.records:read` and `data.records:write`. | High |
| **REQ-003** | Base Architecture | The trainee shall construct an Airtable Base containing two tables: `Inventory` and `Suppliers`. | High |
| **REQ-004** | Relational Link | The `Inventory` table shall contain a relational link column connecting each product to a specific supplier ID in the `Suppliers` table. | High |
| **REQ-005** | Record Manipulation | The system shall support programmatically inserting records, populating text fields, numeric values, and single-select tags. | High |
| **REQ-006** | File Attachment | The record payload shall accept attachment arrays containing file names and public image URLs, causing Airtable to download and store the file. | High |
| **REQ-007** | Formula Lookups | The integration shall support searching records using the `filterByFormula` parameter to retrieve rows matching specific logical criteria. | High |
| **REQ-008** | Outbound Webhook | The trainee shall configure an Airtable native automation script that sends a POST webhook request containing record parameters to your workflow engine when a status transitions. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | PAT Bearer Header | All REST requests directed to Airtable must pass the authorization header: `Authorization: Bearer pat.YOUR-SECRET-TOKEN`. |
| **TR-002** | API Routing Scheme | Outbound endpoints must route through Airtable's v0 gateway: `POST https://api.airtable.com/v0/{base_id}/{table_name_or_id}`. |
| **TR-003** | Record Wrapper Structure | Request payloads must wrap fields inside a records array: `{"records": [{"fields": {"Product Name": "...", "Price": 10}}]}`. |
| **TR-004** | Formula Encoding | The `filterByFormula` query string parameter must be URL-encoded (e.g. spaces encoded as `%20`, single quotes as `%27`, and logical operator wrappers correct). |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to structure relational link updates via arrays, parse complex attachment payloads, and query records using URL-encoded formulas. |
| **Inventory Manager** | Business Monitor | Needs to ensure that inventory updates synchronize instantly, handle rate-limit retry blocks correctly, and trigger alerts when stock depletes. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Airtable allows account and workspace creation using temporary domains generated by Email on Deck.
*   **Assumption 2 (ASM-002):** The trainee's workspace has access to public images for testing attachments.
*   **Constraint 1 (CON-001):** Airtable enforces a strict rate limit of **5 requests per second per base**. Exceeding this returns an HTTP `429 Too Many Requests` status, which locks further API requests for 30 seconds.
*   **Constraint 2 (CON-002):** Attachments passed via the API must be public HTTP/HTTPS URLs. Private or authenticated URLs will cause Airtable's file downloader to fail.
*   **Constraint 3 (CON-003):** Relational link properties require passing the exact alphanumeric Record ID (e.g. `rec123abc456`) in an array, rather than matching text strings.
