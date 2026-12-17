# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 11: Database Design for Automation (SQLite, PostgreSQL & MySQL)

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_11/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 11: Database Design for Automation Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Enterprise Automation Engineers, Database Administrators, Backend Developers |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Master relational database operations, ACID transaction integrity, and schema management in n8n across SQLite, PostgreSQL, and MySQL. Trainees will construct an enterprise order transaction pipeline: initializing relational schemas with foreign key constraints, executing parameterized SQL inserts to prevent SQL injection vulnerabilities, performing atomic multi-table inserts (Order Header + Order Line Items), handling transaction rollbacks upon balance constraints, and executing high-performance indexed queries.

#### 2.2 Learning Scope
* **In Scope:**
  * Relational schema initialization (DDL: `CREATE TABLE`, `FOREIGN KEY`, `INDEXES`).
  * Parameterized SQL query execution (`$1, $2` / `?` binding) to eliminate SQL injection risks.
  * Relational parent-child transactional writes (Order Header $\rightarrow$ Order Items).
  * Enforcing balance and inventory integrity constraints.
  * Building an in-n8n SQLite/In-Memory database simulator so students without external database containers can execute 100% of the workflow.
* **Out of Scope:**
  * Live multi-terabyte database cluster failover (e.g. Patroni / AWS Aurora Multi-AZ).
  * Direct binary WAL replication configuration.

---

### 3. Target Audience Requirements (Pre-requisites)
* Familiarity with SQL syntax (`SELECT`, `INSERT`, `UPDATE`, `JOIN`, `FOREIGN KEY`).
* Understanding of database transaction principles (Atomicity, Consistency, Isolation, Durability).
* A running n8n instance (v1.0+).

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Schema DDL | Initialize relational tables (`orders`, `order_items`, `customers`) with proper data types, constraints, and indexes. | High |
| **FR-002** | Parameterization | All SQL queries must use parameterized value placeholders rather than raw string interpolation. | High |
| **FR-003** | Parent Record Insert | Insert an Order Header record and return the generated primary key `order_id`. | High |
| **FR-004** | Child Batch Insert | Insert associated line items referencing the parent `order_id` as a foreign key. | High |
| **FR-005** | Integrity Check | Verify customer balance before deducting funds; abort and rollback if balance is insufficient. | High |
| **FR-006** | Relational Query | Execute an indexed `JOIN` query to retrieve the fully assembled order with line items. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Database Engines | Compatible with SQLite, PostgreSQL 14+, or MySQL 8.0. |
| **TR-002** | Injection Guard | Strict parameterized syntax (`$1, $2` or parameterized arrays). |
| **TR-003** | Mock SQL Service | In-n8n SQLite or in-memory transactional mock engine. |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **Lead Database Architect** | Data Integrity Officer | Zero orphaned child records, strict foreign key constraints, and SQL injection protection. |
| **FinOps Administrator** | Ledger Auditor | Accurate audit trail linking payments to customer accounts without balance discrepancies. |

---

### 7. Assumptions & Constraints
* **ASM-001**: SQLite is ideal for local rapid prototyping; PostgreSQL is the standard for production.
* **CON-001**: Raw string concatenation in SQL expressions is strictly prohibited.
