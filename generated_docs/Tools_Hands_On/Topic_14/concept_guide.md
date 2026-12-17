# Concept Guide: Tools Hands-On Course
## Topic 14: PostgreSQL Database Integration (SQL & Database Operations)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/test_plan.md)

---

This concept guide details relational database models, entity relationships, query optimizations, and transactional safety guidelines.

---

### 1. Entity-Relationship Diagram (ERD)
The AI Automation Platform schema tracks users, workflows, tasks, chat histories, leads, and analytics.

```mermaid
erDiagram
    USERS {
        int id PK
        string username
        string email
        timestamp created_at
    }
    WORKFLOWS {
        int id PK
        int user_id FK
        string name
        boolean active
    }
    TASKS {
        int id PK
        int workflow_id FK
        string name
        string status
    }
    CHAT_HISTORY {
        int id PK
        int user_id FK
        string message
        string response
    }
    LEADS {
        int id PK
        int user_id FK
        string email
        string company
    }
    ANALYTICS {
        int id PK
        int workflow_id FK
        int executions_count
    }

    USERS ||--o{ WORKFLOWS : "owns"
    USERS ||--o{ CHAT_HISTORY : "sends"
    USERS ||--o{ LEADS : "prospects"
    WORKFLOWS ||--o{ TASKS : "executes"
    WORKFLOWS ||--o{ ANALYTICS : "tracks"
```

---

### 2. Core Concepts & Definitions

#### 2.1 Relational Database Principles
Relational databases organize data into rows and columns inside Tables. They ensure data accuracy through:
*   **Primary Key (PK):** A unique identifier for each row (e.g. user ID).
*   **Foreign Key (FK):** A column that references the primary key of another table, establishing a relationship (e.g. `user_id` in the `workflows` table).
*   **Referential Integrity:** Enforces that you cannot create a record with an invalid foreign key or delete a primary key record that is referenced elsewhere.

#### 2.2 SQL Query Categories
*   **Data Definition Language (DDL):** Commands that define and modify the database structure (`CREATE`, `ALTER`, `DROP`).
*   **Data Manipulation Language (DML):** Commands that manage data within the tables (`INSERT`, `UPDATE`, `DELETE`).
*   **Data Query Language (DQL):** Commands used to retrieve data (`SELECT`).

#### 2.3 SQL Joins
Joins combine columns from multiple tables based on related values:
*   **`INNER JOIN`:** Returns rows only when there is a match in both tables.
*   **`LEFT JOIN`:** Returns all rows from the left table, and matching rows from the right table. If no match exists, NULL values are returned.

#### 2.4 Database Indexing
Indexes are lookup tables used by the query planner to locate rows quickly without scanning the entire table.
*   **B-Tree Indexes:** The default index type. Great for equality and range queries.
*   **Index Overhead:** Indexes speed up reads (`SELECT`), but slow down writes (`INSERT`, `UPDATE`, `DELETE`) because the index must be updated as well.

#### 2.5 ACID Transactions
A transaction is a group of SQL queries executed as a single unit of work. Transactions must satisfy **ACID** properties:
*   **Atomicity:** All queries succeed, or the entire transaction fails and rolls back.
*   **Consistency:** The database transitions from one valid state to another.
*   **Isolation:** Concurrent transactions do not interfere with each other.
*   **Durability:** Once committed, changes are saved permanently, even during a system crash.

---

### 3. SQL Payload Structuring
Standard formats for database DDL statements:

#### 3.1 DDL Schema (SQL)
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE workflows (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    active BOOLEAN DEFAULT TRUE
);
```

#### 3.2 DQL Joined Query
```sql
SELECT u.username, w.name AS workflow_name, a.executions_count
FROM users u
INNER JOIN workflows w ON u.id = w.user_id
LEFT JOIN analytics a ON w.id = a.workflow_id;
```
