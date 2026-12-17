# Requirement Document: Microsoft AI Builder Level 2
## Topic 1: Intelligent Accounts Payable Automation

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Intelligent Accounts Payable Automation |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate, multi-tier **Accounts Payable (AP) Automation Solution** that ingests vendor invoice PDFs from a dedicated SharePoint intake repository, extracts header and multi-line item details using the prebuilt **AI Builder Invoice Processing model**, performs multi-point mathematical validation, verifies supplier registration in Microsoft Dataverse, conditionally branches between **Straight-Through Processing (STP)** ($\le \$5,000$) and **Microsoft Teams Adaptive Card Approvals** ($> \$5,000$), and updates corporate ledgers in SharePoint and Dataverse while notifying stakeholders via Outlook and Teams.

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint Online document library `/AccountsPayable/Intake/`.
  * Invoking AI Builder **Extract information from invoices** (Prebuilt Model).
  * Reconciling invoice mathematical integrity: `SubTotal + TotalTax == InvoiceTotal`.
  * Querying Dataverse table `cr001_VendorMaster` to validate active supplier status.
  * Conditional branching: Auto-approval for clean invoices $\le \$5,000$; Interactive Teams Adaptive Card for high-value orders ($> \$5,000$) or low-confidence extractions ($< 0.85$).
  * Persisting validated records to Dataverse table `cr001_APLedger` and SharePoint list `AP_Invoice_Archive`.
  * Appending extracted line items into Excel Online table `InvoiceLineItems`.
  * Dispatching branded email notifications to vendors and alerting finance channels in Teams.
* **Out of Scope:**
  * Direct bidirectional SAP ERP REST API socket synchronization.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse provisioned.
* SharePoint Online site with document library `/AccountsPayable/Intake/` and tracking list `AP_Invoice_Archive`.
* AI Builder capacity credits allocated.
* Office 365 Outlook and Microsoft Teams connections authorized.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-101** | Straight-Through Processing (STP) | Routine low-risk invoices ($\le $5,000) must process autonomously without human touch to eliminate accounts payable bottlenecks. | Critical |
| **BRD-102** | High-Value Financial Governance | Any disbursement exceeding $5,000 requires explicit digital sign-off from a finance manager via Teams. | Critical |
| **BRD-103** | Supplier Identity Verification | Invoices from unregistered or suspended vendors must be flagged immediately for fraud prevention. | High |
| **BRD-104** | Line-Item Auditability | Individual line items (quantities, unit costs, descriptions) must be indexed into an Excel ledger for cost accounting. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-101** | Multi-Point Integrity Guardrail | Automatically verifies that extracted subtotal + tax equals total amount before ledger commitment. | High |
| **PRD-102** | Interactive Teams Approval Card | Approvers can review invoice details and vendor status directly inside Teams without opening accounting portals. | High |
| **PRD-103** | Multi-System Ledger Synchronization | Updates Dataverse relational tables, SharePoint lists, and Excel workbooks simultaneously. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-101:** Trigger: SharePoint *When a file is created (properties only)* on `/AccountsPayable/Intake/`.
* **FR-102:** Action: SharePoint *Get file content* retrieves binary PDF stream.
* **FR-103:** Action: AI Builder *Extract information from invoices* parses PDF document.
* **FR-104:** Action: Dataverse *List rows* checks if `cr001_VendorMaster` contains matching `cr001_VendorName`.
* **FR-105:** Condition: If `InvoiceTotal <= 5000` AND `Confidence >= 0.85` AND `Math Check Passes` AND `Vendor is Registered`:
  * Branch Yes: Auto-approve $ightarrow$ Write to Dataverse `cr001_APLedger` (Status: `Auto-Approved`) $ightarrow$ Email vendor.
  * Branch No: Trigger Teams *Post adaptive card and wait for a response* to finance manager $ightarrow$ Record outcome.
* **FR-106:** Loop: *Apply to each* line item $ightarrow$ Excel Online *Add a row into a table*.

#### 6.2 Non-Functional Requirements
* **NFR-101 (Throughput):** End-to-end straight-through flow execution must complete in $< 12$ seconds.
* **NFR-102 (Security):** Secure Inputs and Secure Outputs must be enabled on AI Builder and Dataverse cards.