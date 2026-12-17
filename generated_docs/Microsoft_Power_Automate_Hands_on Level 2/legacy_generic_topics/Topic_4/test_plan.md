# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 4: Build a Product Catalog Synchronization Workflow

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **ProductCatalogSyncer** automated catalog synchronization workflow.

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **SharePoint site credentials:** Valid credentials for the target SharePoint Online repository. The tables `Tbl_ERP_Products` and `Tbl_CatalogInventory` must be provisioned.
*   **M365 Accounts:** User is authenticated in Power Automate and OneDrive.
*   *Reference:* [Microsoft 365 Environment Setup Overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Test Cases

#### Test Case 1: OneDrive Folder Setup Verification
*   **ID:** `TC-001` (Req: `REQ-004`, `FR-002`, `FR-009`, `FR-010`)
*   **Description:** Confirm folder creation and baseline text file setup in OneDrive.
*   **Steps:**
    1. Navigate to OneDrive via `portal.office.com`.
    2. Open: `My files > PowerAutomateWork`.
    3. Confirm folders exist:
        *   `CatalogSync`
        *   `SyncLogs`
    4. Open `CatalogSync` -> confirm `last_catalog_sync.txt` is present and contains baseline date value (e.g. `2026-01-01T00:00:00Z`).
*   **Expected Result:** Relative paths `/CatalogSync` and `/SyncLogs` exist, and `last_catalog_sync.txt` contains timestamp.
*   **Priority:** High

---

#### Test Case 2: SharePoint ERP & Operational Tables Schema Verification
*   **ID:** `TC-002` (Req: `TR-001`, `TR-002`)
*   **Description:** Verify table columns and key configurations inside the database.
*   **Steps:**
    1. Connect to database using Query Editor.
    2. Query columns schema for table `Tbl_ERP_Products`:
        *   `SKU` (PK, VARCHAR)
        *   `Title` (VARCHAR)
        *   `Price` (FLOAT)
        *   `StockLevel` (INT)
        *   `LastModified` (DATETIME)
    3. Query columns schema for table `Tbl_CatalogInventory`:
        *   `SKU` (PK, VARCHAR)
        *   `Price` (FLOAT)
        *   `StockLevel` (INT)
        *   `IngestTime` (DATETIME)
*   **Expected Result:** Database schemas match requirements.
*   **Priority:** High

---

#### Test Case 3: Flow Recurrence Trigger & State File Reading
*   **ID:** `TC-003` (Req: `REQ-001`, `FR-001`, `FR-002`)
*   **Description:** Verify trigger scheduling and OneDrive file read actions.
*   **Steps:**
    1. Navigate to `make.powerautomate.com` -> open `ProductCatalogSyncer` in Edit mode.
    2. Check the **Recurrence** trigger. Confirm interval is set to **1 Hour**.
    3. Expand the **ReadLastSyncTime** OneDrive card. Verify it targets `/PowerAutomateWork/CatalogSync/last_catalog_sync.txt`.
*   **Expected Result:** Trigger is set to hourly, and last sync card points to state file.
*   **Priority:** High

---

#### Test Case 4: ERP Delta Modification Checks
*   **ID:** `TC-004` (Req: `FR-003`, `TR-003`)
*   **Description:** Verify OData filter queries for changed items.
*   **Steps:**
    1. Expand SharePoint action **QueryModifiedProducts**.
    2. Verify OData Filter Query matches expression: `LastModified gt '@{body('ReadLastSyncTime')}'`.
*   **Expected Result:** OData filter maps dynamically to timestamp.
*   *Reference:* [SharePoint Online Get rows (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2)).

---

#### Test Case 5: Operational SharePoint Inventory database upserts
*   **ID:** `TC-005` (Req: `FR-004`, `FR-005`, `FR-007`)
*   **Description:** Verify SKU lookups and inventory upsert branches.
*   **Steps:**
    1. Verify loop card `LoopChangedProducts` Concurrency settings is **On** and set to `20`.
    2. Expand SharePoint action **QueryOperationalSKU** inside loop. Confirm filter query matches: `SKU eq '@{item()?['SKU']}'`.
    3. Expand condition card **CheckOperationalExistence**. Confirm it checks if length is equal to `0`.
    4. Confirm **If Yes** calls SharePoint **Insert row (V2)** and **If No** calls **Update row (V2)**.
*   **Expected Result:** Database inventory checks route correctly.
*   **Priority:** High

---

#### Test Case 6: Storefront E-Commerce REST API Sync
*   **ID:** `TC-006` (Req: `FR-006`, `FR-008`, `TR-004`)
*   **Description:** Verify storefront lookups and POST/PUT REST API mappings.
*   **Steps:**
    1. Expand HTTP action **QueryEcomSKU** inside loop. Confirm URI matches: `https://jsonplaceholder.typicode.com/posts/@{item()?['SKU']}`.
    2. Expand condition card **CheckStorefrontExistence**. Confirm it checks status code is equal to `404`.
    3. Confirm **If Yes** calls HTTP POST to `https://jsonplaceholder.typicode.com/posts` passing item JSON details.
    4. Confirm **If No** calls HTTP PUT to `https://jsonplaceholder.typicode.com/posts/@{item()?['SKU']}`.
*   **Expected Result:** Storefront lookups complete, and POST/PUT actions map parameters correctly.
*   **Priority:** High

---

#### Test Case 7: End-to-End Catalog Synchronization Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-003`, `FR-007`, `FR-008`, `FR-009`, `FR-010`)
*   **Description:** Seed changed ERP records, auditing operational inventory tables, storefront calls, OneDrive updates, and exception logs.
*   **Steps:**
    1.  Seed test item into `Tbl_ERP_Products`: SKU = `SKU-1001`, Title = `Quantum Core Processor`, Price = `1250.00`, StockLevel = `45`, LastModified = `GETDATE()`.
    2.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
    3.  Confirm flow trace executes.
    4.  Query operational inventory: Verify row `SKU-1001` is inserted with price `1250.00` and stock `45`.
    5.  Check OneDrive folder `/CatalogSync/`: confirm `last_catalog_sync.txt` is updated to the current execution run time.
    6.  Update ERP price to `1350.00` and last modified date to current time. Run flow again.
    7.  Confirm operational inventory: Price updates to `1350.00` without duplicate rows.
    8.  *Simulate Failure:* Change database credentials to invalid inputs. Run flow. Confirm `catalog_sync_errors.txt` logs the transaction exception.
*   **Expected Result:** Catalog records sync to destinations, state files overwrite timestamps, and failed sweeps log alerts.
*   **Priority:** High

---

### 3. References
*   [Monitor cloud flow runs in Power Automate](https://learn.microsoft.com/en-us/power-automate/monitor-workflows)
*   [Troubleshoot cloud flow failures](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures)
