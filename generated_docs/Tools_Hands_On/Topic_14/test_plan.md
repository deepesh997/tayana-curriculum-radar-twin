# Test Plan: Tools Hands-On Course
## Topic 14: PostgreSQL Database Integration (SQL & Database Operations)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_14/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's PostgreSQL database configuration is correct, supports CRUD queries, executes JOINs, utilizes indexes, and runs transactions safely.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify database connection health.
*   **Test Case 2 (TC-002):** Verify DDL table schema execution.
*   **Test Case 3 (TC-003):** Verify DDL primary and foreign key constraints.
*   **Test Case 4 (TC-004):** Verify DML data insertions (CRUD operations).
*   **Test Case 5 (TC-005):** Verify table JOIN performance.
*   **Test Case 6 (TC-006):** Verify performance index speeds.
*   **Test Case 7 (TC-007):** Verify transaction rollbacks on errors.
*   **Test Case 8 (TC-008):** Verify n8n write node integrations.

---

### 2. Detailed Test Cases

#### TC-001: Connection Verification
*   **Description:** Validate connection using connection URI configurations.
*   **Preconditions:** Database server online.
*   **Execution Steps:**
    1. Enter the URI connection string in pgAdmin or your SQL client.
    2. Click Test Connection.
*   **Expected Result:** Connection is established successfully.

#### TC-002: Referential Integrity Check
*   **Description:** Confirm that foreign key constraints prevent orphaned records.
*   **Preconditions:** Tables created.
*   **Execution Steps:**
    1. Attempt to insert a workflow record with an invalid `user_id` (e.g. `999`).
    2. Inspect output error.
*   **Expected Result:** Database rejects insertion with a foreign key violation error.

#### TC-003: Table JOIN Check
*   **Description:** Confirm that joins aggregate data correctly across tables.
*   **Preconditions:** Tables populated.
*   **Execution Steps:**
    1. Run the SELECT JOIN query from Step 5.
    2. Verify output columns.
*   **Expected Result:** Query returns matching records with usernames and workflow names.

#### TC-004: Transaction Rollback Check
*   **Description:** Verify that failing queries inside a transaction revert all changes.
*   **Preconditions:** Database connected.
*   **Execution Steps:**
    1. Execute a transaction block where the first query succeeds but the second fails.
    2. Run `ROLLBACK;`.
    3. Query the table modified in the first query.
*   **Expected Result:** The table remains unchanged; no records from the transaction are saved.

#### TC-005: Index Performance check
*   **Description:** Verify that query execution times decrease when using indexes.
*   **Preconditions:** Index idx_users_email is created.
*   **Execution Steps:**
    1. Run: `EXPLAIN ANALYZE SELECT * FROM users WHERE email = 'john@example.com';`.
    2. Check the output scan type.
*   **Expected Result:** The query planner performs an **Index Scan** rather than a **Seq Scan** (Sequential Table Scan).
