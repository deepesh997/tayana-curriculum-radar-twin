# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 6: Build a Multi-API Data Aggregation Workflow

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **MultiApiAggregator** automated data aggregation workflow.

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **SharePoint site credentials:** Valid credentials for the target SharePoint Online repository. The table `Tbl_CustomerMetrics` must be provisioned.
*   **M365 Accounts:** User is authenticated in Power Automate and OneDrive.
*   *Reference:* [Microsoft 365 Environment Setup Overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Test Cases

#### Test Case 1: OneDrive Folder Setup Verification
*   **ID:** `TC-001` (Req: `REQ-004`, `FR-008`, `FR-010`)
*   **Description:** Confirm folder creation in OneDrive for Business.
*   **Steps:**
    1. Navigate to OneDrive via `portal.office.com`.
    2. Open: `My files > PowerAutomateWork`.
    3. Confirm folders exist:
        *   `ConsolidatedData`
        *   `SyncLogs`
*   **Expected Result:** Relative paths `/ConsolidatedData` and `/SyncLogs` exist on OneDrive.
*   **Priority:** High

---

#### Test Case 2: SharePoint Customer Metrics Table Schema Verification
*   **ID:** `TC-002` (Req: `TR-001`)
*   **Description:** Verify table columns and type configurations inside the database.
*   **Steps:**
    1. Connect to database using Query Editor.
    2. Query columns schema for table `Tbl_CustomerMetrics`:
        *   `CustomerID` (PK, INT)
        *   `FullName` (VARCHAR)
        *   `EmailAddress` (VARCHAR)
        *   `TotalTickets` (INT)
        *   `CompletionRate` (VARCHAR)
        *   `LogTime` (DATETIME)
*   **Expected Result:** Database schema matches requirements.
*   **Priority:** High

---

#### Test Case 3: Flow Trigger & Input Parameter Verification
*   **ID:** `TC-003` (Req: `REQ-001`, `FR-001`)
*   **Description:** Verify trigger parameters and data types inputs.
*   **Steps:**
    1. Navigate to `make.powerautomate.com` -> open `MultiApiAggregator` in Edit mode.
    2. Expand the trigger card **Manually trigger a flow**.
    3. Confirm input field is added with type **Number** and name `CustomerID`.
*   **Expected Result:** Trigger accepts dynamic integer parameter CustomerID.
*   **Priority:** High

---

#### Test Case 4: HTTP GET API Queries & Parse JSON Settings
*   **ID:** `TC-004` (Req: `FR-002`, `FR-003`, `TR-002`)
*   **Description:** Verify HTTP REST URI calls and JSON parsing schemas.
*   **Steps:**
    1. Expand HTTP GET actions:
        *   GetCustomerProfile URI: `https://jsonplaceholder.typicode.com/users/@{triggerBody()?['number']}`
        *   GetCustomerActivity URI: `https://jsonplaceholder.typicode.com/posts?userId=@{triggerBody()?['number']}`
        *   GetCustomerTasks URI: `https://jsonplaceholder.typicode.com/todos?userId=@{triggerBody()?['number']}`
    2. Expand corresponding Parse JSON cards. Confirm Content maps to HTTP Response Body and dynamic schema fields are defined.
*   **Expected Result:** API query cards point to target URIs, and JSON parse configurations map parameters.
*   *Reference:* [Data Operations: Parse JSON, Select, Filter actions](https://learn.microsoft.com/en-us/power-automate/data-operations).

---

#### Test Case 5: Array Data Operations & Calculations
*   **ID:** `TC-005` (Req: `FR-004`, `FR-005`, `FR-006`, `TR-003`, `TR-004`)
*   **Description:** Verify completed tasks array filter, tickets select, and completion rate formulas.
*   **Steps:**
    1. Open Parse JSON card `ParseTasks` -> locate filter array `FilterCompletedTasks`. Verify criteria evaluates: `completed is equal to true`.
    2. Expand select card `SelectTicketTitles`. Confirm it extracts `item()?['title']` from posts array.
    3. Expand compose card `CalculateCompletionRate`. Verify it uses division and length formulas:
       `if(equals(length(body('ParseTasks')), 0), '0', string(mul(div(float(length(body('FilterCompletedTasks'))), float(length(body('ParseTasks')))), 100)))`
*   **Expected Result:** Array filters isolate objects, Select extracts fields, and division checks calculate values safely.
*   **Priority:** High

---

#### Test Case 6: Unified Snapshot Compose & SharePoint Load Mappings
*   **ID:** `TC-006` (Req: `FR-007`, `FR-009`)
*   **Description:** Verify compilation of unified JSON objects and SharePoint Online repository writes.
*   **Steps:**
    1. Expand compose action `ComposeUnifiedDataset`. Verify it builds JSON mapping dynamic profile details, ticket arrays, and rate metrics.
    2. Expand SharePoint **Insert row (V2)** card. Confirm fields match table columns.
*   **Expected Result:** JSON layout consolidates variables, and database insert parameters match.
*   *Reference:* [SharePoint Online connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/).

---

#### Test Case 7: End-to-End Multi-API Synchronization Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-002`, `FR-008`, `FR-009`, `FR-010`)
*   **Description:** Trigger manually with CustomerID, checking SharePoint lists database records, OneDrive JSON summaries, and catch failures.
*   **Steps:**
    1.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
    2.  Type CustomerID parameter input: `1` -> click **Run flow**.
    3.  Confirm flow trace executes.
    4.  Query database: `SELECT * FROM Tbl_CustomerMetrics WHERE CustomerID = 1;`. Verify name, email, ticket counts, and rates logs.
    5.  Check OneDrive folder `/ConsolidatedData/`: confirm `customer_health_summary_1.json` is generated.
    6.  *Test zero tasks safety:* Trigger again with Customer ID containing 0 tasks. Verify division-by-zero conditional sets rate to `0` and run completes.
    7.  *Test Failure:* Run manual test with CustomerID `999` (bad ID). Confirm HTTP returns error status, flow exceptions are caught, and OneDrive `aggregation_errors.txt` writes log lines.
*   **Expected Result:** Clean consolidations parse APIs, save JSON summaries, update SharePoint items, and catch run timeouts.
*   **Priority:** High
