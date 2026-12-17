# Implementation Plan: Tools Hands-On Course
## Topic 5: Airtable Integration (No-Code Database & Inventory Tracking)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register an Airtable Developer Account via Email on Deck](#step-1-register-an-airtable-developer-account-via-email-on-deck)
*   [Step 2: Create a Relational Base and Extract Identifiers](#step-2-create-a-relational-base-and-extract-identifiers)
*   [Step 3: Generate Personal Access Token (PAT) and Scope Access](#step-3-generate-personal-access-token-pat-and-scope-access)
*   [Step 4: Create a Product Record with Attachments & Supplier Link](#step-4-create-a-product-record-with-attachments--supplier-link)
*   [Step 5: Query Low Stock Records using filterByFormula](#step-5-query-low-stock-records-using-filterbyformula)
*   [Step 6: Configure Airtable Native Webhook Automations](#step-6-configure-airtable-native-webhook-automations)

---

This step-by-step configuration guide walks you through registering a dedicated testing Airtable account using a temporary email address, building relational tables, generating access tokens, running database queries, and setting up automated outbound webhooks.

---

### Step 1: Register an Airtable Developer Account via Email on Deck
Create an isolated sandbox workspace to test database structures and programmatic operations.

1.  Open your browser and navigate to the [Email on Deck App](https://www.emailondeck.com).
2.  Complete the captcha and click **Get Email**. Copy the temporary email address. **Note:** Keep this browser tab open.
3.  In a new tab, navigate to [Airtable Signup](https://airtable.com/signup).
4.  Paste the temporary email address and click **Sign up for free**.
5.  Complete the signup fields:
    *   **Full Name:** `Trainee Developer`
    *   **Password:** Enter a secure test password.
6.  Click **Create Account**.
7.  Return to the **Email on Deck** tab. Under *Inbox*, locate the confirmation email sent by Airtable and click the verification link.
8.  Skip the onboarding questions (Skip team size, skip database template pings) to load the main Airtable workspace home screen.

---

### Step 2: Create a Relational Base and Extract Identifiers
Design a database mapping products to suppliers, establishing relational linkages.

1.  On the Airtable home screen, click **+ Create a base** (starts a blank base).
2.  Name the base: `InventoryManager`.
3.  Rename the primary table from *Table 1* to `Inventory`. Add and configure the following columns:
    *   **Product Name:** Set column type to `Single line text`.
    *   **Qty:** Set column type to `Number` (Integer format).
    *   **Price:** Set column type to `Currency` (Precision: $1.00).
    *   **Product Image:** Set column type to `Attachment`.
    *   **Status:** Set column type to `Single select`. Add options: `In Stock`, `Low Stock`, `Out of Stock`.
4.  Add a second table. Click the **+** (Add table) icon next to the *Inventory* tab. Name it `Suppliers`. Configure its columns:
    *   **Supplier Name:** Set type to `Single line text` (Primary column).
    *   **Contact Email:** Set type to `Email`.
5.  Link the tables:
    *   Navigate back to the `Inventory` table tab.
    *   Click the **+** icon to add a column. Name it `Supplier Link`.
    *   Set column type to **Link to another record**. Select **Suppliers**.
    *   Disable the option *Allow linking to multiple records* (establishes a One-to-Many relationship). Click **Create field**.
6.  Extract the Base ID and Table name:
    *   Navigate to the [Airtable Web API Documentation Portal](https://airtable.com/api) in a new tab.
    *   Click on your base: `InventoryManager`.
    *   In the API documentation introduction text, locate your **Base ID** (starts with `app...`, e.g. `appXYZ123abc456`). Copy this ID.
7.  Populate one Supplier and fetch its Record ID:
    *   In the `Suppliers` table, add a row: `Supplier Name` = `Global Distributors`, `Contact Email` = `info@global.com`.
    *   To get this supplier's alphanumeric Record ID, execute a GET request to:
        `https://api.airtable.com/v0/{YOUR_BASE_ID}/Suppliers` (see Step 3 and 4 for auth setup). The API response will return the `id` string (starts with `rec...`, e.g., `rec123abc456XYZ`).

---

### Step 3: Generate Personal Access Token (PAT) and Scope Access
Configure a secure authentication token for API transactions.

1.  Click your user profile icon in the top-right corner of the Airtable window and select **Developer Hub**.
2.  On the Personal Access Tokens dashboard, click **Create Token**.
3.  Configure the token properties:
    *   **Token name:** `InventorySyncToken`
    *   **Scopes:** Click *+ Add scope* and add the following 3 scopes:
        *   `data.records:read` (Allows reading records)
        *   `data.records:write` (Allows inserting and updating records)
        *   `schema.bases:read` (Allows reading table names and schemas)
    *   **Access:** Under *Access*, select **All current and future bases in all current and future workspaces** (or select the specific base `InventoryManager`).
4.  Click **Create Token**.
5.  Copy the generated token string (starts with `pat.`). Save it in a temporary text file, as it will not be displayed again.

---

### Step 4: Create a Product Record with Attachments & Supplier Link
Submit a POST payload to insert a product record containing an image file attachment and relational mapping link.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.airtable.com/v0/{YOUR_BASE_ID}/Inventory`
*   **Headers:**
    *   `Authorization`: `Bearer pat.YOUR_PERSONAL_ACCESS_TOKEN`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "records": [
        {
          "fields": {
            "Product Name": "Mechanical Keyboard",
            "Qty": 150,
            "Price": 89.99,
            "Status": "In Stock",
            "Product Image": [
              {
                "url": "https://raw.githubusercontent.com/airtable/airtable.js/master/test/test_files/image.png",
                "filename": "keyboard.png"
              }
            ],
            "Supplier Link": [
              "YOUR_SUPPLIER_RECORD_ID"
            ]
          }
        }
      ]
    }
    ```

1.  Configure and execute this request in Postman.
2.  Verify the response returns status code `200 OK` containing the created record JSON.
3.  Open Airtable in the browser and confirm that `"Mechanical Keyboard"` has appeared, showing the uploaded image preview and a linked bubble pointing to `"Global Distributors"`.

---

### Step 5: Query Low Stock Records using filterByFormula
Filter the database rows programmatically using a stock count condition.

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.airtable.com/v0/{YOUR_BASE_ID}/Inventory?filterByFormula=Qty%3C10`
*   **Headers:**
    *   `Authorization`: `Bearer pat.YOUR_PERSONAL_ACCESS_TOKEN`

1.  Execute the query.
2.  The response payload returns an array of records where the `Qty` property value is less than 10.
3.  *Note:* To test complex filters, apply conditional operators. For example, to filter by status and quantity, URL-encode the formula: `AND({Status}='Low Stock', {Qty}<10)`.

---

### Step 6: Configure Airtable Native Webhook Automations
Set up Airtable to notify your automation system immediately when a product becomes out of stock.

1.  In the Airtable interface, click the **Automations** tab located in the top center menu bar.
2.  Click **Create an automation** (or *Add trigger*).
3.  Select trigger: **When record matches conditions** (under Table triggers).
    *   **Table:** Select `Inventory`.
    *   **Conditions:** Click *+ Add condition* -> Select `Status` -> Set to `is` -> Choose `Out of Stock`.
4.  Under the actions sidebar on the right, click **+ Add action**.
5.  Select **Send webhook**.
6.  Configure the webhook action details:
    *   **Webhook URL:** Paste your public workflow receiver webhook URL (e.g. n8n webhook endpoint).
    *   **Headers:** Leave blank.
    *   **Body (JSON):** Click the **+** icon next to the body input box to map data fields dynamically:
        ```json
        {
          "record_id": "Airtable record ID",
          "product": "Product Name",
          "qty": "Qty"
        }
        ```
7.  Click **Test trigger** and **Test action** to verify Webhook payload transmission.
8.  In the top right-hand corner of the Automations toolbar, toggle the switch from **Off** to **Active**.
