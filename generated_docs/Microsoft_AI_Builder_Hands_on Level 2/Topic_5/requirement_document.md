# Requirement Document: Microsoft AI Builder Level 2
## Topic 5: AI-Driven Purchase Order Processing

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - AI-Driven Purchase Order Processing |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **Procurement & Purchase Order (PO) Processing Solution** that monitors inbound supplier purchase orders arriving via email attachments or SharePoint Online, extracts structured headers (`PONumber`, `VendorName`, `PODate`, `DeliveryDate`, `TotalAmount`) and dynamic line items using a custom **AI Builder Document Processing model**, validates supplier active status against Microsoft Dataverse, routes POs exceeding authorization limits ($> \$10,000$) to procurement directors via **Microsoft Teams Adaptive Cards**, and commits approved PO records and line items to Dataverse and Excel ledgers.

#### 2.2 Learning Scope
* **In Scope:**
  * Ingesting purchase order PDFs from SharePoint folder `/Procurement/IncomingPOs/`.
  * Calling custom trained AI Builder model: `Contoso PO Extractor` using the **Process documents** action.
  * Extracting scalar fields (`PONumber`, `VendorName`, `PODate`, `DeliveryDate`, `TotalAmount`) and tabular rows (`POLineItems`).
  * Cross-referencing supplier registration in Dataverse table `cr001_VendorMaster`.
  * Financial threshold governance: POs $\le \$10,000$ are auto-approved; POs $> \$10,000$ trigger Teams approval cards.
  * Committing records to Dataverse table `cr001_POMaster` and appending lines to Excel.
  * Enabling secure inputs/outputs to prevent internal pricing leaks.
* **Out of Scope:**
  * Multi-currency foreign exchange hedge calculation.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* Custom trained Document Processing model (`Contoso PO Extractor`) from Level 1 Topic 3.
* SharePoint Online library `/Procurement/IncomingPOs/`.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-501** | Procurement Automation | Manual entry of non-standard supplier purchase orders takes up to 20 minutes per order. | Critical |
| **BRD-502** | Vendor Authorization Check | Purchase orders issued to non-preferred or inactive suppliers must be intercepted before commitment. | High |
| **BRD-503** | Spending Limit Approvals | Corporate governance mandates that purchase orders exceeding $10,000 require director approval. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-501** | Dynamic Table Extraction | Accurately extracts item codes, quantities, unit prices, and row amounts without fixed row limits. | High |
| **PRD-502** | Interactive Teams Approval Card | Directors can review line item summaries and approve/reject orders directly in Teams. | High |
| **PRD-503** | Multi-System Synchronization | Updates Dataverse procurement tables and external accounting spreadsheets simultaneously. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-501:** Flow triggers on file creation in SharePoint `/Procurement/IncomingPOs/`.
* **FR-502:** Action AI Builder *Process documents* extracts PO fields and tabular rows.
* **FR-503:** Action Dataverse *List rows* verifies vendor exists in `cr001_VendorMaster`.
* **FR-504:** Condition evaluates: `TotalAmount <= 10000` AND `Confidence >= 0.85` AND `Vendor Verified`.
  * If True: Auto-approve $ightarrow$ Update Dataverse `cr001_POMaster` $ightarrow$ Email supplier.
  * If False: Post Teams Adaptive Card to Procurement Director.
* **FR-505:** Loop through `POLineItems` dynamic array and insert rows into Excel Online table `POLineLedger`.

#### 6.2 Non-Functional Requirements
* **NFR-501 (Extraction Accuracy):** Custom model extraction confidence must exceed $0.85$ on standard templates.
* **NFR-502 (Security):** Secure Inputs and Outputs must be enforced on all action cards.