# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 1: Build a Multi-System Customer Data Synchronization Workflow

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **MultiSystemSyncPipeline** automated cloud integration workflow.

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **Dataverse Database:** Active Power Platform developer environment with a Dataverse database provisioned. The table `crxxx_CustomerInfo` must be pre-created.
*   **SharePoint site credentials:** Valid credentials for the target SharePoint Online repository. The table `CustomerMasterList` must be provisioned.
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
*   **ID:** `TC-002` (Req: `TR-001`, `FR-008`)
*   **Description:** Verify table columns and choice configurations inside Microsoft Dataverse.
*   **Steps:**
    1. Open `make.powerapps.com` -> navigate to Tables -> open `CustomerInfo`.
    2. Check the columns schema:
        *   `crxxx_customerid` is Single line of text.
        *   `crxxx_fullname` is Single line of text.
        *   `crxxx_email` is Single line of text.
        *   `crxxx_syncstate` is Choice (options: `Synced`, `Pending`, `OutOfSync`; Default: `Pending`).
*   **Expected Result:** Dataverse table schema matches requirements.
*   **Priority:** High

---

#### Test Case 3: SharePoint Online Table Schema Verification
*   **ID:** `TC-003` (Req: `TR-002`)
*   **Description:** Verify table columns and type configurations inside the database.
*   **Steps:**
    1. Connect to database using Query Editor.
    2. Query columns schema for table `CustomerMasterList`:
        *   `CustomerID` (PK, VARCHAR)
        *   `FullName` (VARCHAR)
        *   `EmailAddress` (VARCHAR)
        *   `SyncTime` (DATETIME)
*   **Expected Result:** Database schema matches requirements.
*   **Priority:** High

---

#### Test Case 4: Dataverse Trigger & Switch Routing Verification
*   **ID:** `TC-004` (Req: `FR-001`, `FR-002`)
*   **Description:** Verify trigger parameters and operation Switch branches.
*   **Steps:**
    1. Open `MultiSystemSyncPipeline` in flow Edit mode.
    2. Expand the Dataverse trigger card. Confirm it monitors table `CustomerInfo` and scope is `Organization`.
    3. Expand the **Switch** block. Verify the input evaluates the dynamic **SdkMessage** token.
    4. Confirm three case branches are created for values: `Create`, `Update`, and `Delete`.
*   **Expected Result:** Event listener Scope is Organization, and Switch checks SdkMessage variables.
*   *Reference:* [Microsoft Dataverse Connector Details](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/).

---

#### Test Case 5: Modification Ingestion (Create/Update Branch)
*   **ID:** `TC-005` (Req: `FR-003`, `FR-004`, `FR-005`, `FR-006`)
*   **Description:** Verify OData filter query, HTTP checks, and database upserts.
*   **Steps:**
    1. In Switch Case `Create` (and Case `Update`), expand **GetLedgerRecord** SharePoint action. Confirm filter query resolves Customer ID.
    2. Expand HTTP action. Confirm GET requests target Atlassian/billing API endpoints.
    3. Verify condition cards check target existence:
        *   If missing in SharePoint -> SharePoint **Insert row (V2)** is called.
        *   If existing in SharePoint -> SharePoint **Update row (V2)** is called.
        *   If missing in API -> HTTP POST is called.
        *   If existing in API -> HTTP PUT is called.
    4. Confirm Dataverse **Update a row** sets `SyncState` to `Synced`.
*   **Expected Result:** SharePoint Online repository and API upsert actions match logic branches.
*   **Priority:** High

---

#### Test Case 6: Deletion Ingestion (Delete Branch)
*   **ID:** `TC-006` (Req: `FR-007`)
*   **Description:** Verify deletion actions execution settings.
*   **Steps:**
    1. Expand Switch Case `Delete`.
    2. Verify it calls SharePoint **Delete row (V2)** on `CustomerMasterList` matching Customer ID.
    3. Verify it calls HTTP DELETE targeting user profile API endpoints.
*   **Expected Result:** Deleted rows propagate to targets.
*   *Reference:* [SharePoint Online Delete row (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#delete-row-(v2)).

---

#### Test Case 7: End-to-End Multi-System Sync Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-005`, `FR-006`, `FR-007`, `FR-008`, `FR-009`)
*   **Description:** Perform additions, modifications, and deletions in Dataverse, auditing targets and exception logs.
*   **Steps:**
    1.  Inside flow designer, click **Test** -> select **Manually** -> click **Test**.
    2.  Open Dataverse table `CustomerInfo` in edit view -> add new row: CustomerID = `C-501`, Name = `Arthur Pendragon`, Email = `arthur@camelot.org`. Click Save.
    3.  Confirm flow trigger executes. Verify SharePoint list `CustomerMasterList` creates record matching details. Check Dataverse row sets status to `Synced`.
    4.  Update email field in Dataverse to `arthur@royalmail.org`. Run flow. Verify SharePoint and API reflect updated email.
    5.  Delete customer row `C-501` from Dataverse. Run flow. Verify customer is removed from SharePoint list.
    6.  *Simulate Failure:* Disconnect HTTP credentials -> edit customer row. Verify Dataverse row status changes to `OutOfSync` and OneDrive `/SyncLogs/multi_sync_errors.txt` logs the event.
*   **Expected Result:** Real-time data sync processes modifications and deletes successfully, flags statuses, and logs connection outages.
*   **Priority:** High

---

### 3. References
*   [Monitor cloud flow runs in Power Automate](https://learn.microsoft.com/en-us/power-automate/monitor-workflows)
*   [Troubleshoot cloud flow failures](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures)
