# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 7: Build a Database Synchronization Engine (Step-by-Step Guide)

This guide walks you through building a Bidirectional Database Synchronization Engine. You will pre-create OneDrive folders, provision Dataverse and SharePoint Online product tables, package components inside Solutions, construct Flow A (Dataverse-to-SharePoint) with loop termination gates, construct Flow B (SharePoint-to-Dataverse scheduled delta sweeps) with loop prevention filters, write upserts, and capture execution outages.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder: `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/SyncLogs`.

---

### Step 2: Provision Tables in Dataverse and SharePoint Online

Set up the Product Catalog tables in both databases.

1.  **Dataverse Setup:**
    *   Navigate to `https://make.powerapps.com/` -> click **Tables** -> click **+ New table**.
    *   **Display name:** `ProductCatalog` -> Schema name: `crxxx_ProductCatalog` -> click **Save**.
    *   Add custom columns:
        *   `ProductID` Column: Type **Single line of text** -> mark Required -> Save.
        *   `ProductName` Column: Type **Single line of text** -> Save.
        *   `Price` Column: Type **Decimal number** -> Save.
        *   `SyncSource` Column: Type **Single line of text** -> Save.
        *   `LastSyncTime` Column: Type **Date and time** -> Save.
    *   Click **Save Table**.
2.  **SharePoint Online Setup:**
    *   Open your database query tool and execute the script:
        **List Column Specifications (`ProductCatalog`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ProductID** | `ProductID` | Single line of text | Target field |
| **ProductName** | `ProductName` | Single line of text | Target field |
| **Price** | `Price` | Currency / Number | Target field |
| **SyncSource** | `SyncSource` | Single line of text | Target field |
| **LastModified** | `LastModified` | Date and Time | Target field |

    *   Confirm the table is provisioned.
*   *Official Reference:* [Create and edit tables in Microsoft Dataverse](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-tables-portal).

---

### Step 3: Initialize Solution Package

1.  Open the Power Automate Maker portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the left sidebar -> click **+ New solution**.
3.  Configure parameters:
    *   **Display name:** `BidirectionalSyncEngine`
    *   **Publisher:** Select Default Publisher.
4.  Click **Create**.
*   *Official Reference:* [Solutions overview in Power Automate](https://learn.microsoft.com/en-us/power-automate/overview-solution-flows).

---

### Step 4: Build Flow A (Dataverse to SharePoint Synchronization)

1.  Inside Solution `BidirectionalSyncEngine`, click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Automated**.
2.  **Flow name:** `FlowA_DataverseToSharePoint` -> Select trigger **When a row is added, modified or deleted - Microsoft Dataverse**. Click **Create**.
3.  Configure trigger parameters:
    *   **Change type:** Select **Added or Modified**.
    *   **Table name:** Select `ProductCatalog` (`crxxx_ProductCatalog`).
    *   **Scope:** Select **Organization**.
4.  **Configure Loop Prevention Gate:**
    *   Click **+ New step** -> select **Condition - Control**. Rename it: `CheckFlowALoopGate`.
        *   **Left Value:** Map to trigger **SyncSource** (`crxxx_syncsource`) dynamic token.
        *   **Operator:** Select **is equal to**.
        *   **Right Value:** Type `SharePoint`.
    *   Configure `CheckFlowALoopGate` branches:
        *   **If Yes (Loop detected - Terminate):**
            *   Add action: **Terminate - Control**. Set Status to **Succeeded**.
        *   **If No (User edit - Sync to SharePoint):**
            *   Add SharePoint Lookup and Ingestion steps inside this branch in Step 5.

---

### Step 5: Configure SharePoint Ingestion inside Flow A

1.  Inside Flow A's `CheckFlowALoopGate` **If No** branch, click **Add an action** -> select **Get items - SharePoint**. Rename it: `LookupSharePointProduct`.
    *   Select Server, Database, and Table `ProductCatalog_MasterList`.
    *   **Filter Query:** Type: `ProductID eq '@{triggerBody()?['crxxx_productid']}'`.
2.  Click **Add an action** -> select **Condition - Control**. Rename it: `CheckProductExistence`.
    *   **Left Value:** Select expression -> type: `length(outputs('LookupSharePointProduct')?['body/value'])`. Click **OK**.
    *   **Operator:** Select **is equal to**.
    *   **Right Value:** Type `0`.
3.  Configure `CheckProductExistence` branches:
    *   **If Yes (New SKU - Insert):**
        *   Add action: **Create item - SharePoint**. Select table `ProductCatalog_MasterList`.
            *   Map ProductID, ProductName, Price.
            *   **SyncSource:** Type `Dataverse` (flags Flow A wrote this row).
            *   **LastModified:** Select expression -> type `utcNow()`. Click **OK**.
    *   **If No (Existing SKU - Update):**
        *   Add action: **Update item - SharePoint**. Select table `ProductCatalog_MasterList`.
            *   **Row ID:** Map to SKU. Map ProductName and Price.
            *   **SyncSource:** Type `Dataverse`.
            *   **LastModified:** Select expression -> type `utcNow()`. Click **OK**.
4.  Save and close Flow A.

---

### Step 6: Build Flow B (SharePoint to Dataverse Synchronization Scheduled Sweep)

1.  Inside Solution `BidirectionalSyncEngine`, click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Scheduled**.
2.  **Flow name:** `FlowB_SharePointToDataverse` -> set execution interval to repeat every **5 Minutes**. Click **Create**.
3.  Click **+ New step** -> select **Get items - SharePoint**. Rename it: `QueryModifiedSharePointProducts`.
    *   Select Server, Database, and Table `ProductCatalog_MasterList`.
    *   **Filter Query:** Type: `SyncSource ne 'Dataverse'` (excludes items written by Flow A, preventing loops).
4.  Click **+ New step** -> select **Apply to each - Control**. Rename it: `LoopModifiedProducts`.
    *   **Select an output:** Map to outputs of `QueryModifiedSharePointProducts` value.
    *   Click `...` -> select **Settings** -> toggle Concurrency Control to **On** -> set Parallelism slider to `20`. Click **Done**.
5.  **Configure Dataverse Ingestion inside loop:**
    *   Inside the loop, click **Add an action** -> select **List rows - Microsoft Dataverse**. Rename it: `QueryDataverseSKU`.
        *   **Table name:** Select `ProductCatalog`.
        *   **Filter rows:** Type: `crxxx_productid eq '@{item()?['ProductID']}'`.
    *   Click **Add an action** -> select **Condition - Control**. Rename it: `CheckDataverseSKUExistence`.
        *   **Left Value:** Select expression -> type: `length(outputs('QueryDataverseSKU')?['body/value'])`. Click **OK**.
        *   **Operator:** Select **is equal to**.
        *   **Right Value:** Type `0`.
        *   **If Yes (New SKU - Insert):**
            *   Add action: **Add a new row - Microsoft Dataverse**. Select table `ProductCatalog`. Map ProductID, Name, Price, set **SyncSource** to `SharePoint`, and **LastSyncTime** to `utcNow()`.
        *   **If No (Existing SKU - Update):**
            *   Add action: **Update a row - Microsoft Dataverse**. Select table `ProductCatalog`. Row ID maps to the primary key guid returned by `QueryDataverseSKU`. Map Name, Price, set **SyncSource** to `SharePoint`, and **LastSyncTime** to `utcNow()`.
6.  Save Flow B.

---

### Step 7: Configure exceptions Logging

1.  In both flows, add the **Append to text file - OneDrive for Business** action at the bottom of the canvas (outside loops/conditions). Rename it: `LogSyncFailure`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/bidirectional_errors.txt`.
    *   **File Content:** Select expression -> type:
        `concat('Failed synchronization transaction on Product ID: ', item()?['ProductID'], ' - Time: ', utcNow(), decodeUriComponent('%0A'))`
        Click **OK**.
2.  Configure Run After: Click `...` on `LogSyncFailure` -> select **Configure run after** -> check **has failed**, **is skipped**, and **has timed out** on the preceding execution block -> click **Done**.

---

### Step 8: E2E Verification Run

1.  **Test SharePoint to Dataverse (Flow B):**
    *   Insert a product directly in SharePoint:
        **List Column Specifications (`SharePoint List Schema`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **VALUES** | `VALUES` | Single line of text | Target field |

    *   Run Flow B manually or wait 5 minutes.
    *   Confirm Flow B triggers, searches Dataverse, inserts the row, and sets `crxxx_syncsource` to `'SharePoint'`.
    *   Confirm Flow A triggers (due to the Dataverse insert) but terminates at the loop gate check.
2.  **Test Dataverse to SharePoint (Flow A):**
    *   Add a row in Dataverse: ProductID = `P-902`, Name = `Vesta Core`, Price = `750.00`, SyncSource = `Dataverse`, LastSyncTime = `utcNow()`.
    *   Confirm Flow A triggers, checks loop gate (source is not SharePoint), queries SharePoint, and inserts the row in `ProductCatalog_MasterList` with `SyncSource` = `'Dataverse'`.
    *   Verify Flow B runs next but ignores `P-902` due to the OData filter `SyncSource ne 'Dataverse'`, avoiding infinite loops.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Flows trigger infinite echo loop** | Loop gates are missing or SyncSource fields are not mapped. | Ensure the SharePoint Insert/Update actions in Flow A set `SyncSource` to `Dataverse`. Ensure Dataverse Add/Update actions in Flow B set `SyncSource` to `SharePoint`. Confirm trigger filters evaluate these origin strings before upserting. |
| **Dataverse Update fails: row not found** | Flow B Update maps to ProductID string instead of guid. | In the Dataverse Update a row action, the Row ID parameter requires the internal Dataverse primary key GUID, not the customer SKU code. Use the dynamic GUID token returned by the preceding **List rows** action. |

*For general troubleshooting support, consult [Microsoft Learn: Troubleshooting flow run issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
