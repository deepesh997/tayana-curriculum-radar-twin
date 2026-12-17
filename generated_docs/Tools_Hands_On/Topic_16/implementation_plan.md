# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 16: SERP API Integration (Google Search & SEO Scraping)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_16/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_16/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_16/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a SerpApi Developer Account](#step-1-register-a-serpapi-developer-account)
*   [Step 2: Extract Developer API Keys](#step-2-extract-developer-api-keys)
*   [Step 3: Verify API Health (GET)](#step-3-verify-api-health-get)
*   [Step 4: Execute Google Search query via API (GET)](#step-4-execute-google-search-query-via-api-get)
*   [Step 5: Extract Featured Snippet (Answer Box)](#step-5-extract-featured-snippet-answer-box)
*   [Step 6: Configure Location Geo-Targeting](#step-6-configure-location-geo-targeting)
*   [Step 7: Build n8n SEO Ranking Tracker](#step-7-build-n8n-seo-ranking-tracker)
*   [Step 8: Verify Search Results & Competitors Positions](#step-8-verify-search-results--competitors-positions)

---

This step-by-step guide walks you through setting up a SerpApi account, running search queries, extracting organic results and featured snippets, and automating competitor rank tracking.

---

### Step 1: Register a SerpApi Developer Account
Create your developer profile:

1.  Open your browser and navigate to [SerpApi Page](https://serpapi.com/).
2.  Click **Sign Up** and complete registration.
3.  Confirm registration.

---

### Step 2: Extract Developer API Keys
Locate authorization keys:

1.  Log in to the dashboard.
2.  Navigate to **Dashboard** -> **API Key**.
3.  Copy the token value (e.g. `serpapi_key_abcd123...`). Save it in a text file.

---

### Step 3: Verify API Health (GET)
Test API key validation using Postman or cURL:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://serpapi.com/account`
*   **Query Parameters:**
    *   `api_key`: `<YOUR_SERPAPI_API_KEY>`
*   **cURL Example:**
    ```bash
    curl -X GET "https://serpapi.com/account?api_key=<YOUR_SERPAPI_API_KEY>"
    ```
*   **Expected Response (200 OK):**
    ```json
    {
      "account_email": "trainee@example.com",
      "plan_name": "Free",
      "total_searches_limit": 100,
      "searches_per_month_limit": 100,
      "plan_searches_left": 95
    }
    ```

---

### Step 4: Execute Google Search query via API (GET)
Query Google search results programmatically:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://serpapi.com/search`
*   **Query Parameters:**
    *   `q`: `best crm software`
    *   `gl`: `us`
    *   `hl`: `en`
    *   `api_key`: `<YOUR_SERPAPI_API_KEY>`
*   **cURL Example:**
    ```bash
    curl -X GET "https://serpapi.com/search?q=best+crm+software&gl=us&hl=en&api_key=<YOUR_SERPAPI_API_KEY>"
    ```
*   **Expected Response (200 OK):**
    Returns a JSON payload. Locate the `organic_results` array containing search listings:
    ```json
    {
      "organic_results": [
        {
          "position": 1,
          "title": "Top 10 CRM Software Systems of 2026",
          "link": "https://www.pcmag.com/picks/the-best-crm-software",
          "displayed_link": "https://www.pcmag.com › Picks",
          "snippet": "Looking for the best CRM tools?..."
        }
      ]
    }
    ```

---

### Step 5: Extract Featured Snippet (Answer Box)
Locate the answer box within the JSON response (if present for your query):

1.  Inspect the top-level keys in the response from Step 4.
2.  Find the `answer_box` object.
3.  Extract:
    *   `answer_box.title`
    *   `answer_box.snippet`
    *   `answer_box.link`
    *   If no answer box is returned, it means Google did not display a featured snippet for that keyword.

---

### Step 6: Configure Location Geo-Targeting
Narrow down search results by specifying a target location:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://serpapi.com/search`
*   **Query Parameters:**
    *   `q`: `restaurants near me`
    *   `location`: `Austin, Texas, United States`
    *   `api_key`: `<YOUR_SERPAPI_API_KEY>`
*   **Expected Response (200 OK):**
    Returns local search results specific to Austin, Texas.

---

### Step 7: Build n8n SEO Ranking Tracker
Connect SerpApi outputs to your database:

1.  Add a **Schedule Trigger Node** to run daily.
2.  Add an **HTTP Request Node** to query organic results:
    *   **Method:** `GET`
    *   **URL:** `https://serpapi.com/search?q=best+crm+software&gl=us&hl=en&api_key=<YOUR_API_KEY>`
3.  Add a **Code Node** to parse and filter listings for your company's domain:
    *   Code:
        ```javascript
        const items = $input.first().json.organic_results;
        const myDomain = "pcmag.com"; // Replace with your target domain
        const match = items.find(item => item.link.includes(myDomain));
        return [{ json: {
          keyword: "best crm software",
          position: match ? match.position : 0,
          found: !!match
        } }];
        ```
4.  Add a **PostgreSQL Node** to log the keyword, date, and ranking position.
5.  Activate the n8n workflow.

---

### Step 8: Verify Search Results & Competitors Positions
1.  Run the n8n workflow manually.
2.  Verify the database logs the correct position (e.g. `1`).
3.  Open the PostgreSQL table: confirm ranking positions are written successfully.
