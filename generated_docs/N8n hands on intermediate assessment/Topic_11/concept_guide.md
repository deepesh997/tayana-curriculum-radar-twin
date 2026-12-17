# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 11: Database Design for Automation (SQLite, PostgreSQL & MySQL)

### 🗺️ Document Navigation
**Concept Guide** | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/test_plan.md)

---

### 1. Relational Databases in Enterprise Automation

While SaaS tools offer flexible APIs, the definitive source of truth in enterprise architectures remains the **Relational Database Management System (RDBMS)**. Relational databases enforce structural integrity that document stores and spreadsheets cannot guarantee:
* **ACID Transactions:** Ensures either all operations succeed or none do (no half-saved orders).
* **Foreign Key Constraints:** Prevents orphaned records (e.g. order items without an order).
* **Indexing:** Enables sub-millisecond lookups across millions of rows.

---

### 2. The Danger of SQL Injection in Workflow Engines

A catastrophic anti-pattern in automation is constructing SQL queries via string interpolation:
```sql
-- DANGEROUS / VULNERABLE ANTI-PATTERN:
SELECT * FROM users WHERE email = '{{ $json.email }}';
```
If a malicious user submits `test@example.com' OR '1'='1`, your database is exposed.

**The Production Standard:** Always use **Parameterized Queries**:
```sql
-- SECURE PRODUCTION PATTERN:
SELECT * FROM users WHERE email = $1;
-- n8n binds the parameter securely through the driver layer.
```

---

### 3. Parent-Child Relational Insert Pattern

```text
[Incoming Order] ──> [Insert Parent (orders)] ──> [Extract generated order_id]
                                                              │
                                                              ▼
                                            [Batch Insert Children (order_items)]
                                            (Each child references order_id)
                                                              │
                                                              ▼
                                                [Update Customer Account]
```

1. **Insert Parent:** Writes to `orders` table; database returns newly generated `order_id` (e.g. `RETURNING order_id` in Postgres or `lastID` in SQLite).
2. **Transform Children:** The child line items array is mapped to inject the parent `order_id` into every row.
3. **Insert Children:** Batch inserts all line items referencing the foreign key.

> [!NOTE]
> **Key Takeaways**
> * Never concatenate user inputs into SQL strings; always use parameterized bindings.
> * Always retrieve the generated parent primary key before inserting child records.
> * Maintain foreign key constraints to prevent orphaned operational records.
