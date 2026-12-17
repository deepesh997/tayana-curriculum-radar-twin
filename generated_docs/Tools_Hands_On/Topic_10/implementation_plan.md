# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 10: Phantombuster Integration (LinkedIn Outreach Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_10/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Phantombuster Account](#step-1-register-a-phantombuster-account)
*   [Step 2: Install Chrome Extension & Extract Cookie](#step-2-install-chrome-extension--extract-cookie)
*   [Step 3: Setup Phantom 1 (Search Export)](#step-3-setup-phantom-1-search-export)
*   [Step 4: Setup Phantom 2 (Profile Scraper)](#step-4-setup-phantom-2-profile-scraper)
*   [Step 5: Setup Phantom 3 (Network Booster)](#step-5-setup-phantom-3-network-booster)
*   [Step 6: Retrieve API Key & Launch Phantom via API](#step-6-retrieve-api-key--launch-phantom-via-api)
*   [Step 7: Configure Webhooks for Slack/n8n](#step-7-configure-webhooks-for-slackn8n)
*   [Step 8: Construct the n8n Lead Loop](#step-8-construct-the-n8n-lead-loop)
*   [Step 9: End-to-End Campaign Verification](#step-9-end-to-end-campaign-verification)

---

This guide details configuring Phantombuster to harvest, scrape, and invite LinkedIn leads.

---

### Step 1: Register a Phantombuster Account
Register a developer profile to access automated container tools:

1.  Open your browser and navigate to [Phantombuster Dashboard](https://phantombuster.com/).
2.  Sign up for a 14-day free trial.
3.  Once verified, navigate to the main dashboard.

---

### Step 2: Install Chrome Extension & Extract Cookie
Phantombuster uses a browser extension to capture session cookies:

1.  Go to the Chrome Web Store and search for the **Phantombuster extension**.
2.  Click **Add to Chrome**.
3.  Log in to your LinkedIn account in another tab.
4.  To extract the session cookie manually:
    *   Right-click anywhere on LinkedIn and select **Inspect**.
    *   Go to **Application** -> **Cookies** -> `https://www.linkedin.com`.
    *   Locate the cookie named `li_at`.
    *   Copy the string value (e.g. `AQEDAT...`). Save it in a text file.

---

### Step 3: Setup Phantom 1 (Search Export)
Configure the harvesting phantom:

1.  Click **Phantoms** in the left sidebar menu, then click **Store**.
2.  Select the **LinkedIn Search Export** Phantom. Click **Use this Phantom**.
3.  Connect to your account:
    *   Click **Connect to LinkedIn** to auto-populate the `li_at` cookie via the extension.
4.  In the search setup panel:
    *   Enter the search URL: `https://www.linkedin.com/search/results/people/?keywords=HR%20Manager`.
5.  In the Behavior panel:
    *   Set the **Number of results to export per launch** to `10`.
6.  Save the settings.
7.  In your Phantom dashboard, locate the unique **Agent ID** in the URL:
    `https://phantombuster.com/setup/phantom/<AGENT_ID>` (e.g. `50921`). Copy this ID.

---

### Step 4: Setup Phantom 2 (Profile Scraper)
Configure the scraper to extract contact information:

1.  In the Phantom Store, locate the **LinkedIn Profile Scraper** Phantom. Click **Use this Phantom**.
2.  Connect to LinkedIn using your session cookie.
3.  In the Input section:
    *   Select **My Phantoms** as the input source and link the output of the **LinkedIn Search Export** Phantom.
4.  In the Behavior section:
    *   Set the **Number of profiles to scrape per launch** to `10`.
5.  Save the settings and capture this Phantom's Agent ID.

---

### Step 5: Setup Phantom 3 (Network Booster)
Configure the connection outreach Phantom:

1.  In the store, locate the **LinkedIn Network Booster** Phantom. Click **Use this Phantom**.
2.  Connect to LinkedIn using your session cookie.
3.  In the Input section, link the output of the **LinkedIn Profile Scraper** Phantom.
4.  In the Message text box, write:
    `"Hi #firstName#, noticed you manage HR at #company#. Let's connect!"`
5.  Set the **Number of connection requests to send per launch** to `5`.
6.  Save the configuration and capture this Phantom's Agent ID.

---

### Step 6: Retrieve API Key & Launch Phantom via API
To launch the search export Phantom programmatically:

1.  Click your account username in the top right of the dashboard and select **Org Settings**.
2.  Under the **API Keys** section, copy your API key.
3.  Launch the export Phantom using Postman or cURL:
    *   **HTTP Method:** `POST`
    *   **Request URL:** `https://api.phantombuster.com/v1/agent/<SEARCH_EXPORT_AGENT_ID>/launch`
    *   **Headers:**
        *   `X-Phantombuster-Key`: `<YOUR_API_KEY>`
        *   `Content-Type`: `application/json`
    *   **cURL Example:**
        ```bash
        curl -X POST "https://api.phantombuster.com/v1/agent/50921/launch" \
             -H "X-Phantombuster-Key: <YOUR_API_KEY>" \
             -H "Content-Type: application/json"
        ```
    *   **Expected Response (200 OK):**
        ```json
        {
          "status": "success",
          "containerId": "cont_991823ab",
          "agentId": 50921
        }
        ```

---

### Step 7: Configure Webhooks for Slack/n8n
To notify n8n when the Network Booster completes sending connection requests:

1.  Navigate to your **LinkedIn Network Booster** Phantom dashboard.
2.  Click the gear icon in the top right and select **Integrations**.
3.  Go to the **Webhook** tab.
4.  Paste your automation HTTP receiver URL (e.g. n8n webhook node).
5.  Select the trigger event: **Run succeeded**.
6.  Save the settings.

---

### Step 8: Construct the n8n Lead Loop
Link the components in n8n:

1.  Add a **Webhook Trigger Node** listening for POST requests.
2.  Add an **HTTP Request Node** to download the scraped leads file:
    *   **Method:** `GET`
    *   **URL:** Use the `resultFileUrl` parameter returned in the webhook payload.
3.  Add a **Google Sheets Node** to write the list of names, companies, and connection statuses.
4.  Add a **Slack Node** to send a notification to your team:
    `"LinkedIn Outreach Campaign complete. Connection invites sent to 5 HR Managers."`

---

### Step 9: End-to-End Campaign Verification
1.  Launch your `discovery-hashtag-task` / Search Export Phantom via the POST API call.
2.  Confirm that the Search Export runs successfully and outputs a CSV file with 10 profile links.
3.  Confirm that the Profile Scraper extracts names and current company data.
4.  Confirm that the Network Booster triggers, launches LinkedIn, and attempts to send invites.
5.  Check your LinkedIn account's **Sent Invitations** screen: verify that the connection requests were successfully sent with your custom message template.
6.  Verify that your n8n workflow logs a successful execution and updates your target spreadsheet.
