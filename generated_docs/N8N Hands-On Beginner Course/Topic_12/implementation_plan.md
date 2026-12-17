# Implementation Plan: N8N Hands-On Beginner Course
## Topic 12: API & Data Storage Integration (Step-by-Step Guide)

This step-by-step guide walks you through combining the HTTP Request node with Google Sheets to fetch external data and store it in a spreadsheet. You will configure the API request, create a spreadsheet, map both standard and nested fields using dot notation, and run the workflow to observe n8n's automatic looping capability.

---

### Step 1: Create a New Workflow
1. Open your browser and log into your n8n workspace.
2. In the left navigation, click on **Workflows**.
3. Click the **Add workflow** button in the top-right corner.
4. Rename your workflow in the top-left corner to: `Topic 12 API & Data Storage Integration Workflow`.
5. Click the orange **Save** button.

---

### Step 2: Prepare Your Google Sheet
1. Open Google Sheets in your browser and create a new spreadsheet.
2. Rename the spreadsheet to `N8N API Storage Spreadsheet`.
3. In row 1 (the header row), type the following column headers exactly:
   *   Cell A1: `ID`
   *   Cell B1: `Name`
   *   Cell C1: `Email`
   *   Cell D1: `Company`
4. Copy your **Spreadsheet ID** from your browser's URL bar (the long string of characters between `/d/` and `/edit`).
5. Ensure your spreadsheet is shared as **Editor** with the Service Account email configured in your n8n instance (if using Service Account authentication).

---

### Step 3: Add and Configure the HTTP Request GET Node
*We will fetch an array of user profile data from a public API.*
1. Click the **Add first step** button in the center of the canvas grid.
2. Search for and select the **When clicking "Test workflow"** node (Manual Trigger).
3. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
4. Search for and select the **HTTP Request** node.
5. Rename the node to `Fetch API Users`.
6. Double-click the node to open the configuration:
   *   **Method:** Select `GET`.
   *   **URL:** Enter `https://jsonplaceholder.typicode.com/users`.
   *   **Authentication:** Select `None`.
7. Close the configuration panel. Hover over the `Fetch API Users` node and click the **Test step** icon.
8. Verify that the output panel displays a list (array) of 10 users in structured JSON format.

---

### Step 4: Add the Google Sheets Append Row Node
1. Click the output connector (`+` icon) on the right edge of the `Fetch API Users` node.
2. Search for and select the **Google Sheets** node.
3. Rename the node to `Store Users in Sheet`.
4. Double-click the node to configure it:
   *   **Credential Type:** Select your configured Google Sheets credentials.
   *   **Resource:** Select `Row`.
   *   **Operation:** Select `Append` (or `Append Row`).
   *   **Document:** Paste your copied Spreadsheet ID (or search for `N8N API Storage Spreadsheet`).
   *   **Sheet:** Select `Sheet1` (or whichever tab name you used).

---

### Step 5: Configure Dynamic and Nested Expressions
*We will map columns to the API data, including a nested company name.*
1. In the Google Sheets node configuration, look at the **Columns Mapping** section. Map the column headers from your spreadsheet to the corresponding API fields using expressions:
   *   **ID:** `{{ $json.id }}`
   *   **Name:** `{{ $json.name }}`
   *   **Email:** `{{ $json.email }}`
   *   **Company:** Click the expression box and type `{{ $json.company.name }}` (this resolves the nested `name` attribute inside the `company` object).
2. Close the configuration panel.

---

### Step 6: Run and Verify the Entire Workflow
1. Click the large orange **Test workflow** button at the bottom-center of the canvas.
2. Verify that both nodes turn green. Notice how the execution numbers on the `Store Users in Sheet` node indicate that it ran 10 times (once for each item in the array).
3. Open your Google Spreadsheet `N8N API Storage Spreadsheet`.
4. Verify that:
   *   10 user rows have been successfully appended to the sheet.
   *   The columns for `ID`, `Name`, and `Email` are correctly filled.
   *   The `Company` column successfully displays the nested company name (e.g. `Romaguera-Crona` for Leanne Graham).
5. Click **Save** in the top-right corner to save your workflow.
