# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 1: Build a Multi-System Customer Data Synchronization Workflow (Step-by-Step Guide)

This guide walks you through building an enterprise-grade Customer Data Synchronization Workflow. You will pre-create OneDrive folders, configure columns and tables in Microsoft Dataverse and SharePoint Online, create an event-driven flow triggered by Dataverse changes, implement switch logic to route Create/Update/Delete operations, write database and API upserts, execute deletions, and handle exceptions.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder: `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/SyncLogs`.

---

### Step 2: Provision the Dataverse Customer Entity Table

Set up the primary table in Microsoft Dataverse to hold customer profiles.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left navigation sidebar -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `CustomerInfo`
    *   **Schema name:** `crxxx_CustomerInfo` (pre-assigned prefix).
4.  Click **Save**.
5.  In the columns table, add three custom columns:
    *   **CustomerID Column:** Click **+ New column** -> name it `CustomerID` -> type **Single line of text** -> mark as **Required** -> click **Save**.
    *   **FullName Column:** Click **+ New column** -> name it `FullName` -> type **Single line of text** -> click **Save**.
    *   **Email Column:** Click **+ New column** -> name it `Email` -> type **Single line of text** -> click **Save**.
    *   **SyncState Column:** Click **+ New column** -> name it `SyncState` -> select type **Choice**.
        *   Create choices: `Synced`, `Pending`, `OutOfSync`.
        *   Default value: `Pending`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.
*   *Official Reference:* [Create and edit tables in Microsoft Dataverse](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-tables-portal).

---

### Step 3: Execute SharePoint Legacy Table Provisioning Script

Create the destination SharePoint Online repository table.

1.  Open your database query tool.
2.  Execute the following script to provision the table:
    **List Column Specifications (`CustomerData`):**

| Field Display Name | Internal Column Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **CustomerID** | `CustomerID` | Single line of text | Target field |
| **FullName** | `FullName` | Single line of text | Target field |
| **EmailAddress** | `EmailAddress` | Single line of text | Target field |
| **SyncTime** | `SyncTime` | Date and Time | Target field |

3.  Confirm the table is provisioned.

---

### Step 4: Initialize Flow and Dataverse Event Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Automated**.
4.  Configure flow parameters:
    *   **Flow name:** `MultiSystemSyncPipeline`
    *   **Trigger:** Search and select **When a row is added, modified or deleted - Microsoft Dataverse**.
5.  Click **Create**.
6.  Configure trigger parameters:
    *   **Change type:** Select **Added or Modified or Deleted**.
    *   **Table name:** Select `CustomerInfo` (`crxxx_CustomerInfo`).
    *   **Scope:** Select **Organization** (captures all edits across the tenant).
7.  Click **Save**.
*   *Official Reference:* [Microsoft Dataverse Connector Trigger Details](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#when-a-row-is-added,-modified-or-deleted).

---

### Step 5: Configure the SdkMessage Switch Block

Route execution paths based on the modification type (Create, Update, Delete).

1.  Click **+ New step** below the Dataverse trigger -> select **Switch - Control**.
2.  **On:** Select the **SdkMessage** dynamic token from the trigger card.
3.  Configure Case branches:
    *   **Case 1 (Create Operations):**
        *   Type value: `Create`
    *   Click the `+` icon to add Case 2.
    *   **Case 2 (Update Operations):**
        *   Type value: `Update`
    *   Click the `+` icon to add Case 3.
    *   **Case 3 (Delete Operations):**
        *   Type value: `Delete`

---

### Step 6: Configure Case Create and Case Update (Logical Upserts)

You will build the same upsert logic inside Case `Create` and Case `Update`.

1.  Inside **Case 1 (Create)**:
    *   Click **Add an action** -> select **Get items - SharePoint**. Rename it: `QuerySharePointCustomer`.
        *   Select Server, Database, and Table `CustomerMasterList`.
        *   **Filter Query:** Type: `CustomerID eq '@{triggerBody()?['crxxx_customerid']}'`.
    *   Click **Add an action** -> select **HTTP - HTTP**. Rename it: `QueryAPICustomer`.
        *   **Method:** Select **GET**.
        *   **URI:** Type: `https://jsonplaceholder.typicode.com/users/@{triggerBody()?['crxxx_customerid']}`.
    *   Click **Add an action** -> select **Condition - Control**. Rename it: `CheckCustomerExistence`.
        *   **Left Value:** Select **Expression (fx)** -> type: `length(outputs('QuerySharePointCustomer')?['body/value'])`. Click **OK**.
        *   **Operator:** Select **is equal to**.
        *   **Right Value:** Type `0`.
        *   **If Yes (New Customer - Insert in SharePoint):**
            *   Add action: **Create item - SharePoint**. Select table `CustomerMasterList`. Map CustomerID, FullName, EmailAddress, SyncTime (`utcNow()`).
        *   **If No (Existing Customer - Update in SharePoint):**
            *   Add action: **Update item - SharePoint**. Select table `CustomerMasterList`. Row ID maps to `CustomerID`, and update fields.
    *   Click **Add an action** -> select **Condition - Control**. Rename it: `CheckAPICustomerExistence`.
        *   **Left Value:** Select **Expression (fx)** -> type: `outputs('QueryAPICustomer')?['statusCode']`. Click **OK**.
        *   **Operator:** Select **is equal to**.
        *   **Right Value:** Type `404` (meaning missing in external API).
        *   **If Yes (POST to API):**
            *   Add action: **HTTP - HTTP**. Method: **POST**, URI: `https://jsonplaceholder.typicode.com/users`, JSON body containing ID, Name, Email.
        *   **If No (PUT to API):**
            *   Add action: **HTTP - HTTP**. Method: **PUT**, URI: `https://jsonplaceholder.typicode.com/users/@{triggerBody()?['crxxx_customerid']}`, JSON body with updated fields.
    *   Click **Add an action** -> select **Update a row - Microsoft Dataverse**.
        *   **Table Name:** Select `CustomerInfo`.
        *   **Row ID:** Map to trigger **Row ID** token.
        *   **SyncState:** Select **Synced**.
2.  *Note:* Repeat these same steps inside **Case 2 (Update)**.

---

### Step 7: Configure Case Delete (Replicating Deletions)

1.  Inside **Case 3 (Delete)**:
    *   Click **Add an action** -> select **Delete item - SharePoint**. Select table `CustomerMasterList`.
        *   **Row ID:** Select **Expression (fx)** -> type: `triggerBody()?['crxxx_customerid']`. Click **OK**.
    *   Click **Add an action** -> select **HTTP - HTTP**.
        *   **Method:** Select **DELETE**.
        *   **URI:** Type: `https://jsonplaceholder.typicode.com/users/@{triggerBody()?['crxxx_customerid']}`.
*   *Official Reference:* [SharePoint Online Delete row (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#delete-row-(v2)).

---

### Step 8: Configure Exception Handling and Status Rollback

1.  **Below the Switch container** (outside the switch block), click **+ New step** -> select **Update a row - Microsoft Dataverse**. Rename it: `RollbackSyncStatus`.
    *   **Table Name:** Select `CustomerInfo`.
    *   **Row ID:** Map to trigger **Row ID** token.
    *   **SyncState:** Select **OutOfSync**.
2.  Click **+ New step** -> select **Append to text file - OneDrive for Business**. Rename it: `LogSyncFailures`.
    *   **File Path:** Specify `/PowerAutomateWork/SyncLogs/multi_sync_errors.txt`.
    *   **File Content:** Select **Expression (fx)** -> type:
        `concat('Failed synchronization for Customer ID: ', triggerBody()?['crxxx_customerid'], ' - Status: OutOfSync - Time: ', utcNow(), decodeUriComponent('%0A'))`
        Click **OK**.
3.  **Configure Run After:**
    *   Click the three dots (`...`) icon on the `RollbackSyncStatus` card -> select **Configure run after**.
    *   Check: **has failed**, **is skipped**, and **has timed out** on the preceding **Switch** block.
    *   Uncheck **is successful** and click **Done**.
4.  Click **Save**.

---

### Step 9: Test and Verify the Workflow

1.  Inside the flow designer, click **Test** -> select **Manually** -> click **Test**.
2.  Open a separate tab -> navigate to Power Apps portal -> open `CustomerInfo` table -> click **Edit in Excel** or click **+ New row** directly in Dataverse:
    *   **CustomerID:** `C-501`
    *   **FullName:** `Arthur Pendragon`
    *   **Email:** `arthur@camelot.org`
    *   **SyncState:** `Pending`
3.  Click Save/Add row.
4.  Confirm the flow triggers. Verify the **Create** branch executes.
5.  Query SharePoint Online: `SELECT * FROM CustomerMasterList WHERE CustomerID = 'C-501';`. Confirm the row is created with matching name and email.
6.  Check Dataverse row: confirm `SyncState` changes automatically to `Synced`.
7.  **Test Deletion:** Delete the client record from the Dataverse table. Confirm the **Delete** branch runs, purging the customer from SharePoint and sending the HTTP DELETE call.

---

### Step 10: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Dataverse Trigger fails: scope permissions** | Scope is set to User instead of Organization. | In the trigger card parameters, ensure **Scope** is set to **Organization**. Setting it to User will restrict trigger execution to your own edits only. |
| **HTTP Action fails: 415 Unsupported Media Type** | Missing content headers in POST/PUT. | Add a Header property to your HTTP cards: `Content-Type` set to `application/json`. |

*For more assistance, review [Microsoft Learn: Troubleshooting flow execution issues](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*
