# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 9: AI-Based Document Management System

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - AI-Based Document Management System |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an enterprise **Intelligent Document Management System (IDMS)** that continuously monitors a SharePoint document intake repository, processes uploaded business documents using AI Builder OCR and document models, extracts structured metadata, dynamically renames files using a strict standardized taxonomy (e.g., `[Vendor]_[DocType]_[Date]_[ID].pdf`), moves files into categorized archive folders, and creates an audit row in Microsoft Dataverse.

#### 2.2 Learning Scope
* **In Scope:**
  * Ingesting documents uploaded to SharePoint library `/IntakeDocs/`.
  * Calling AI Builder **Recognize text in image or document** (OCR) and prebuilt extraction models.
  * Extracting file metadata: Document Type, Vendor/Organization, Document Date, Reference ID.
  * Dynamically constructing a standardized file name: `concat(Vendor, '_', DocDate, '_', DocID, '.pdf')`.
  * Moving and renaming the file in SharePoint using *Move file* or *Copy file* and *Delete file*.
  * Updating a Dataverse `DocumentArchiveCatalog` table with extracted tags and archival URLs.
  * Enabling *Secure Inputs* and *Secure Outputs* on AI Builder cards.
* **Out of Scope:**
  * Complex multi-tenant cross-cloud synchronization (AWS S3 to SharePoint).

---

### 3. Prerequisites
* Power Platform Developer sandbox with Dataverse.
* SharePoint Online site with document libraries: `/IntakeDocs/` and `/ArchiveDocs/`.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-901** | Standardized File Naming | Unstructured file uploads (e.g., `scan0012.pdf`) make document retrieval impossible across large enterprises. | Critical |
| **BRD-902** | Automated Archival Routing | Files must be automatically moved into structured year/department folders without manual drag-and-drop. | High |
| **BRD-903** | Centralized Search Catalog | All document metadata and direct SharePoint links must be searchable inside a Dataverse database. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-901** | OCR & Metadata Extraction | Extracts reference keys from both structured forms and raw scanned image documents. | High |
| **PRD-902** | Dynamic File Renaming | Renames arbitrary file uploads using clean, predictable naming patterns. | High |
| **PRD-903** | Archive Folder Segregation | Files are relocated to `/ArchiveDocs/Invoices/` or `/ArchiveDocs/Receipts/` dynamically. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-901:** Trigger: SharePoint *When a file is created in a folder* (`/IntakeDocs/`).
* **FR-902:** Retrieve file bytes using SharePoint *Get file content*.
* **FR-903:** Process document using AI Builder *Extract information from invoices* (or *Recognize text*).
* **FR-904:** Compose standardized file name: `concat(coalesce(VendorName, 'UnknownVendor'), '_', coalesce(InvoiceDate, 'NoDate'), '_', coalesce(InvoiceId, 'NoID'), '.pdf')`.
* **FR-905:** Relocate file to `/ArchiveDocs/Invoices/` with the newly constructed file name.
* **FR-906:** Insert catalog record in Dataverse `cr001_DocumentArchiveCatalog`.

#### 6.2 Non-Functional Requirements
* **NFR-901 (Throughput):** System must process and relocate files in $< 10$ seconds.
* **NFR-902 (Resiliency):** Handlers must sanitize illegal filename characters (`/`, `\`, `:`, `*`, `?`, `"`, `<`, `>`, `|`).