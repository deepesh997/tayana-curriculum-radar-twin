# Concept Guide: Tools Hands-On Course
## Topic 6: Supabase Integration (Modern Backend, Database, & User Management)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_6/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_6/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_6/test_plan.md)

---

This concept guide explores the technical architecture of Supabase, focusing on PostgreSQL schema definitions, API credential headers, Row-Level Security policies, database webhooks, and object storage buckets.

---

### 1. Supabase Architecture and Credential Model
Supabase abstracts a standard PostgreSQL database into a suite of modern developer APIs.

```mermaid
graph TD
    Client[API Client / Automation Engine] --> WebGateway[Kong API Gateway]
    WebGateway -->|Database Queries| REST[PostgREST Engine]
    WebGateway -->|Storage Bucket API| Storage[Storage Service]
    REST --> DB[(PostgreSQL Database)]
    Storage --> S3[(Object Storage)]
    DB -->|Trigger Event pg_net| Webhook[External Webhook URL]
```

#### 1.1 Credential Keys
*   **Project API URL:** The base endpoint for your project, formatted as: `https://<PROJECT_REF>.supabase.co`.
*   **Anon Public Key (`anon`):** A public token used for client-side queries. Subject to Row-Level Security policies.
*   **Service Role Key (`service_role`):** A private administrator token. **Warning:** This key bypasses all Row-Level Security (RLS) policies. It should only be used in secure backend environments.

#### 1.2 Authorization Headers
REST operations require two headers:
```http
apikey: YOUR_ANON_OR_SERVICE_KEY
Authorization: Bearer YOUR_ANON_OR_SERVICE_KEY
```

---

### 2. Row-Level Security (RLS) & Policies
By default, PostgreSQL tables allow anyone with database access to read and write rows. Supabase secures this using **Row-Level Security (RLS)**.

*   When RLS is active on a table, all queries executed using the `anon` key are evaluated against SQL **Policies**. If no policy grants access, the request is rejected with an empty response or authorization error.
*   **RLS Toggle DDL:**
    ```sql
    ALTER TABLE table_name ENABLE ROW LEVEL SECURITY;
    ```
*   **SQL Policy Structure:**
    A policy defines an expression that must resolve to `true` for a query to succeed:
    ```sql
    CREATE POLICY "Allow public read access" 
    ON table_name FOR SELECT 
    USING (true);
    ```
    This policy permits all SELECT requests using the `anon` key to succeed.

---

### 3. Database Webhooks (pg-net Triggers)
Supabase utilizes the `pg_net` PostgreSQL extension to enable database changes to trigger outbound webhooks.

*   When a row is created, updated, or deleted, a database trigger calls the pg-net extension to execute an HTTP POST request to your workflow URL.
*   **Webhook Payload Structure:**
    ```json
    {
      "type": "INSERT",
      "table": "tasks",
      "schema": "public",
      "record": {
        "id": 105,
        "title": "Build integration",
        "created_at": "2026-07-15T12:00:00Z"
      },
      "old_record": null
    }
    ```
    *   `type`: The SQL operation (`INSERT`, `UPDATE`, `DELETE`).
    *   `record`: The new fields written.
    *   `old_record`: The previous fields (populated during `UPDATE` or `DELETE`).

---

### 4. Storage Buckets & File Lifecycles
Supabase Storage lets you store large files (images, PDFs, documents) in buckets.

*   **Bucket Privacy Profiles:**
    *   **Public Buckets:** Anyone can download files if they know the URL:
        `https://<PROJECT_REF>.supabase.co/storage/v1/object/public/<BUCKET>/<FILE_PATH>`
    *   **Private Buckets:** Downloads require authorization headers or temporary Signed URLs.
*   **Upload API Endpoint:**
    Files are uploaded by executing a POST request containing raw binary file streams to the storage endpoint:
    `POST https://<PROJECT_REF>.supabase.co/storage/v1/object/<BUCKET>/<FILE_PATH>`
