# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 7: Build a Database Synchronization Engine

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **BidirectionalSyncEngine** coordinated workflows (Flow A and Flow B).

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **Dataverse Database:** Active Power Platform developer environment with a Dataverse database provisioned. The table `crxxx_ProductCatalog` must be pre-created.
*   **SharePoint site credentials:** Valid credentials for the target SharePoint Online repository. The table `ProductCatalog_MasterList` must be provisioned.
*   **M365 Accounts:** User is authenticated in Power Automate and OneDrive.
*   *Reference:* [Microsoft 365 Environment Setup Overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Test Cases

#### Test Case 1: OneDrive Folder Setup Verification
*   **ID:** `TC-001` (Req: `REQ-004`, `FR-009`)
*   **Description:** Confirm folder creation in OneDrive for Business.
*   **Steps:**
    1. Navigate to OneDrive via `portal.office.com`.
    2. Open: `My files > PowerAutomateWork`.
    3. Confirm a subfolder named exactly `SyncLogs` is present.
*   **Expected Result:** Relative path `/PowerAutomateWork/SyncLogs` exists on OneDrive.
*   **Priority:** High

---

#### Test Case 2: Dataverse Table Structure Verification
*   **ID:** `TC-002` (Req: `TR-001`, `FR-007`)
*   **Description:** Verify table columns and choice configurations inside Microsoft Dataverse.
*   **Steps:**
    1. Open `make.powerapps.com` -> navigate to Tables -> open `ProductCatalog`.
    2. Check the columns schema:
        *   `crxxx_productid` is Single line of text.
        *   `crxxx_name` is Single line of text.
        *   `crxxx_price` is Decimal number.
        *   `crxxx_syncsource` is Single line of text.
        *   `crxxx_lastsynctime` is Date and time.
*   **Expected Result:** Dataverse table schema matches requirements.
*   **Priority:** High

---

#### Test Case 3: SharePoint Online Table Schema Verification
*   **ID:** `TC-003` (Req: `TR-002`, `FR-004`)
*   **Description:** Verify table columns and type configurations inside the database.
*   **Steps:**
    1. Connect to database using Query Editor.
    2. Query columns schema for table `ProductCatalog_MasterList`:
        *   `ProductID` (PK, VARCHAR)
        *   `ProductName` (VARCHAR)
        *   `Price` (FLOAT)
        *   `SyncSource` (VARCHAR)
        *   `LastModified` (DATETIME)
*   **Expected Result:** Database schema matches requirements.
*   **Priority:** High

---

#### Test Case 4: Flow A Trigger & Loop Prevention Gate Verification
*   **ID:** `TC-004` (Req: `FR-001`, `FR-002`, `TR-003`)
*   **Description:** Verify trigger parameters and loop bypass termination logic.
*   **Steps:**
    1. Open `FlowA_DataverseToSharePoint` in Edit mode.
    2. Expand the trigger card. Verify it monitors table `ProductCatalog` and scope is `Organization`.
    3. Open condition card `CheckFlowALoopGate`.
    4. Confirm it checks: if `crxxx_syncsource` is equal to `SharePoint`, then execute **Terminate** (Status: Succeeded).
*   **Expected Result:** Flow A intercepts echo writes from Flow B and terminates successfully.
*   *Reference:* [Microsoft Dataverse Connector Details](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/).

---

#### Test Case 5: Flow B Recurrence Trigger & SharePoint Loop Prevention Filters
*   **ID:** `TC-005` (Req: `FR-005`, `FR-006`, `TR-003`)
*   **Description:** Verify scheduler intervals and OData filter queries.
*   **Steps:**
    1. Open `FlowB_SharePointToDataverse` in Edit mode.
    2. Verify trigger is set to repeat every **5 Minutes**.
    3. Expand SharePoint action `QueryModifiedSharePointProducts`.
    4. Confirm OData filter matches: `SyncSource ne 'Dataverse'`.
*   **Expected Result:** Scheduler sweeps changes and filters out writes performed by Flow A, preventing loops.
*   *Reference:* [SharePoint Online connector Reference Guide](https://learn.microsoft.com/en-us/connectors/sharepoint/).

---

#### Test Case 6: Conflict Resolution Last-Write-Wins Timestamp
*   **ID:** `TC-006` (Req: `FR-008`, `TR-004`)
*   **Description:** Verify conflict resolution rules comparing modification dates.
*   **Steps:**
    1. Verify condition card evaluating conflict timestamps:
       `SharePointModified gt DataverseLastSync` (converts date strings to identical formats before evaluating).
    2. Verify that if SharePoint date is greater, it overwrites Dataverse; otherwise, it resolves in favor of Dataverse edits.
*   **Expected Result:** Timestamps determine the winning state during simultaneous changes.
*   **Priority:** High

---

#### Test Case 7: End-to-End Bidirectional Sync Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-004`, `FR-005`, `FR-007`, `FR-008`, `FR-009`)
*   **Description:** Run bidirectional tests, verifying loop gates, timestamp conflict checks, database inserts/updates, and exceptions logs.
*   **Steps:**
    1.  **Test SharePoint to Dataverse:**
        *   Insert item to SharePoint: ID = `P-901`, Name = `Hyperion Shielding`, Price = `450.00`, SyncSource = `'SharePoint'`, LastModified = current time.
        *   Run Flow B. Verify Dataverse adds row with `SyncSource` = `SharePoint`.
        *   Confirm Flow A triggers but terminates at the loop gate (does not write back to SharePoint).
    2.  **Test Dataverse to SharePoint:**
        *   Add item to Dataverse: ID = `P-902`, Name = `Vesta Core`, Price = `750.00`, SyncSource = `'Dataverse'`, LastSyncTime = current time.
        *   Confirm Flow A triggers and inserts row in SharePoint list with `SyncSource` = `Dataverse`.
        *   Confirm Flow B runs next but ignores `P-902` due to OData filter, avoiding infinite loops.
    3.  **Test Failures:** Disconnect database. Run Flow A. Confirm `bidirectional_errors.txt` logs the exception.
*   **Expected Result:** Dual flows sync changes bidirectional, bypass loops successfully, resolve conflicts, and log failures.
*   **Priority:** High

---

### 3. References
*   [Monitor cloud flow runs in Power Automate](https://learn.microsoft.com/en-us/power-automate/monitor-workflows)
*   [Troubleshoot cloud flow failures](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures)
