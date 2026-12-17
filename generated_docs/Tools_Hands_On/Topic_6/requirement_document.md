# Requirement Document: Tools Hands-On Course
## Topic 6: Supabase Integration (Modern Backend, Database, & User Management)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_6/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_6/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_6/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_6/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Supabase Integration (Modern Backend, Database, & User Management) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 15, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through integrating Supabase's cloud backend platform with workflow automation engines. Trainees will set up a Supabase developer project using temporary credentials, configure PostgreSQL tables via the SQL Console, enforce Row-Level Security (RLS) policies, manage public and private Storage Buckets, upload files programmatically, and build real-time Database Webhook triggers that execute external workflows immediately when records change.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a free Supabase account and workspace using a temporary email address generated via **Email on Deck** (`emailondeck.com`).
    *   Provisioning a new Supabase Project, extracting the API Project URL, anon public key, and service_role secret key.
    *   Creating database tables via the SQL Editor, configuring data types, indexes, and primary key constraints.
    *   Enabling **Row-Level Security (RLS)** and defining SELECT and INSERT policies.
    *   Performing database operations (inserting, selecting, updating records) via the REST PostgREST API.
    *   Creating a Storage Bucket and uploading files via the Storage object API.
    *   Configuring **Database Webhooks** (via trigger events) to dispatch HTTP POST payloads to external webhooks immediately when SQL row inserts occur.
*   **Out of Scope:**
    *   Setting up custom SMTP mail providers or custom SAML configurations.
    *   Managing multi-region database clustering or custom connection pooling configurations.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to an API testing tool (Postman) or a workflow automation platform (n8n).
*   A public-facing HTTPS webhook URL (using n8n webhook or an ngrok tunnel pointing to a local workspace) to receive real-time webhook updates from Supabase.
*   Temporary email access via the **Email on Deck** app to complete Supabase account registration.
*   Basic understanding of SQL syntax (CREATE TABLE, SELECT, INSERT).

---

### 4. Functional Requirements

Below are the key functional requirements that the Supabase integration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The trainee shall register a new Supabase developer account using a temporary email address generated via the **Email on Deck** web tool. | High |
| **REQ-002** | Credential Extraction | The system configuration shall require the extraction of the Project API URL, public Anon key, and private Service Role key. | High |
| **REQ-003** | Postgres Schema | The trainee shall execute custom SQL queries to create a `tasks` table with primary key columns, text parameters, and user association IDs. | High |
| **REQ-004** | Security Policies | The system shall support enabling Row-Level Security (RLS) on the SQL table, blocking anonymous unauthenticated read/write actions. | High |
| **REQ-005** | Policy Definition | The trainee shall construct SQL policies permitting public SELECT reads while restricting INSERT/UPDATE write commands to authenticated requests. | High |
| **REQ-006** | REST DB Actions | The trainee shall insert database records by executing POST requests to the PostgREST API, passing auth headers. | High |
| **REQ-007** | Storage Bucket Upload | The trainee shall create a storage bucket and programmatically upload files using the Storage API, obtaining the public download link. | High |
| **REQ-008** | Database Webhook | The trainee shall configure a Database Webhook that automatically posts a JSON payload to their workflow URL upon task record insertions. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | API Headers Config | All REST queries must include headers: `apikey: <ANON_KEY>` and `Authorization: Bearer <TOKEN>`. |
| **TR-002** | PostgREST Endpoints | Database operations must route to: `POST https://{project_ref}.supabase.co/rest/v1/{table_name}`. |
| **TR-003** | Storage Endpoints | Object storage uploads must route to: `POST https://{project_ref}.supabase.co/storage/v1/object/{bucket}/{file_path}`. |
| **TR-004** | SQL RLS Constraints | Enforcing RLS on SQL tables requires executing: `ALTER TABLE {table_name} ENABLE ROW LEVEL SECURITY;`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to execute SQL queries, establish RLS rules, manage storage buckets, and route database change triggers via webhooks. |
| **Backend Integration Engineer** | Infrastructure admin | Needs to ensure RLS policies secure tenant database partitions, verify webhook latency, and manage file storage configurations safely. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** Supabase allows developer account and project creation using temporary domains generated by Email on Deck.
*   **Assumption 2 (ASM-002):** The trainee's database webhook uses an online workflow engine endpoint reachable from Supabase's cloud network.
*   **Constraint 1 (CON-001):** Free tier projects on Supabase automatically pause after 1 week of API inactivity.
*   **Constraint 2 (CON-002):** Service Role keys (`service_role`) bypass all RLS policies entirely. To verify that RLS is active and works correctly, queries must be executed using the Anon key or an authenticated user token.
*   **Constraint 3 (CON-003):** Database webhooks execute asynchronously via postgres triggers; failed webhook deliveries will not roll back the original SQL database insert transaction.
