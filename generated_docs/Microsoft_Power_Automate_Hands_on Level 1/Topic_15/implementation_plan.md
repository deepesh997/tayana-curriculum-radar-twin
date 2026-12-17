# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 15: Pagination (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Pagination** in Power Automate. You will build an automated workflow to fetch a large list of items, configure the connector settings to enable Pagination with a custom threshold limit, and log the counts.

---

### Step 1: Pre-Create the Directories in OneDrive

Create folders for pagination testing.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `Pagination`.
4. Open `Pagination` and create two subfolders:
   * `PaginationIncoming` (folder containing our data items)
   * `PaginationLogs` (folder where the audit receipts are saved)
5. Verify folder paths exist.

---

### Step 2: Initialize the Pagination Sandbox Flow

Create a new automated flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Pagination_Threshold_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Add File Listing Action and Turn On Pagination

Add the OneDrive listing card and configure it to loop through pages of records.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **List files in folder - OneDrive for Business**. Rename this action to: `ListAllFiles`.
   * **Folder:** Select `/PowerAutomateWork/Pagination/PaginationIncoming`.
3. **Configure Pagination Settings:**
   * In the top-right corner of the `ListAllFiles` card, click the three dots (`...`) -> select **Settings**.
   * Locate the **Pagination** option at the top of the settings panel.
   * Toggle the switch to **On**.
   * In the **Threshold** text box, enter the limit: `1000`.
   * Click **Done**.
   * *Note: When pagination is turned ON, the OneDrive API is allowed to return up to 1,000 files in a single run. If it was turned OFF, the connector would only return the default limit (which is 100 or 500 depending on the account type).*

---

### Step 4: Count Retrieved Items and Export Log

Add a card to count the returned array and write a log file.

1. Click **Add an action** below the `ListAllFiles` card.
2. Search and select: **Compose - Data Operations**. Rename this action to: `CountFiles`.
   * **Inputs:** Select **Expression (fx)** tab -> enter the count formula:
     `length(outputs('ListAllFiles')?['body/value'])`
     Click **Add**.
3. Click **Add an action** below the `CountFiles` card.
4. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/Pagination/PaginationLogs`.
   * **File Name:** `receipt.txt` (overwrite is enabled).
   * **File Content:** Type:
     `Pagination Audit: Total files retrieved from the directory is [Select Outputs from CountFiles].`
5. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 5: Test and Verify Pagination Thresholds

To verify pagination behaves correctly, we need to compare runs before and after the setting is enabled.

1. **Verify Default Behavior (Pagination Off):**
   * Edit the flow. Open the settings of `ListAllFiles`. Toggle **Pagination** to **Off**. Click **Done** and **Save**.
   * Go to OneDrive and upload a large number of dummy files (e.g. 150 files) to `/PowerAutomateWork/Pagination/PaginationIncoming/`.
     *(Note: If you are using a personal free OneDrive account, the standard non-paginated API limit is 100 files).*
   * Run the flow manually.
   * Open the execution trace and check the **CountFiles** card output.
   * Confirm the output is capped at `100` (or `500` for business accounts), even though you uploaded more files.

2. **Verify Paginated Behavior (Pagination On):**
   * Edit the flow again. Open settings on `ListAllFiles`. Toggle **Pagination** to **On** and set threshold to `1000`. Click **Done** and **Save**.
   * Run the flow again.
   * Open the execution trace. Check the **CountFiles** output.
   * Confirm the output now displays the exact count of files uploaded (e.g. `150`).
   * Open OneDrive `/PowerAutomateWork/Pagination/PaginationLogs/receipt.txt`. Confirm the file records the correct count.
   * *This confirms the pagination engine successfully queried all pages of records.*
 Richmond, USA

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **List files returns incomplete count** | Pagination setting disabled. | Click Settings on the List files card, toggle Pagination to On, and set threshold to 1000. |
