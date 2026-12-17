# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 9: Apify Integration (Web Scraping & Actor Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register an Apify Developer Account](#step-1-register-an-apify-developer-account)
*   [Step 2: Retrieve API Access Credentials](#step-2-retrieve-api-access-credentials)
*   [Step 3: Create Scraper Task 1 (Hashtag Scraper)](#step-3-create-scraper-task-1-hashtag-scraper)
*   [Step 4: Create Scraper Task 2 (Profile Scraper)](#step-4-create-scraper-task-2-profile-scraper)
*   [Step 5: Verify API Authentication (GET)](#step-5-verify-api-authentication-get)
*   [Step 6: Trigger Task 1 via API (POST)](#step-6-trigger-task-1-via-api-post)
*   [Step 7: Register Webhook to n8n Receiver](#step-7-register-webhook-to-n8n-receiver)
*   [Step 8: Construct n8n Workflow Chaining Loop](#step-8-construct-n8n-workflow-chaining-loop)
*   [Step 9: End-to-End Integration Verification](#step-9-end-to-end-integration-verification)

---

This step-by-step configuration guide walks you through setting up an Apify developer profile, configuring both discovery and enrichment scraper tasks, and building a webhook automation pipeline to execute the multi-stage Instagram lead generation loop.

---

### Step 1: Register an Apify Developer Account
To test Apify's cloud crawlers, register a free sandbox profile:

1.  Open your web browser and navigate to the [Apify Signup Page](https://console.apify.com/sign-up).
2.  Choose email signup or link your GitHub/Google credentials.
3.  Upon submitting, check your email inbox and click the verification link to activate your console.
4.  Complete the initial onboarding questionnaire: choose **Web Scraping** as your primary goal.

---

### Step 2: Retrieve API Access Credentials
Access tokens authorize your program's REST requests.

1.  In the Apify Console, locate the left sidebar and click on the **Settings** menu.
2.  Go to the **Integrations** tab.
3.  Locate the field labeled **Personal API Token**.
4.  Click the copy icon to copy your token (e.g. `apify_api_abcd1234XYZ...`). Save it securely in a temporary file.

---

### Step 3: Create Scraper Task 1 (Hashtag Scraper)
Configure the first discovery scraper task to collect posts:

1.  In the console sidebar, click on **Store**.
2.  Search for `Instagram Hashtag Scraper` or navigate to `apify/instagram-hashtag-scraper`.
3.  Click the **Create Task** button in the top right.
4.  Rename the task to: `discovery-hashtag-task`.
5.  In the input parameters configuration panel:
    *   **Hashtags:** Input a test tag (e.g. `growthmarketing`).
    *   **Results limit:** Set to `10` (to preserve credits).
    *   **Proxy Configuration:** Toggle **Use Apify Proxy** and select `Residential`.
6.  Locate and copy the Task ID from the header (e.g. `task-hashtag-123`).

---

### Step 4: Create Scraper Task 2 (Profile Scraper)
Configure the enrichment task to retrieve contact details:

1.  In the console sidebar, click on **Store**.
2.  Search for `Instagram Profile Scraper` or navigate to `apify/instagram-profile-scraper`.
3.  Click the **Create Task** button in the top right.
4.  Rename the task to: `enrichment-profile-task`.
5.  Save the task.
6.  Locate and copy the Task ID from the header (e.g. `task-profile-456`).

---

### Step 5: Verify API Authentication (GET)
Use Postman or cURL to confirm your token works:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.apify.com/v2/users/me`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_APIFY_API_TOKEN>`
*   **cURL Example:**
    ```bash
    curl -X GET "https://api.apify.com/v2/users/me" \
         -H "Authorization: Bearer <YOUR_APIFY_API_TOKEN>"
    ```
*   **Expected Response (200 OK):**
    ```json
    {
      "data": {
        "id": "usr_99218ab12",
        "username": "trainee_dev",
        "email": "trainee@example.com"
      }
    }
    ```

---

### Step 6: Trigger Task 1 via API (POST)
Trigger the discovery run programmatically:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.apify.com/v2/actor-tasks/<DISCOVERY_TASK_ID>/runs`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_APIFY_API_TOKEN>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "hashtags": ["growthmarketing"],
      "resultsLimit": 10
    }
    ```
*   **Expected Response (201 Created):**
    ```json
    {
      "data": {
        "id": "run_881273ab90",
        "status": "RUNNING",
        "datasetId": "ds_772183efgh"
      }
    }
    ```

---

### Step 7: Register Webhook to n8n Receiver
Set up Task 1 to call your webhook when it finishes:

1.  Open the `discovery-hashtag-task` dashboard in the console.
2.  Click the **Integrations** tab.
3.  Click **Add Integration** -> **Webhook**.
4.  Configure Webhook parameters:
    *   **Event:** Select `Actor run succeeded` (`ACTOR_RUN.SUCCEEDED`).
    *   **URL:** Paste your n8n public Webhook URL (e.g. `https://your-n8n.com/webhook/hashtag-complete`).
5.  Click **Save**.

---

### Step 8: Construct n8n Workflow Chaining Loop
Now build the logic to parse the output and trigger Task 2:

1.  **Add n8n Webhook Node:** Set method to `POST`.
2.  **Add HTTP Request Node (Retrieve Post Usernames):** Connect to webhook node:
    *   **Method:** `GET`
    *   **URL:** `https://api.apify.com/v2/datasets/{{ $json.eventData.datasetId }}/items`
    *   **Query Parameters:**
        *   `clean`: `true`
        *   `format`: `json`
    *   **Headers:** `Authorization: Bearer <YOUR_APIFY_API_TOKEN>`.
3.  **Add Code Node (Format Usernames):** Parse results to output clean array:
    *   Code:
        ```javascript
        const items = $input.all();
        const usernames = items.map(item => item.json.ownerUsername).filter(Boolean);
        return [{ json: { usernames: [...new Set(usernames)] } }];
        ```
4.  **Add HTTP Request Node (Trigger Profile Scraper):** Connect to Code node:
    *   **Method:** `POST`
    *   **URL:** `https://api.apify.com/v2/actor-tasks/<ENRICHMENT_TASK_ID>/runs`
    *   **Headers:**
        *   `Authorization`: `Bearer <YOUR_APIFY_API_TOKEN>`
        *   `Content-Type`: `application/json`
    *   **Body (JSON Raw):**
        ```json
        {
          "usernames": {{ JSON.stringify($json.usernames) }}
        }
        ```
5.  Connect final node to a database or Spreadsheet node to record output details.

---

### Step 9: End-to-End Integration Verification
1.  Run the POST request in Step 6 to start the hashtag scraper.
2.  Confirm that the scraper finishes and runs show `Succeeded` in the console.
3.  Check n8n execution history:
    *   Confirm it received the webhook event.
    *   Confirm it extracted usernames (e.g. `['marketer_john', 'seo_specialist']`).
    *   Confirm it called Task 2 with the usernames array.
4.  Open the Profile Scraper task run in the Apify console and check dataset items to verify that detailed emails and biographies are successfully extracted.
