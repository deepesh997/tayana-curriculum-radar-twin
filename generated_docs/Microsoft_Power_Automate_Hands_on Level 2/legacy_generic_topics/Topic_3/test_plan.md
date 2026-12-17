# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 3: Build a Bulk Data Migration Engine

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **BulkMigrationEngine** automated data migration workflow.

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **SharePoint site credentials:** Valid credentials for the target SharePoint Online repository. The table `Tbl_Employees` must be provisioned.
*   **M365 Accounts:** User is authenticated in Power Automate and OneDrive.
*   *Reference:* [Microsoft 365 Environment Setup Overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Test Cases

#### Test Case 1: OneDrive Folder Setup Verification
*   **ID:** `TC-001` (Req: `REQ-004`, `FR-001`, `FR-008`, `FR-009`)
*   **Description:** Confirm folder creation in OneDrive for Business.
*   **Steps:**
    1. Navigate to OneDrive via `portal.office.com`.
    2. Open: `My files > PowerAutomateWork`.
    3. Confirm the following folders exist:
        *   `MigrationQueue`
        *   `Archive/Migrations`
        *   `SyncLogs`
*   **Expected Result:** Relative paths `/MigrationQueue`, `/Archive/Migrations`, and `/SyncLogs` exist.
*   **Priority:** High

---

#### Test Case 2: SharePoint Employees Table Schema Verification
*   **ID:** `TC-002` (Req: `TR-002`)
*   **Description:** Verify table columns and type configurations inside the database.
*   **Steps:**
    1. Connect to database using Query Editor.
    2. Query columns schema for table `Tbl_Employees`:
        *   `EmployeeID` (PK, VARCHAR)
        *   `FirstName` (VARCHAR)
        *   `LastName` (VARCHAR)
        *   `EmailAddress` (VARCHAR)
        *   `Department` (VARCHAR)
        *   `Salary` (FLOAT)
        *   `MigrationDate` (DATETIME)
*   **Expected Result:** Database schema matches requirements.
*   **Priority:** High

---

#### Test Case 3: Flow Trigger & Excel Pagination settings
*   **ID:** `TC-003` (Req: `REQ-001`, `FR-001`, `FR-002`)
*   **Description:** Verify trigger parameters and Excel Online pagination properties.
*   **Steps:**
    1. Navigate to `make.powerautomate.com` -> open `BulkMigrationEngine` in Edit mode.
    2. Expand the **When a file is created (properties only)** OneDrive card. Verify it targets `/PowerAutomateWork/MigrationQueue`.
    3. Open settings for **List rows present in a table**. Verify **Pagination** is toggled **On** and **Threshold** is set to `5000`.
*   **Expected Result:** Trigger targets correct path, and Excel pagination is set to 5000.
*   *Reference:* [Configure settings on actions in Power Automate](https://learn.microsoft.com/en-us/power-automate/settings-schema-reference).

---

#### Test Case 4: In-Memory Key Array extraction using Select
*   **ID:** `TC-004` (Req: `FR-003`, `FR-004`, `TR-003`)
*   **Description:** Verify database bulk email retrieval and Select mapping array creation.
*   **Steps:**
    1. Inspect SharePoint action **QueryExistingEmployees**. Verify it pulls from `Tbl_Employees` without row filters.
    2. Expand **SelectEmailsArray** card. Confirm inputs map the SharePoint dynamic value array.
    3. Confirm the Map Value matches expression: `item()?['EmailAddress']`.
*   **Expected Result:** Database emails list retrieves, and Select compiles flat string arrays.
*   **Priority:** High

---

#### Test Case 5: Filter Array Inserts and Updates Verification
*   **ID:** `TC-005` (Req: `FR-005`, `TR-004`)
*   **Description:** Verify in-memory Filter Array condition checks.
*   **Steps:**
    1. Expand **FilterNewInserts** card. Confirm input targets Excel rows value.
    2. Verify condition check: SelectEmailsArray **does not contain** the Excel row's Email: `item()?['Email']`.
    3. Expand **FilterDuplicateUpdates** card. Confirm input targets Excel rows value.
    4. Verify condition check: SelectEmailsArray **contains** the Excel row's Email.
*   **Expected Result:** In-memory filters split inserts and updates based on duplicate evaluations.
*   *Reference:* [Data Operations Select and Filter Array actions](https://learn.microsoft.com/en-us/power-automate/data-operations).

---

#### Test Case 6: Parallel Loop Concurrency and database updates
*   **ID:** `TC-006` (Req: `FR-006`, `FR-007`)
*   **Description:** Verify loop concurrency controls and database upsert mappings.
*   **Steps:**
    1. Click settings on loop card `LoopInserts`. Verify **Concurrency Control** is **On** and Parallelism slider is set to `50`.
    2. Expand SharePoint **Insert row (V2)** inside. Confirm fields map to Excel row inputs.
    3. Click settings on loop card `LoopUpdates`. Verify **Concurrency Control** is **On** and Parallelism slider is set to `50`.
    4. Expand SharePoint **Update row (V2)** inside. Confirm row ID maps to `EmployeeID` and fields map to Excel inputs.
*   **Expected Result:** Loops run concurrently with 50 threads, executing inserts or updates correctly.
*   **Priority:** High

---

#### Test Case 7: End-to-End Migration Engine Validation Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-007`, `FR-008`, `FR-009`, `FR-010`)
*   **Description:** Upload workbook files containing new/duplicate records, auditing databases, report files, and logs.
*   **Steps:**
    1.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
    2.  Create test Excel workbook containing sheet with table `MigrationData`:
        *   Row 1: E-001, Ada, Lovelace, ada@computing.org, R&D, 95000.00
        *   Row 2: E-002, Charles, Babbage, charles@difference.org, Hardware, 85000.00
    3.  Upload workbook to OneDrive `/MigrationQueue/`.
    4.  Confirm flow trace executes. Verify SharePoint list `Tbl_Employees` inserts both records.
    5.  Upload another workbook where E-001 has salary updated to `105000.00` and containing new employee `E-003`. Run flow.
    6.  Verify SharePoint list: E-001 salary updates and E-003 inserts.
    7.  Confirm sheet is archived in `/Archive/Migrations/` and `migration_report_datetime.json` logs execution counts.
*   **Expected Result:** Data sets process in bulk, SharePoint items upsert, workbooks archive, and JSON reports write.
*   **Priority:** High
