# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 20: Browserflow Integration (No-Code Browser Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Install the Browserflow Chrome Extension](#step-1-install-the-browserflow-chrome-extension)
*   [Step 2: Create a New Flow in the Dashboard](#step-2-create-a-new-flow-in-the-dashboard)
*   [Step 3: Add Navigation and Form Login Steps](#step-3-add-navigation-and-form-login-steps)
*   [Step 4: Configure Wait States and DOM Selectors](#step-4-configure-wait-states-and-dom-selectors)
*   [Step 5: Setup Loop Elements for Table Rows](#step-5-setup-loop-elements-for-table-rows)
*   [Step 6: Configure File Download Actions](#step-6-configure-file-download-actions)
*   [Step 7: Connect Browserflow Webhooks to n8n](#step-7-connect-browserflow-webhooks-to-n8n)
*   [Step 8: Construct the Google Drive Upload Workflow](#step-8-construct-the-google-drive-upload-workflow)
*   [Step 9: End-to-End Harvesting Run & Verification](#step-9-end-to-end-harvesting-run--verification)

---

This step-by-step guide walks you through installing Browserflow, recording login steps, looping through tables to download files, and automating Google Drive uploads.

---

### Step 1: Install the Browserflow Chrome Extension
Install the browser companion:

1.  Open Google Chrome and navigate to the [Chrome Web Store](https://chromewebstore.google.com/).
2.  Search for **Browserflow**.
3.  Click **Add to Chrome** to install the extension.
4.  Pin the extension icon in your browser toolbar.

---

### Step 2: Create a New Flow in the Dashboard
1.  Click the Browserflow extension icon.
2.  Click **Open Dashboard**.
3.  In the dashboard, click **Create Flow**.
4.  Name the flow: `Supplier-Invoice-Downloader`.

---

### Step 3: Add Navigation and Form Login Steps
Configure the login automation:

1.  Add a **Navigate** step:
    *   URL: `https://sandbox.supplierportal.com/login` (or your target portal URL).
2.  Add a **Type Text** step:
    *   Click the target icon, then click the email input box on the page.
    *   Verify the selector shows: `input#email` or `input[type="email"]`.
    *   Text: `finance@mycompany.com`.
3.  Add a second **Type Text** step:
    *   Select the password input box.
    *   Verify the selector shows: `input#password` or `input[type="password"]`.
    *   Text: `secretpassword`.
4.  Add a **Click** step:
    *   Select the submit button.
    *   Verify the selector shows: `button[type="submit"]` or `.btn-primary`.

---

### Step 4: Configure Wait States and DOM Selectors
Avoid errors caused by slow-loading pages:

1.  Add a **Wait for Selector** step:
    *   Selector: `table.invoice-table` (or the selector for your dashboard's main table).
    *   Timeout: `10000` (10 seconds).

---

### Step 5: Setup Loop Elements for Table Rows
Iterate through invoice list rows:

1.  Add a **Loop Elements** action block:
    *   Selector: `table.invoice-table tr.invoice-row`.
2.  Within the loop, add a **Click** action:
    *   Selector: `a.download-pdf` (relative to the current loop item).

---

### Step 6: Configure File Download Actions
Configure download handling:

1.  In the flow settings, set the **Default Download Folder** to a dedicated local directory (e.g. `C:\Users\user\Downloads\harvested_invoices`).
2.  Ensure that automatic file saving is enabled in Chrome settings to prevent download confirmation dialogs.

---

### Step 7: Connect Browserflow Webhooks to n8n
Notify n8n when the flow finishes:

1.  At the end of your Browserflow steps, add an **HTTP POST Webhook** step.
2.  Set the Target URL to your n8n webhook receiver.
3.  Configure the payload to send metadata:
    ```json
    {
      "flow_name": "Supplier-Invoice-Downloader",
      "status": "completed",
      "download_folder": "C:\\Users\\user\\Downloads\\harvested_invoices"
    }
    ```

---

### Step 8: Construct the Google Drive Upload Workflow
Set up n8n to sync the downloaded files:

1.  Add a **Webhook Node** listening for POST requests from Step 7.
2.  Add a **Read Binary Files Node** to read the downloaded PDFs from the local directory.
    *   File Path: `C:\Users\user\Downloads\harvested_invoices\*.pdf`.
3.  Add a **Google Drive Node**:
    *   Action: **Upload File**.
    *   Select your target folder.
    *   Map the file input from the previous node.
4.  Add a **Slack Node** to notify the team:
    `"✅ Invoices harvested. Google Drive updated with new PDF files."`
5.  Activate the n8n workflow.

---

### Step 9: End-to-End Harvesting Run & Verification
1.  Clear your local folder: `C:\Users\user\Downloads\harvested_invoices`.
2.  In the Browserflow panel, click **Run Flow**.
3.  Watch the browser: verify it logs in, navigates to the table, and downloads the PDFs.
4.  Check your Google Drive folder: confirm the new invoice PDFs appear.
5.  Check Slack: verify the completion notification is posted.
