# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 14: PostgreSQL Database Integration (SQL & Database Operations)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Provision a PostgreSQL Database Instance](#step-1-provision-a-postgresql-database-instance)
*   [Step 2: Connect to the Database via SQL Client](#step-2-connect-to-the-database-via-sql-client)
*   [Step 3: Execute Schema Creation (DDL Scripts)](#step-3-execute-schema-creation-ddl-scripts)
*   [Step 4: Execute Data Insertion (DML Scripts)](#step-4-execute-data-insertion-dml-scripts)
*   [Step 5: Query Relational Data using JOINs](#step-5-query-relational-data-using-joins)
*   [Step 6: Configure Performance Indexing](#step-6-configure-performance-indexing)
*   [Step 7: Configure Database Transaction Blocks](#step-7-configure-database-transaction-blocks)
*   [Step 8: Construct the n8n Database Pipeline](#step-8-construct-the-n8n-database-pipeline)
*   [Step 9: End-to-End Workflow Verification](#step-9-end-to-end-workflow-verification)

---

This step-by-step configuration guide walks you through setting up a PostgreSQL instance, writing table DDL scripts, populating records, running joined queries, configuring performance indexes, and building an automated data pipeline.

---

### Step 1: Provision a PostgreSQL Database Instance
Trainees can use a free cloud hosted database or local server:

1.  Open your browser and navigate to the [Supabase Portal](https://supabase.com/) or [Neon Tech](https://neon.tech/).
2.  Create a project named `AI-Automation-DB`.
3.  Go to the **Database Settings** tab.
4.  Copy your database connection URI string (e.g. `postgresql://postgres:password@ep-cool-water-123.us-east-2.aws.neon.tech/neondb`).

---

### Step 2: Connect to the Database via SQL Client
Log in to your SQL client to execute commands:

1.  Open your SQL client (e.g. DBeaver, pgAdmin, or the Supabase SQL Web Editor).
2.  Create a new connection and paste the URI string.
3.  Test and establish the connection.

---

### Step 3: Execute Schema Creation (DDL Scripts)
Execute these statements to build your platform tables:

```sql
-- 1. Create Users Table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Create Workflows Table
CREATE TABLE workflows (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    active BOOLEAN DEFAULT TRUE
);

-- 3. Create Tasks Table
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    workflow_id INT REFERENCES workflows(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    status VARCHAR(20) CHECK (status IN ('pending', 'running', 'completed', 'failed')) DEFAULT 'pending'
);

-- 4. Create Chat History Table
CREATE TABLE chat_history (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    message TEXT NOT NULL,
    response TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 5. Create Leads Table
CREATE TABLE leads (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE SET NULL,
    email VARCHAR(100) NOT NULL,
    company VARCHAR(100) NOT NULL
);

-- 6. Create Analytics Table
CREATE TABLE analytics (
    id SERIAL PRIMARY KEY,
    workflow_id INT REFERENCES workflows(id) ON DELETE CASCADE,
    executions_count INT DEFAULT 0
);
```

---

### Step 4: Execute Data Insertion (DML Scripts)
Populate the tables with mock records:

```sql
-- Insert Users
INSERT INTO users (username, email) VALUES
('john_doe', 'john@example.com'),
('jane_smith', 'jane@example.com');

-- Insert Workflows
INSERT INTO workflows (user_id, name) VALUES
(1, 'Email Marketing Loop'),
(1, 'Lead Prospecting Crawler'),
(2, 'Slack Notifications Agent');

-- Insert Tasks
INSERT INTO tasks (workflow_id, name, status) VALUES
(1, 'Fetch Unread Emails', 'completed'),
(1, 'Generate AI Response', 'completed'),
(2, 'Scrape LinkedIn Profiles', 'running');

-- Insert Analytics
INSERT INTO analytics (workflow_id, executions_count) VALUES
(1, 150),
(2, 45);
```

---

### Step 5: Query Relational Data using JOINs
Run a query to join tables and analyze workflow executions per user:

```sql
SELECT 
    u.username,
    u.email,
    w.name AS workflow_name,
    COALESCE(a.executions_count, 0) AS total_runs
FROM users u
INNER JOIN workflows w ON u.id = w.user_id
LEFT JOIN analytics a ON w.id = a.workflow_id
ORDER BY total_runs DESC;
```
*Verify that the output displays username columns side-by-side with workflow names and metrics.*

---

### Step 6: Configure Performance Indexing
Accelerate queries by creating indexes:

```sql
-- Speed up lookups by email
CREATE INDEX idx_users_email ON users(email);

-- Speed up foreign key JOIN lookups
CREATE INDEX idx_workflows_user_id ON workflows(user_id);
CREATE INDEX idx_tasks_workflow_id ON tasks(workflow_id);
```

---

### Step 7: Configure Database Transaction Blocks
Wrap related queries in a transaction to ensure all succeed or fail together:

```sql
BEGIN;

-- Add a new user
INSERT INTO users (username, email) VALUES ('sam_wilson', 'sam@example.com');

-- Add a workflow for that new user (assuming new user ID is 3)
INSERT INTO workflows (user_id, name) VALUES (3, 'CRM Sync Daemon');

-- Update analytics default for new workflow
INSERT INTO analytics (workflow_id, executions_count) VALUES (4, 0);

COMMIT;
```
*If any query in the block fails, run `ROLLBACK;` to revert changes.*

---

### Step 8: Construct the n8n Database Pipeline
Connect your database to your workflows:

1.  Open n8n and add a **PostgreSQL Node**.
2.  Set the connection settings using the URI string from Step 1.
3.  Set the operation to **Execute Query**.
4.  In the query editor, paste this insert statement:
    ```sql
    INSERT INTO chat_history (user_id, message, response) VALUES
    (1, '{{ $json.userQuery }}', '{{ $json.botReply }}');
    ```
5.  Activate the n8n workflow.

---

### Step 9: End-to-End Workflow Verification
1.  Send a POST request to your n8n webhook: `{"userQuery": "Hello", "botReply": "Hi there!"}`.
2.  Confirm that the n8n execution runs successfully.
3.  Open your SQL client and run: `SELECT * FROM chat_history ORDER BY id DESC LIMIT 1;`.
4.  Verify that the new record is successfully written to the database.
