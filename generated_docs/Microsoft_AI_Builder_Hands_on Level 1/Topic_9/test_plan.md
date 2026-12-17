# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 9: AI-Based Document Management System

---

### 1. Test Strategy & Objectives
Verify that the `HO09 - AI Document Management System` flow detects newly uploaded files in SharePoint, extracts metadata, builds clean standardized file names, moves files to archive folders, and logs records in Dataverse.

---

### 2. Test Matrix

| Test ID | Test Scenario | Uploaded File | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-901** | Standard Invoice PDF | `scan991.pdf` (Vendor: Contoso, ID: 101) | Renamed to `Contoso_2026-09-02_101.pdf` and moved to `/ArchiveDocs/Invoices/`. | Ready |
| **TC-902** | Vendor with Spaces | `fileA.pdf` (Vendor: Northwind Traders) | Renamed to `Northwind_Traders_...pdf` with spaces sanitized to underscores. | Ready |
| **TC-903** | Missing Invoice ID | `receipt.pdf` (No explicit invoice ID) | Renamed with fallback tag `NoID`; completes without flow crash. | Ready |
| **TC-904** | Dataverse Cataloging | Valid uploaded file | New row created in Dataverse catalog containing direct SharePoint archive link. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Flow triggers upon file creation in SharePoint staging folder.
- [ ] AI Builder prebuilt model extracts vendor, date, and invoice ID.
- [ ] Compose expression sanitizes spaces and handles null values gracefully.
- [ ] File is moved to archive destination and purged from intake folder.
- [ ] Dataverse catalog tracks all document metadata and execution timestamps.