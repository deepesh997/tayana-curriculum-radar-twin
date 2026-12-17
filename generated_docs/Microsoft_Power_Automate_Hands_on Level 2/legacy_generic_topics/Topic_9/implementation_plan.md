# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Build a Custom REST API Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Implementation Plan: Level 2 - Topic 9 - Build a Custom REST API Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Overview

This implementation plan provides step-by-step instructions for building a **Custom REST API Integration Workflow** in Microsoft Power Automate. The flow polls an external REST API on an hourly schedule, authenticates using an API Key stored in an Environment Variable, parses the JSON response, inserts records into SharePoint Online, and handles failures with retry logic and error logging.

**Target API (public test endpoint)**: `https://jsonplaceholder.typicode.com/posts`
*(This is a free, public REST API with no real authentication — the API Key pattern is simulated for training purposes.)*

---

### 3. Pre-Implementation Setup

#### Step 1: Create OneDrive Folders
1.  Open a browser and go to [https://onedrive.live.com](https://onedrive.live.com) (or OneDrive for Business via M365).
2.  Navigate to the root of **My Files**.
3.  Create the following folder structure:
    *   `/PowerAutomateWork/APILogs/`
4.  Click **New → Folder**, name it `PowerAutomateWork`, then open it and create the sub-folder `APILogs`.

#### Step 2: Create the SharePoint Online List
1.  Open [https://www.microsoft365.com](https://www.microsoft365.com) and navigate to **SharePoint**.
2.  Open your **developer site collection** (e.g., `https://yourtenant.sharepoint.com/sites/dev`).
3.  Click **New → List**, select **Blank List**, and name it `APIRecords`.
4.  In the list, click **Add column** and add the following columns:

| Column Name | Column Type | Notes |
| :--- | :--- | :--- |
| `Title` | Single line of text | Default column — rename label to "Post ID" |
| `PostTitle` | Single line of text | Store the post title |
| `Body` | Multiple lines of text | Store the post body content |
| `UserID` | Number | Store the user ID from API |
| `SyncTime` | Date and Time | Include time; store the sync timestamp |

5.  Click **Save** on each column. Verify the list has 5 columns including the default `Title`.

#### Step 3: Create the Environment Variable (API Key)
1.  Open **Power Automate** at [https://make.powerautomate.com](https://make.powerautomate.com).
2.  In the left navigation, click **Solutions**.
3.  Click **New solution**, name it `APIIntegrationSolution`, set Publisher to your developer publisher, and click **Create**.
4.  Open the new solution, click **New → More → Environment variable**.
5.  Configure the variable:
    *   **Display Name**: `APIKey`
    *   **Name**: `env_APIKey`
    *   **Data Type**: `Secret`
    *   **Current Value**: `demo-api-key-12345` *(a placeholder value for training)*
6.  Click **Save**.

---

### 4. Build the Flow

#### Step 4: Create a New Cloud Flow
1.  In Power Automate, click **Create** in the left navigation.
2.  Select **Scheduled cloud flow**.
3.  Configure:
    *   **Flow name**: `Custom REST API Integration`
    *   **Starting**: Today's date
    *   **Repeat every**: `1 Hour`
4.  Click **Create**.

---

#### Step 5: Initialize the API Key Variable
1.  Click **+ New step**.
2.  Search for and select **Initialize variable** (Variables connector).
3.  Configure:
    *   **Name**: `APIKey`
    *   **Type**: `String`
    *   **Value**: Click in the value field, go to **Expression**, and type:
        ```
        parameters('env_APIKey')
        ```
        Click **OK**.
4.  Rename the action to `Init APIKey Variable`.

> **Note**: The `parameters()` expression references your **Environment Variable** by its schema name. This keeps the secret out of the visible flow definition.

---

#### Step 6: Add the HTTP GET Action
1.  Click **+ New step**.
2.  Search for **HTTP** and select the **HTTP** action (Premium connector — the lightning bolt icon).
3.  Configure the HTTP action:
    *   **Method**: `GET`
    *   **URI**: `https://jsonplaceholder.typicode.com/posts`
    *   **Headers**: Click **Add new item** and enter:
        *   Key: `x-api-key`
        *   Value: Click in the value field, select **Dynamic content**, then select `APIKey` (from the variable initialized in Step 5).
4.  Configure **Retry Policy**:
    *   Click the `...` (three-dot menu) on the HTTP action → **Settings**.
    *   Under **Retry Policy**, set:
        *   **Type**: `Fixed interval`
        *   **Count**: `3`
        *   **Interval**: `PT60S`
    *   Click **Done**.
5.  Rename the action to `GET Posts from API`.

---

#### Step 7: Add the Parse JSON Action
1.  Click **+ New step**.
2.  Search for **Parse JSON** (Data Operation connector).
3.  Configure:
    *   **Content**: Click in the field, go to **Dynamic content**, and select `Body` from the `GET Posts from API` action.
    *   **Schema**: Click **Generate from sample**, paste the following sample JSON, and click **Done**:
        ```json
        [
          {
            "userId": 1,
            "id": 1,
            "title": "Sample post title",
            "body": "Sample post body content"
          }
        ]
        ```
    *   Power Automate will generate a schema recognizing `userId`, `id`, `title`, and `body` fields.
4.  Rename the action to `Parse API Response`.

---

#### Step 8: Add the Apply to Each Loop
1.  Click **+ New step**.
2.  Search for **Apply to each** (Control connector).
3.  In the **Select an output from previous steps** field, go to **Dynamic content** and select `Body` from the `Parse API Response` action.
    *   Power Automate automatically wraps the action in a loop — this iterates over each record in the JSON array.
4.  Rename the action to `Loop Each Post`.

---

#### Step 9: Add SharePoint Create Item (Inside the Loop)
1.  **Inside** the `Loop Each Post` loop, click **Add an action**.
2.  Search for **SharePoint** and select **Create item**.
3.  Configure:
    *   **Site Address**: Select your developer SharePoint site.
    *   **List Name**: `APIRecords`
    *   **Title** (Post ID): Go to **Dynamic content** → select `id` (from `Parse API Response`).
    *   **PostTitle**: Go to **Dynamic content** → select `title`.
    *   **Body**: Go to **Dynamic content** → select `body`.
    *   **UserID**: Go to **Dynamic content** → select `userId`.
    *   **SyncTime**: Go to **Expression** → type `utcNow()` → click **OK**.
4.  Rename the action to `Insert Post to SharePoint`.

> **Note**: Power Automate automatically wraps the SharePoint action in an inner **Apply to each** if it detects an array token. If prompted, confirm the auto-apply behavior — or ensure you're selecting tokens from **Parse API Response** (the current item), not from the outer HTTP body.

---

#### Step 10: Add a Success Notification Email (After the Loop)
1.  Click **+ New step** (after the `Loop Each Post` block, not inside it).
2.  Search for **Send an email (V2)** (Office 365 Outlook connector).
3.  Configure:
    *   **To**: Your M365 email address.
    *   **Subject**: `API Sync Completed - Posts Inserted Successfully`
    *   **Body**:
        ```
        API sync run completed at: [utcNow()]
        Endpoint: https://jsonplaceholder.typicode.com/posts
        Status: All records inserted into SharePoint APIRecords list.
        ```
        Replace `[utcNow()]` with the expression `utcNow()` inserted via the **Expression** tab.
4.  Rename the action to `Send Success Notification`.

---

#### Step 11: Configure Error Handling for HTTP Failures
1.  Click **+ New step** (after the `Send Success Notification` action).
2.  Search for **Condition** (Control connector) and add it.
3.  Click the `...` on the Condition action → **Configure run-after**.
4.  In the **Configure run-after** panel:
    *   **Uncheck** `is successful`.
    *   **Check** `has failed` and `has timed out`.
    *   Click **Done**.
5.  Inside the Condition card, configure the condition to check the HTTP status code:
    *   **Left side**: Go to **Expression** → type `outputs('GET_Posts_from_API')?['statusCode']` → click **OK**.
    *   **Operator**: `is greater than or equal to`
    *   **Right side**: `400`
6.  Rename the Condition to `Check HTTP Error Code`.

---

#### Step 12: Add Error Log Write (In the "Yes" Branch of Condition)
1.  Inside the **If Yes** branch of the `Check HTTP Error Code` condition, click **Add an action**.
2.  Search for **OneDrive** → select **Append file** (OneDrive for Business connector).
3.  Configure:
    *   **File Path**: `/PowerAutomateWork/APILogs/api_errors.txt`
    *   **Content**: Go to **Expression** and enter:
        ```
        concat('[', utcNow(), '] | Status: ', string(outputs('GET_Posts_from_API')?['statusCode']), ' | Endpoint: /posts | Message: ', body('GET_Posts_from_API'))
        ```
        Click **OK**.
4.  Rename the action to `Log API Error`.

---

#### Step 13: Add Failure Notification Email (In the "Yes" Branch)
1.  Still inside the **If Yes** branch, click **Add an action** after `Log API Error`.
2.  Search for **Send an email (V2)** and add it.
3.  Configure:
    *   **To**: Your M365 email address.
    *   **Subject**: `API Sync Failed - Action Required`
    *   **Body**:
        ```
        API sync failed at: [utcNow()]
        HTTP Status Code: [statusCode]
        Please review the error log at: /PowerAutomateWork/APILogs/api_errors.txt
        ```
        Insert dynamic values using expressions.
4.  Rename to `Send Failure Notification`.

---

#### Step 14: Save and Test the Flow
1.  Click **Save** in the top-right corner of the flow designer.
2.  Click **Test** → **Manually** → **Run flow**.
3.  Monitor the run in the **Flow run history** panel.
4.  Verify:
    *   The HTTP action returns **Status 200**.
    *   Parse JSON generates tokens correctly.
    *   SharePoint list `APIRecords` contains newly inserted records.
    *   The success email is received in your inbox.

---

### 5. Complete Flow Architecture

```
[Trigger: Recurrence – Every 1 Hour]
  → [Initialize Variable: APIKey]
  → [HTTP GET: GET Posts from API]
      (Retry: Fixed, 3x, PT60S)
      (Header: x-api-key: [APIKey])
  → [Parse JSON: Parse API Response]
  → [Apply to each: Loop Each Post]
      → [SharePoint Create item: Insert Post to SharePoint]
  → [Send an email (V2): Send Success Notification]
  → [Condition: Check HTTP Error Code]    ← runs only on HTTP failure
      If Yes (statusCode >= 400):
          → [Append file: Log API Error]
          → [Send an email (V2): Send Failure Notification]
```

---

### 6. References
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure Retry Policy for HTTP Action](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures#configure-retry-policy)
*   [Environment Variables in Power Platform](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Parse JSON Action](https://learn.microsoft.com/en-us/power-automate/data-operations#parse-json)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [SharePoint Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
