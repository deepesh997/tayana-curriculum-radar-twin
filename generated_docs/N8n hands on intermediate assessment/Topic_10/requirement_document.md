# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 10: Operational Data Management with Google Sheets

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Topic 10: Operational Data Management with Google Sheets Requirement Document |
| **Course** | N8N Hands-On Intermediate Assessment |
| **Target Audience** | Business Operations Managers, Automation Developers, Inventory Analysts |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | 2026-10-15 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Design and implement a bidirectional inventory and operational tracking pipeline in n8n using Google Sheets (or an equivalent zero-blocker mock spreadsheet API). Trainees will build a complete order fulfillment sync: querying current warehouse inventory from a spreadsheet, verifying stock availability, calculating revised inventory levels, updating existing inventory rows, appending new sales order transactions to a ledger sheet, detecting low-stock thresholds to trigger automated vendor reorder notifications, and updating daily revenue KPI aggregates.

#### 2.2 Learning Scope
* **In Scope:**
  * Reading, updating, and appending spreadsheet rows using structured tabular keys.
  * Stock reconciliation and inventory deduction logic inside Code nodes.
  * Conditional branching for stockouts and low-inventory thresholds (`stock < reorderLevel`).
  * Appending transactional logs to an audit sheet without overwriting existing historical data.
  * Providing a zero-blocker mock Google Sheets API simulator so learners without Google Cloud Service Accounts can execute 100% of the workflow.
* **Out of Scope:**
  * Configuring Google Cloud OAuth Consent screens or billing accounts.
  * Live physical barcode scanner hardware integration.

---

### 3. Target Audience Requirements (Pre-requisites)
* Familiarity with spreadsheet structures (columns, rows, cell references, sheets/tabs).
* Basic understanding of inventory accounting (on-hand stock, reorder point).
* A running n8n instance (v1.0+).

---

### 4. Functional Requirements

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Inventory Lookup | Query the `Inventory` sheet to find the current stock and reorder point for an incoming order SKU. | High |
| **FR-002** | Availability Check | Verify `stockAvailable >= orderQuantity`. If insufficient, reject the order and halt processing. | High |
| **FR-003** | Stock Deduction | Calculate `newStock = stockAvailable - orderQuantity` and update the matching row in the `Inventory` sheet. | High |
| **FR-004** | Order Logging | Append a new row to the `Orders` ledger sheet recording `orderId`, `sku`, `quantity`, `totalPrice`, and timestamp. | High |
| **FR-005** | Reorder Alerting | If `newStock <= reorderPoint`, construct and trigger a low-stock reorder notification for procurement. | High |
| **FR-006** | KPI Update | Update the summary cell on the `Dashboard` sheet reflecting total daily revenue processed. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Inventory Columns | `SKU`, `ItemName`, `StockOnHand`, `ReorderPoint`, `UnitPrice`. |
| **TR-002** | Orders Columns | `OrderID`, `CustomerEmail`, `SKU`, `Quantity`, `TotalPrice`, `FulfilledAt`. |
| **TR-003** | Mock Sheets API | Local in-n8n mock server mimicking Google Sheets REST API endpoints (`GET /rows`, `PUT /rows/:id`, `POST /rows`). |

---

### 6. Stakeholders and Personas

| Persona/Stakeholder | Role | Need |
| :--- | :--- | :--- |
| **Warehouse Operations Lead** | Inventory Custodian | Real-time stock counts that match physical shelf inventory; instant alerts before stockouts occur. |
| **E-Commerce Manager** | Sales Owner | Seamless order logging into operational spreadsheets without manual data entry. |

---

### 7. Assumptions & Constraints
* **ASM-001**: SKUs are unique identifiers in the inventory table.
* **CON-001**: Concurrent order transactions must execute sequentially or with locks to prevent overselling race conditions.
