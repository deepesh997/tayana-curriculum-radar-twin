# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 5: Intelligent Document Processing Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Intelligent Document Processing Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to construct an **Intelligent Document Processing (IDP) Copilot** that accepts uploaded business documents (invoices, receipts, purchase contracts) directly in chat, invokes **AI Builder Document Processing** models to extract structured data, validates business rules against **Microsoft Dataverse**, persists extracted line-item records, and initiates manager approval workflows in **Microsoft Teams**.

#### 2.2 Project Scope
* **In Scope:**
  * Configuring file attachment ingestion in Microsoft Copilot Studio chat.
  * Executing the prebuilt AI Builder Invoice Processing model via Power Automate.
  * Extracting key attributes: VendorName, InvoiceID, InvoiceDate, Subtotal, Tax, Total, and line items.
  * Validating invoice totals against pre-existing Dataverse vendor master tables.
  * Triggering interactive Microsoft Teams approval workflows with rendered Adaptive Cards.
  * Writing validated records to Dataverse `Invoices` and `Invoice_Line_Items` tables.
* **Out of Scope:**
  * Complex handwritten cursive document training (focus on standard machine-printed/PDF invoices).
  * Direct SAP ERP payment disbursement.

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-501** | **Zero-Touch Accounts Payable Intake** | Manual data entry of vendor invoices averages 12 minutes per invoice with a 4% error rate. Conversational AI extraction reduces processing to seconds. | Critical |
| **BRD-502** | **Automated Duplicate & Tax Fraud Detection** | Verifying vendor tax IDs and preventing duplicate invoice submissions protects corporate cash flow from fraudulent billing. | High |
| **BRD-503** | **Interactive Exception Review in Teams** | When AI extraction confidence is low (<80%), the system must route an interactive Adaptive Card to an AP specialist to verify fields before committing to Dataverse. | High |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-501** | **Chat File Upload Intake** | Copilot prompts user to attach an invoice file (PDF/PNG) and passes the file binary to Power Automate. | High |
| **PRD-502** | **AI Builder Model Execution** | Flow calls the prebuilt Invoice Processing model and extracts JSON key-value pairs matching `sample_invoice_payload.json`. | High |
| **PRD-503** | **Confidence Gating & Approval** | If total confidence >= 90%, invoice is auto-submitted for approval. If < 90%, exception review is flagged. | Medium |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-501:** The agent shall prompt user for file upload using an attachment node.
* **FR-502:** The flow shall accept binary content or Base64 URI and execute `Extract information from invoices (AI Builder)`.
* **FR-503:** Extracted fields must be validated:
  * `InvoiceTotal` == `Subtotal` + `TotalTax` (Tolerance +/- $0.05).
* **FR-504:** The flow creates a row in Dataverse `contoso_invoices` and dispatches a Teams Approval card to the finance director.
