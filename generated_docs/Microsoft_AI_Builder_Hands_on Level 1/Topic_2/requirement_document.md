# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 2: Intelligent Invoice Data Extraction

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - Intelligent Invoice Data Extraction |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an automated, production-grade cloud workflow that intercepts incoming vendor invoice PDF documents, extracts critical financial metadata (`InvoiceID`, `VendorName`, `InvoiceDate`, `TotalTax`, `InvoiceTotal`, and line items) using the prebuilt **AI Builder Invoice Processing model**, and inserts structured transaction records into **SharePoint Online** and **Excel Online (Business)**.

#### 2.2 Learning Scope
* **In Scope:**
  * Setting up a SharePoint Online document library (`/VendorInvoices/Incoming/`) and tracking list (`InvoiceMasterList`).
  * Creating an automated cloud flow triggered when a new PDF file is uploaded to SharePoint.
  * Integrating the AI Builder action **Extract information from invoices**.
  * Mapping extracted dynamic tokens to target database/spreadsheet columns.
  * Implementing mathematical sanity validation: verifying that `TotalTax + SubTotal = InvoiceTotal`.
  * Enabling secure inputs/outputs to protect sensitive financial supplier data.
* **Out of Scope:**
  * Custom invoice template training for proprietary non-standard layouts (covered in Topic 3).
  * Direct ERP web API socket connections.

---

### 3. Prerequisites
* Power Platform Developer environment with AI Builder credits.
* SharePoint Online site with permissions to create document libraries and lists.
* Excel Online (Business) workbook containing a structured table (`VendorInvoiceLedger`).

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-201** | Accounts Payable Automation | Manual data entry of vendor invoices costs companies thousands of hours annually and introduces keystroke errors. | Critical |
| **BRD-202** | Structured Financial Ledger | Every extracted invoice must be logged into a searchable, auditable SharePoint list with confidence metrics. | High |
| **BRD-203** | Financial Data Masking | Invoices contain confidential banking details, rates, and totals that must be masked in execution logs. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-201** | Automatic File Trigger | Flow runs automatically the instant a PDF arrives in the SharePoint repository. | High |
| **PRD-202** | Multi-Field Cognitive Extraction | Extracts vendor name, invoice date, due date, invoice ID, line items, and total amounts. | High |
| **PRD-203** | Mathematical Integrity Guardrail | Automatically flags records where extracted subtotal + tax does not equal the total invoice amount. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-201:** The trigger shall be SharePoint *When a file is created (properties only)* monitoring `/VendorInvoices/Incoming/`.
* **FR-202:** File content bytes shall be retrieved using *Get file content*.
* **FR-203:** The flow shall call AI Builder *Extract information from invoices* passing the PDF bytes.
* **FR-204:** Extracted fields shall be written to SharePoint list `InvoiceMasterList`:
  * `Title` $\leftarrow$ `InvoiceId`
  * `Vendor` $\leftarrow$ `VendorName`
  * `InvoiceAmount` $\leftarrow$ `InvoiceTotal`
  * `Confidence` $\leftarrow$ `InvoiceTotal confidence`
* **FR-205:** Extracted line items shall be appended to Excel Online table `InvoiceLines`.

#### 6.2 Non-Functional Requirements
* **NFR-201 (Extraction Accuracy):** Prebuilt extraction confidence on standard clean PDF bills must exceed $0.85$.
* **NFR-202 (Security):** The AI Builder card must have *Secure Inputs* and *Secure Outputs* enabled.

---

### 7. Technical Specifications & Data Contracts

#### Extracted Data Schema
```json
{
  "InvoiceId": "INV-2026-9041",
  "VendorName": "Contoso Supplies Ltd",
  "VendorAddress": "123 Industrial Parkway, Seattle, WA 98101",
  "CustomerName": "Fabrikam Global",
  "InvoiceDate": "2026-09-01",
  "DueDate": "2026-10-01",
  "Subtotal": 1250.00,
  "TotalTax": 125.00,
  "InvoiceTotal": 1375.00,
  "Confidence": 0.96
}
```