# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 19: Firecrawl Integration (Web Crawling & AI Structured Extraction)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_19/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Firecrawl Account](#step-1-register-a-firecrawl-account)
*   [Step 2: Retrieve API Key Credentials](#step-2-retrieve-api-key-credentials)
*   [Step 3: Verify API Key Access (GET)](#step-3-verify-api-key-access-get)
*   [Step 4: Trigger Asynchronous Web Crawl (POST)](#step-4-trigger-asynchronous-web-crawl-post)
*   [Step 5: Check Crawl Task Status (GET)](#step-5-check-crawl-task-status-get)
*   [Step 6: Register Success Callback Webhooks](#step-6-register-success-callback-webhooks)
*   [Step 7: Parse Markdown and Metadata outputs](#step-7-parse-markdown-and-metadata-outputs)
*   [Step 8: Construct n8n RAG Sourcing Pipeline](#step-8-construct-n8n-rag-sourcing-pipeline)
*   [Step 9: End-to-End Campaign Verification](#step-9-end-to-end-campaign-verification)

---

This step-by-step guide walks you through setting up a Firecrawl account, running asynchronous crawl jobs, extracting clean Markdown files, and automating database updates.

---

### Step 1: Register a Firecrawl Account
Create your crawler profile:

1.  Open your browser and navigate to the [Firecrawl Portal](https://www.firecrawl.dev/).
2.  Sign up using email credentials.
3.  Log in to the developer console.

---

### Step 2: Retrieve API Key Credentials
Locate your access token:

1.  In the dashboard, click on **Settings** or navigate to the **API Keys** tab.
2.  Locate the field labeled **API Key**.
3.  Copy the token value (e.g. `fc_key_abcd...`). Save it in a text file.

---

### Step 3: Verify API Key Access (GET)
Test API key validation using Postman or cURL:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.firecrawl.dev/v1/users/me`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_FIRECRAWL_API_KEY>`
*   **Expected Response (200 OK):**
    ```json
    {
      "email": "trainee@example.com",
      "plan": "free-tier",
      "credits_remaining": 500
    }
    ```

---

### Step 4: Trigger Asynchronous Web Crawl (POST)
Trigger the website crawl programmatically:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.firecrawl.dev/v1/crawl`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_FIRECRAWL_API_KEY>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "url": "https://docs.firecrawl.dev",
      "crawlerOptions": {
        "limit": 5,
        "maxDepth": 2
      }
    }
    ```
*   **cURL Example:**
    ```bash
    curl -X POST "https://api.firecrawl.dev/v1/crawl" \
         -H "Authorization: Bearer <YOUR_FIRECRAWL_API_KEY>" \
         -H "Content-Type: application/json" \
         -d '{"url": "https://docs.firecrawl.dev", "crawlerOptions": {"limit": 5}}'
    ```
*   **Expected Response (202 Accepted):**
    ```json
    {
      "success": true,
      "id": "crawl_abc123XYZ",
      "url": "https://api.firecrawl.dev/v1/crawl/crawl_abc123XYZ"
    }
    ```
    *Copy the returned `id` for Step 5.*

---

### Step 5: Check Crawl Task Status (GET)
Query the crawl status endpoint to check progress:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.firecrawl.dev/v1/crawl/<YOUR_CRAWL_ID>`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_FIRECRAWL_API_KEY>`
*   **Expected Response (200 OK):**
    ```json
    {
      "status": "completed",
      "total": 5,
      "current": 5,
      "data": [
        {
          "markdown": "# Getting Started\n\nWelcome to the documentation...",
          "metadata": {
            "title": "Introduction | Firecrawl Docs",
            "sourceURL": "https://docs.firecrawl.dev/getting-started"
          }
        }
      ]
    }
    ```
    *Ensure `status` is marked as `completed` before parsing the data array.*

---

### Step 6: Register Success Callback Webhooks
Set up webhooks to notify n8n when the crawl finishes:

1.  In the Firecrawl dashboard, go to **Webhooks**.
2.  Click **Add Webhook**.
3.  Set the event trigger to **Crawl Completed** (`crawl.completed`).
4.  Paste your n8n public Webhook URL.
5.  Save the webhook configuration.

---

### Step 7: Parse Markdown and Metadata outputs
When the webhook fires, the payload will contain the crawl ID. Use n8n to retrieve and process the results:

1.  **Add Webhook Node:** Listen for POST requests.
2.  **Add HTTP Request Node:** Connect to the Webhook node.
    *   **Method:** `GET`
    *   **URL:** `https://api.firecrawl.dev/v1/crawl/{{ $json.id }}`
    *   **Headers:** `Authorization: Bearer <YOUR_FIRECRAWL_API_KEY>`.
3.  **Add Item Lists Node:** Split the `data` array into individual items.
4.  **Add Code Node (Format Output):** Extract the markdown text and page URL.
    *   Code:
        ```javascript
        return [{ json: {
          title: $input.item.json.metadata.title,
          url: $input.item.json.metadata.sourceURL,
          content: $input.item.json.markdown
        } }];
        ```
5.  **Add Vector DB Node (Pinecone/Chroma):** Chunk the markdown text and upsert the vectors to build your RAG index.
6.  Activate the n8n workflow.

---

### Step 8: End-to-End Campaign Verification
1.  Run the POST request in Step 4 to start the crawl.
2.  Verify the crawl job appears in the Firecrawl console dashboard.
3.  Wait for the webhook to trigger the n8n workflow.
4.  Once the run completes, query your vector database.
5.  Verify that the parsed markdown is successfully indexed and ready for retrieval.
