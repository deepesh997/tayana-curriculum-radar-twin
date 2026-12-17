# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 4: Build a Product Catalog Synchronization Workflow (Step-by-Step Guide)

This guide walks you through building a Product Catalog Synchronization Workflow. You will pre-create OneDrive folders, provision SharePoint ERP and local operational tables, set Recurrence timers, configure state-tracking text files, query modified rows, establish loop concurrency, check consistency (SharePoint SKU lookups and REST API GETs), perform inserts/updates (POST/PUT methods), update timestamp files, and capture run outages.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create the following folders:
    *   `CatalogSync` (folder for state tracking files)
    *   `SyncLogs` (folder for error log files)
5.  Inside `/PowerAutomateWork/CatalogSync/`, upload a blank text file named: `last_catalog_sync.txt`.
    *   Open `last_catalog_sync.txt` -> paste a baseline timestamp: `2026-01-01T00:00:00Z` -> save the file.
6.  Confirm target directories and files exist.

---

### Step 2: Execute SharePoint lists Provisioning Scripts

Create the ERP product catalog table (source) and local operational database table (target).

1.  Open your database query tool.
2.  Execute the following script to provision both tables:
    **List Column Specifications (`CatalogInventory`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **SKU** | `SKU` | Single line of text | Target field |
| **Title** | `Title` | Single line of text | Target field |
| **Price** | `Price` | Currency / Number | Target field |
| **StockLevel** | `StockLevel` | Number | Target field |
| **LastModified** | `LastModified` | Date and Time | Target field |
| **SKU** | `SKU` | Single line of text | Target field |
| **Price** | `Price` | Currency / Number | Target field |
| **StockLevel** | `StockLevel` | Number | Target field |
| **IngestTime** | `IngestTime` | Date and Time | Target field |

3.  Confirm the tables are provisioned.

---

### Step 3: Initialize flow and Read Sync State Timestamp

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Scheduled**.
4.  Configure flow parameters:
    *   **Flow name:** `ProductCatalogSyncer`
    *   **Starting:** Select today's date, 12:00 AM.
    *   **Repeat every:** Select **1 Hour**.
5.  Click **Create**.
6.  Click **+ New step** below trigger -> select **Get file content - OneDrive for Business**. Rename it: `ReadLastSyncTime`.
    *   **File Identifier:** Select folder icon -> open `/PowerAutomateWork/CatalogSync/last_catalog_sync.txt`.

---

### Step 4: Query ERP Modifications and Configure Parallel Loop

Pull changed records and configure the loop to process changes.

1.  Click **+ New step** -> select **Get items - SharePoint**. Rename it: `QueryModifiedProducts`.
    *   Select Server, Database, and Table `Tbl_ERP_Products`.
    *   **Filter Query:** Select expression -> type:
        `LastModified gt '@{body('ReadLastSyncTime')}'`
        Click **OK**.
2.  Click **+ New step** -> select **Apply to each - Control**. Rename it: `LoopChangedProducts`.
    *   **Select an output:** Map to outputs of `QueryModifiedProducts` value.
3.  **Enable Concurrency settings:**
    *   Click the three dots (`...`) on `LoopChangedProducts` -> select **Settings**.
    *   Toggle **Concurrency Control** to **On**.
    *   Set **Degree of Parallelism** to `20`.
    *   Click **Done**.

---

### Step 5: Configure Operational SKU and REST API Storefront Lookups

Inside `LoopChangedProducts`, check if product parameters match.

1.  Inside the loop, click **Add an action** -> select **Get items - SharePoint**. Rename it: `QueryOperationalSKU`.
    *   Select Server, Database, and Table `Tbl_CatalogInventory`.
    *   **Filter Query:** Type: `SKU eq '@{item()?['SKU']}'`.
2.  Click **Add an action** -> select **HTTP - HTTP**. Rename it: `QueryEcomSKU`.
    *   **Method:** Select **GET**.
    *   **URI:** Type: `https://jsonplaceholder.typicode.com/posts/@{item()?['SKU']}`.
    *   Configure settings: Click `...` -> select **Settings** -> toggle **Status Codes** or check error rules if needed. For this validation lab, a standard GET request serves as the mock.

---

### Step 6: Configure Operational Inventory Ingestion (SharePoint Upserts)

1.  Inside the loop, click **Add an action** -> select **Condition - Control**. Rename it: `CheckOperationalExistence`.
    *   **Left Value:** Select expression -> type: `length(outputs('QueryOperationalSKU')?['body/value'])`. Click **OK**.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `0`.
2.  Configure `CheckOperationalExistence` branches:
    *   **If Yes (New SKU - Insert):**
        *   Add action: **Create item - SharePoint**. Select table `Tbl_CatalogInventory`. Map SKU, Price, StockLevel, IngestTime (`utcNow()`).
    *   **If No (Existing SKU - Update):**
        *   Add action: **Update item - SharePoint**. Select table `Tbl_CatalogInventory`. Row ID maps to `SKU`. Map Price and StockLevel.

---

### Step 7: Configure storefront Catalog Ingestion (POST vs. PUT)

1.  Inside the loop, click **Add an action** -> select **Condition - Control**. Rename it: `CheckStorefrontExistence`.
    *   **Left Value:** Select expression -> type: `outputs('QueryEcomSKU')?['statusCode']`. Click **OK**.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `404`.
2.  Configure `CheckStorefrontExistence` branches:
    *   **If Yes (New listing - POST):**
        *   Add action: **HTTP - HTTP**.
            *   **Method:** Select **POST**.
            *   **URI:** Type: `https://jsonplaceholder.typicode.com/posts`.
            *   **Headers:** `Content-Type` set to `application/json`.
            *   **Body:** Pass SKU, Title, Price, StockLevel.
    *   **If No (Existing listing - PUT):**
        *   Add action: **HTTP - HTTP**.
            *   **Method:** Select **PUT**.
            *   **URI:** Type: `https://jsonplaceholder.typicode.com/posts/@{item()?['SKU']}`.
            *   **Headers:** `Content-Type` set to `application/json`.
            *   **Body:** Pass updated Price and StockLevel parameters.

---

### Step 8: Update Sync State Timestamp and Capture Failures

1.  **Below the LoopChangedProducts loop** (outside the loop at the very bottom), click **Add an action** -> select **Create file - OneDrive for Business**. Rename it: `UpdateSyncTimestamp`.
    *   **Folder Path:** Select `/PowerAutomateWork/CatalogSync`.
    *   **File Name:** Type `last_catalog_sync.txt`.
    *   **File Content:** Select expression -> type: `utcNow()`. Click **OK**.
    *   *Note: Ensure Overwrite is set to True.*
2.  Click **+ New step** -> select **Append to text file - OneDrive for Business**. Rename it: `LogSyncErrors`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/catalog_sync_errors.txt`.
    *   **File Content:** Select expression -> type:
        `concat('Failed catalog sync run - Time: ', utcNow(), decodeUriComponent('%0A'))`
        Click **OK**.
3.  **Configure Run After:**
    *   Click the three dots (`...`) icon on `LogSyncErrors` -> select **Configure run after**.
    *   Check: **has failed**, **is skipped**, and **has timed out** on `UpdateSyncTimestamp`.
    *   Uncheck **is successful** and click **Done**.
4.  Click **Save**.

---

### Step 9: E2E Validation Run

1.  Open your database query tool and seed a record into the ERP table:
    **List Column Specifications (`SharePoint List Schema`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **VALUES** | `VALUES` | Single line of text | Target field |

2.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
3.  Confirm the flow triggers. Verify the **Insert** and **POST** branches execute.
4.  Verify operational database:
    `SELECT * FROM Tbl_CatalogInventory WHERE SKU = 'SKU-1001';`. Confirm details match.
5.  Open OneDrive `/PowerAutomateWork/CatalogSync/last_catalog_sync.txt`: confirm timestamp updates to the run time.
6.  **Test Modification:** Execute SharePoint to update price and LastModified timestamp:
    **List Column Specifications (`SharePoint List Schema`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **UPDATE** | `UPDATE` | Single line of text | Target field |
| **SET** | `SET` | Single line of text | Target field |
| **WHERE** | `WHERE` | Single line of text | Target field |

7.  Run the test flow again. Verify that the **Update** and **PUT** branches execute, updating targets.

---

### Step 10: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **OData query fails with Date syntax error** | Bad timestamp format in OData filter. | Ensure the OneDrive state text file `/last_catalog_sync.txt` stores date strings formatted as ISO 8601 (e.g. `2026-07-28T12:00:00Z`). Wrap variables correctly in SharePoint filters: `LastModified gt '@{body('ReadLastSyncTime')}'`. |
| **HTTP Action GET returns 404 block** | API mock endpoints return 404 for arbitrary SKU strings. | In intermediate mock test runs, use numeric IDs (e.g. `1` to `10`) as SKUs since the jsonplaceholder endpoint contains posts from `1` to `100`. |

*For general troubleshooting support, consult [Microsoft Learn: Troubleshooting flow run issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
