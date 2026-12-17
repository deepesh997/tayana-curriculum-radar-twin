# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 15: Scrupp Integration (LinkedIn Lead & Email Extraction)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Scrupp Account](#step-1-register-a-scrupp-account)
*   [Step 2: Retrieve API Key Credentials](#step-2-retrieve-api-key-credentials)
*   [Step 3: Verify API Key Access (GET)](#step-3-verify-api-key-access-get)
*   [Step 4: Copy a Sales Navigator Search URL](#step-4-copy-a-sales-navigator-search-url)
*   [Step 5: Trigger Export Task via API (POST)](#step-5-trigger-export-task-via-api-post)
*   [Step 6: Configure Success Callback Webhooks](#step-6-configure-success-callback-webhooks)
*   [Step 7: Retrieve Export Data Array (GET)](#step-7-retrieve-export-data-array-get)
*   [Step 8: Construct n8n Sourcing Pipeline](#step-8-construct-n8n-sourcing-pipeline)
*   [Step 9: End-to-End Sourcing Verification](#step-9-end-to-end-sourcing-verification)

---

This step-by-step guide walks you through setting up a Scrupp account, extracting developer tokens, submitting Sales Navigator lists, and automating lead enrichment workflows.

---

### Step 1: Register a Scrupp Account
Create your account to access candidate search crawlers:

1.  Open your browser and navigate to [Scrupp Portal](https://scrupp.com/).
2.  Sign up using email credentials.
3.  Log in to the developer console.

---

### Step 2: Retrieve API Key Credentials
Locate your access token:

1.  In the dashboard, click on **Settings** or navigate to the **API & Integrations** tab.
2.  Locate the field labeled **API Key**.
3.  Copy the token value (e.g. `scrupp_key_abcd...`).

---

### Step 3: Verify API Key Access (GET)
Test authorization credentials using Postman or cURL:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.scrupp.com/v1/me`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_SCRUPP_API_KEY>`
*   **Expected Response (200 OK):**
    ```json
    {
      "username": "recruiter_test",
      "plan": "developer",
      "credits": 500
    }
    ```

---

### Step 4: Copy a Sales Navigator Search URL
1.  Log in to your LinkedIn Sales Navigator account.
2.  Enter your search filters:
    *   Keywords: `SaaS Recruiter`
    *   Geography: `New York`
3.  Copy the full URL from the browser address bar (e.g. `https://www.linkedin.com/sales/search/people?query=(filters%3Acount%3D10...)`).

---

### Step 5: Trigger Export Task via API (POST)
Trigger the extraction job programmatically:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.scrupp.com/v1/exports`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_SCRUPP_API_KEY>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "search_url": "<YOUR_SALES_NAVIGATOR_URL>",
      "enrich_emails": true
    }
    ```
*   **Expected Response (201 Created):**
    ```json
    {
      "export_id": "exp_30921ab",
      "status": "processing",
      "leads_count_estimated": 10
    }
    ```
    *Copy the `export_id` for Step 7.*

---

### Step 6: Configure Success Callback Webhooks
Set up webhooks to notify n8n when the crawl finishes:

1.  In your Scrupp settings panel, go to **Webhooks**.
2.  Click **Add Webhook**.
3.  Set the event trigger to **Export Completed** (`export.completed`).
4.  Paste your n8n public Webhook URL.
5.  Save the webhook configuration.

---

### Step 7: Retrieve Export Data Array (GET)
Query the export endpoint to retrieve candidate profiles once the job completes:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.scrupp.com/v1/exports/<YOUR_EXPORT_ID>`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_SCRUPP_API_KEY>`
*   **Expected Response (200 OK):**
    Returns a JSON object containing a `leads` array of candidates, job details, and email verification metrics.

---

### Step 8: Construct n8n Sourcing Pipeline
Connect Scrupp outputs to your database:

1.  Add a **Webhook Node** listening for POST requests.
2.  Add an **HTTP Request Node** to fetch completed candidates:
    *   **Method:** `GET`
    *   **URL:** `https://api.scrupp.com/v1/exports/{{ $json.export_id }}`
    *   **Headers:** `Authorization: Bearer <YOUR_SCRUPP_API_KEY>`.
3.  Add an **Item Lists Node** or **Code Node** to filter candidates:
    *   Condition: Only keep records where `email_status` is equal to `verified`.
4.  Add a **PostgreSQL Node** to insert the candidates' names, titles, and verified emails into the recruiter review database.
5.  Activate the n8n workflow.

---

### Step 9: End-to-End Sourcing Verification
1.  Run the API trigger in Step 5 using your Sales Navigator URL.
2.  Verify the export job appears as **Running** in the Scrupp console dashboard.
3.  Wait for the webhook to trigger the n8n workflow.
4.  Once the run completes, query your database:
    `SELECT * FROM candidates;`
5.  Verify that candidate details are successfully logged and unverified emails are excluded.
