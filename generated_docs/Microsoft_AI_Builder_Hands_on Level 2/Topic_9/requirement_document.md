# Requirement Document: Microsoft AI Builder Level 2
## Topic 9: Enterprise Document Intake & Approval System

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Enterprise Document Intake & Approval System |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **Universal Digital Mailroom Solution** that monitors a centralized enterprise document intake repository in SharePoint Online, classifies uploaded business documents into distinct operational types (`Invoice`, `Receipt`, `Identity Document`, `General`), routes files dynamically to specialized AI Builder prebuilt extraction models, validates mandatory compliance attributes, initiates human-in-the-loop approval workflows, relocates validated documents into standardized archival directory trees, and maintains an immutable audit ledger in Microsoft Dataverse.

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint document library `/UniversalIntake/DropBox/`.
  * Classifying incoming document types using AI Builder Category Classification or OCR keyword matching.
  * Multi-model dynamic dispatch via Switch control:
    * Branch 1 (Invoices): AI Builder **Extract information from invoices**.
    * Branch 2 (Receipts): AI Builder **Process receipts**.
    * Branch 3 (Identity): AI Builder **Process identity documents**.
  * Validating presence of mandatory business keys (ID number, Date, Total amount).
  * Initiating Microsoft Teams Adaptive Card approvals for financial documents $> \$2,500$.
  * Dynamically constructing standardized file names (`DocType_Vendor_Date_ID.pdf`).
  * Relocating approved files to structured archive folders (`/ArchivedDocs/Invoices/2026/`).
  * Logging complete audit rows to Dataverse table `cr001_UniversalDocumentCatalog`.
* **Out of Scope:**
  * Physical scanner TWAIN driver hardware configuration.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* SharePoint Online site with libraries: `/UniversalIntake/DropBox/` and `/ArchivedDocs/`.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-901** | Unified Digital Mailroom | Organizations receive chaotic mixed documents (bills, receipts, IDs) into one repository and need automated sorting. | Critical |
| **BRD-902** | Automated Model Dispatch | Invoices must automatically route to invoice models, receipts to receipt models, and passports to ID models. | Critical |
| **BRD-903** | Structured Archival Taxonomy | Uploaded files with arbitrary names (e.g., `scan01.pdf`) must be systematically renamed and archived by category. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-901** | Multi-Model Router | Intelligently identifies document format and invokes the appropriate AI Builder extraction engine. | High |
| **PRD-902** | Standardized File Renamer | Renames files with vendor, date, and reference keys for rapid enterprise searchability. | High |
| **PRD-903** | Audit Registry Logging | Records document metadata, direct SharePoint URLs, and timestamps in Dataverse. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-901:** Trigger: SharePoint *When a file is created (properties only)* in `/UniversalIntake/DropBox/`.
* **FR-902:** Action AI Builder *Recognize text in image or document* detects document keywords.
* **FR-903:** Switch branches based on detected document type:
  * Case `Invoice` $ightarrow$ AI Builder *Extract information from invoices*.
  * Case `Receipt` $ightarrow$ AI Builder *Process receipts*.
  * Case `Identity` $ightarrow$ AI Builder *Process identity documents*.
* **FR-904:** If Amount $> 2500$, trigger Teams Adaptive Card approval.
* **FR-905:** Compose standardized name and move file to `/ArchivedDocs/[DocType]/`.
* **FR-906:** Insert catalog record in Dataverse `cr001_UniversalDocumentCatalog`.

#### 6.2 Non-Functional Requirements
* **NFR-901 (Throughput):** Classification, extraction, and relocation must complete in $< 15$ seconds per document.
* **NFR-902 (Security):** Secure Inputs and Outputs enabled across all cognitive models.