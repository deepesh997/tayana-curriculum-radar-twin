# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 2: Build an Intelligent Data Validation Pipeline

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **LeadsValidationPipeline** automated data validation pipeline.

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **SharePoint site credentials:** Valid credentials for the target SharePoint Online repository. The table `Tbl_VerifiedLeads` must be provisioned.
*   **M365 Accounts:** User is authenticated in Power Automate and OneDrive.
*   *Reference:* [Microsoft 365 Environment Setup Overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Test Cases

#### Test Case 1: OneDrive Folder Setup Verification
*   **ID:** `TC-001` (Req: `REQ-004`, `FR-001`, `FR-009`, `FR-010`)
*   **Description:** Confirm folder creation in OneDrive for Business.
*   **Steps:**
    1. Navigate to OneDrive via `portal.office.com`.
    2. Open: `My files > PowerAutomateWork`.
    3. Confirm the following folders exist:
        *   `IncomingLeads`
        *   `Archive/InvalidLeads`
        *   `SyncLogs`
*   **Expected Result:** Relative paths `/IncomingLeads`, `/Archive/InvalidLeads`, and `/SyncLogs` exist.
*   **Priority:** High

---

#### Test Case 2: SharePoint Verified Leads Table Schema Verification
*   **ID:** `TC-002` (Req: `TR-001`)
*   **Description:** Verify table columns and type configurations inside the database.
*   **Steps:**
    1. Connect to database using Query Editor.
    2. Query columns schema for table `Tbl_VerifiedLeads`:
        *   `LeadID` (PK, VARCHAR)
        *   `FirstName` (VARCHAR)
        *   `LastName` (VARCHAR)
        *   `EmailAddress` (VARCHAR)
        *   `PhoneNumber` (VARCHAR)
        *   `Revenue` (FLOAT)
        *   `IngestTime` (DATETIME)
*   **Expected Result:** Database schema matches requirements.
*   **Priority:** High

---

#### Test Case 3: Flow Trigger & Variable Initializations
*   **ID:** `TC-003` (Req: `REQ-001`, `FR-001`)
*   **Description:** Verify trigger parameters and tracking counter variables.
*   **Steps:**
    1. Navigate to `make.powerautomate.com` -> open `LeadsValidationPipeline` in Edit mode.
    2. Expand the **When a file is created (properties only)** OneDrive card. Verify it targets `/PowerAutomateWork/IncomingLeads`.
    3. Expand variable initializations: Confirm `VarSuccessCount` and `VarFailureCount` are type `Integer`, default value `0`.
*   **Expected Result:** Trigger targets correct path, and counters initialize to 0.
*   **Priority:** High

---

#### Test Case 4: CSV Rows Carriage Return splits Verification
*   **ID:** `TC-004` (Req: `FR-002`, `FR-003`)
*   **Description:** Verify CSV text split expressions and loop parallel concurrency settings.
*   **Steps:**
    1. Click on the **ComposeRowsArray** card. Confirm inputs match:
       `split(body('Get_file_content'), decodeUriComponent('%0A'))` (or carriage return equivalent).
    2. Click the three dots -> select **Settings** on loop card `LoopCSVRows`.
    3. Verify that **Concurrency Control** is set to **On** and the parallelism slider points to `20`.
*   **Expected Result:** Row split arrays exist, and loops run in parallel.
*   *Reference:* [How to manage loop concurrency in Power Automate](https://learn.microsoft.com/en-us/power-automate/apply-to-each#concurrency-control).

---

#### Test Case 5: Logical Validation & Formatting Verification
*   **ID:** `TC-005` (Req: `FR-004`, `FR-005`, `FR-006`, `TR-003`)
*   **Description:** Verify conditional mandatory checks and capitalization/phone formulas.
*   **Steps:**
    1. Open loop `LoopCSVRows` -> locate condition card `CheckLeadQuality`.
    2. Verify it validates empty fields, emails containing `@`, and revenue >= 1000.
    3. Expand the **Insert row (V2)** card. Confirm formulas:
        *   FirstName: `concat(toUpper(substring(FirstName, 0, 1)), toLower(substring(FirstName, 1)))`.
        *   PhoneNumber E.164: `concat('+1-', substring(CleanPhone, 0, 3), '-', substring(CleanPhone, 3, 3), '-', substring(CleanPhone, 6, 4))`.
*   **Expected Result:** Quality filters validate inputs, and variables format Title Case and E.164 phone numbers dynamically.
*   **Priority:** High

---

#### Test Case 6: Duplicate Lookup and Ingest Branch Routing Verification
*   **ID:** `TC-006` (Req: `FR-007`, `FR-008`, `FR-009`)
*   **Description:** Verify database duplicates queries and branching logic.
*   **Steps:**
    1. Open SharePoint action **QuerySharePointDuplicates**. Confirm filter matches: `EmailAddress eq '<Email>'`.
    2. Expand condition card **CheckDuplicateStatus**. Confirm it evaluates rows length is equal to `0`.
    3. Verify **If Yes** calls SharePoint **Insert row (V2)** and **If No** calls **Update row (V2)**.
    4. Confirm **If No** on `CheckLeadQuality` appends failures to `/Archive/InvalidLeads/invalid_leads_log.txt` on OneDrive.
*   **Expected Result:** Duplicate checks route to inserts or updates, and invalid sheets dump error logs.
*   *Reference:* [SharePoint Online connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/).

---

#### Test Case 7: End-to-End Validation Pipeline Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-005`, `FR-006`, `FR-008`, `FR-009`, `FR-010`)
*   **Description:** Upload sales lead CSV files, auditing SharePoint records, invalid logs, and batch report counts.
*   **Steps:**
    1.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
    2.  Create test CSV file containing one valid row (`L-901,aLBERT,wESKER,albert@umbrella.corp,123 456 7890,2500.00`) and one invalid row (`L-902,AdAda,,invalidemail,987-654-3210,500.00`).
    3.  Upload the CSV to `/PowerAutomateWork/IncomingLeads/`.
    4.  Confirm flow trace executes.
    5.  Query SharePoint Online: Verify `L-901` is inserted, name formats to `Albert Wesker`, and phone to `+1-123-456-7890`.
    6.  Open OneDrive folder `/PowerAutomateWork/Archive/InvalidLeads/`: Verify `invalid_leads_log.txt` contains entry for `L-902` detail validation drop reasons.
    7.  Verify `leads_validation_summary.json` is generated with success/failure statistics.
*   **Expected Result:** Clean rows sync to database, bad records write alerts to text logs, and JSON summaries compile.
*   **Priority:** High
