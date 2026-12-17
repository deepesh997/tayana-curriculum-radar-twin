# Implementation Plan: Tools Hands-On Course
## Topic 7: HubSpot Integration (CRM Contact & Deal Pipeline Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_7/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_7/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_7/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a HubSpot Developer Account via Email on Deck](#step-1-register-a-hubspot-developer-account-via-email-on-deck)
*   [Step 2: Create a Developer Test Account (Sandbox Portal)](#step-2-create-a-developer-test-account-sandbox-portal)
*   [Step 3: Create a Private App and Configure Security Scopes](#step-3-create-a-private-app-and-configure-security-scopes)
*   [Step 4: Create a Custom Contact Property in the CRM](#step-4-create-a-custom-contact-property-in-the-crm)
*   [Step 5: Programmatically Create Contact and Deal Records](#step-5-programmatically-create-contact-and-deal-records)
*   [Step 6: Map Record Relationships via the Associations API](#step-6-map-record-relationships-via-the-associations-api)
*   [Step 7: Search CRM Contacts using Compound Query Filters](#step-7-search-crm-contacts-using-compound-query-filters)
*   [Step 8: Automate Sales Deal Pipeline Progression](#step-8-automate-sales-deal-pipeline-progression)

---

This step-by-step configuration guide walks you through registering a dedicated testing HubSpot developer account using a temporary email address, provisioning a test sandbox portal, registering an API access token, creating custom CRM properties, linking object records, and programmatically advancing deals along pipeline columns.

---

### Step 1: Register a HubSpot Developer Account via Email on Deck
Create an isolated developer portal space to design CRM configurations and test credentials.

1.  Open your browser and navigate to the [Email on Deck App](https://www.emailondeck.com).
2.  Complete the captcha and click **Get Email**. Copy the temporary email address. **Note:** Keep this browser tab open.
3.  In a new browser tab, navigate to [HubSpot Developer Portal](https://developers.hubspot.com). Click **Create developer account**.
4.  Paste the temporary email from your clipboard.
5.  Return to the **Email on Deck** tab. Under *Inbox*, locate the confirmation email sent by HubSpot.
6.  Open the email, copy the verification code, and enter it in HubSpot.
7.  Complete the setup details:
    *   **First Name:** `Trainee`
    *   **Last Name:** `Developer`
    *   **Password:** Choose a secure test password.
8.  Complete the company profile survey: select **Developer/Engineer** as your role, and choose **Building integrations** as your project type.

---

### Step 2: Create a Developer Test Account (Sandbox Portal)
Provision a free temporary CRM instance containing mock database registers.

1.  In your HubSpot Developer portal homepage, click **Developer test accounts** in the left sidebar menu.
2.  Click the **Create developer test account** button.
3.  In the configuration dialog:
    *   **Test account name:** `TraineeSandbox`
4.  Click **Create**.
5.  A separate HubSpot CRM sandbox window will launch. Keep note of the numeric HubID listed in the top-right header menu.

---

### Step 3: Create a Private App and Configure Security Scopes
Register a developer application to generate an authorized API token.

1.  Inside your `TraineeSandbox` CRM window, click the **Settings** (gear icon) in the top-right header toolbar.
2.  In the left sidebar menu, navigate to **Integrations** -> select **Private Apps**.
3.  Click **Create private app**.
4.  Configure the settings:
    *   **Basic Info:** Set Name to `CRMConnector`
    *   **Scopes:** Click the **Scopes** tab and search for/check the following 4 scopes:
        *   `crm.objects.contacts.read` (Allows reading contact info)
        *   `crm.objects.contacts.write` (Allows inserting/updating contacts)
        *   `crm.objects.deals.read` (Allows reading deals info)
        *   `crm.objects.deals.write` (Allows inserting/updating deals)
5.  Click **Create app** in the top-right corner of the window.
6.  Read the safety warning pop-up. Click **Continue creating**.
7.  A dialog will display your **Access Token**. Click **Show token** and copy the token string (starts with `pat-na1-`). Store this key securely.

---

### Step 4: Create a Custom Contact Property in the CRM
Define a custom numeric rating field inside your contact records database layout.

1.  In your CRM Settings page, navigate to **Properties** (under Data Management in the left sidebar).
2.  Select the **Contact properties** tab. Click **Create property**.
3.  Configure the property details:
    *   **Object type:** `Contact`
    *   **Group:** `Contact information`
    *   **Label:** `Lead Score Priority`
    *   **Field type:** `Number`
4.  Click **Create** to save the custom property (represented in the API by key: `lead_score_priority`).

---

### Step 5: Programmatically Create Contact and Deal Records
Submit PostgREST API payloads to insert mock CRM objects.

#### 1. Insert CRM Contact
*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.hubapi.com/crm/v3/objects/contacts`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_PRIVATE_APP_ACCESS_TOKEN>`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "properties": {
        "email": "john.doe@example.com",
        "firstname": "John",
        "lastname": "Doe",
        "phone": "+15559876543",
        "lead_score_priority": "85"
      }
    }
    ```
1. Execute the request in Postman.
2. The response returns status code `201 Created`. Copy the contact `"id"` string (e.g. `101`).

#### 2. Insert CRM Deal
*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.hubapi.com/crm/v3/objects/deals`
*   **Headers:** Same as above
*   **Request Body (JSON):**
    ```json
    {
      "properties": {
        "dealname": "Enterprise License Sale",
        "amount": "15000.00",
        "pipeline": "default",
        "dealstage": "appointmentscheduled"
      }
    }
    ```
1. Execute the request.
2. The response returns status code `201 Created`. Copy the deal `"id"` string (e.g. `505`).

---

### Step 6: Map Record Relationships via the Associations API
Execute a request to establish a relational connection linking your Deal and Contact records.

*   **HTTP Method:** `PUT`
*   **Request URL:** `https://api.hubapi.com/crm/v3/objects/deals/{YOUR_DEAL_ID}/associations/contacts/{YOUR_CONTACT_ID}/{ASSOCIATION_TYPE_ID}`
    *   Replace `{YOUR_DEAL_ID}` with the deal ID from Step 5 (e.g. `505`).
    *   Replace `{YOUR_CONTACT_ID}` with the contact ID from Step 5 (e.g. `101`).
    *   Replace `{ASSOCIATION_TYPE_ID}` with `3` (HubSpot's default system identifier for a *Deal to Contact* relationship).
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_PRIVATE_APP_ACCESS_TOKEN>`
*   **Request Body:** Leave blank.

1.  Execute the PUT request.
2.  Verify the response returns status code `200 OK` or `204 No Content`.
3.  Open the CRM sandbox portal. Navigate to **Contacts** -> Click on **John Doe**.
4.  Confirm that the right-hand panel lists a linked relationship displaying `"Enterprise License Sale"` in the Deals section.

---

### Step 7: Search CRM Contacts using Compound Query Filters
Query the contacts database using conditions targeting custom property rating bounds.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.hubapi.com/crm/v3/objects/contacts/search`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_PRIVATE_APP_ACCESS_TOKEN>`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "filterGroups": [
        {
          "filters": [
            {
              "propertyName": "lead_score_priority",
              "operator": "GTE",
              "value": "80"
            }
          ]
        }
      ],
      "properties": ["email", "firstname", "lastname", "lead_score_priority"]
    }
    ```

1.  Execute the POST search request.
2.  Confirm the JSON results array returns contact `"John Doe"`, displaying his custom rating score value `"85"`.

---

### Step 8: Automate Sales Deal Pipeline Progression
Execute a PATCH request to advance the sales deal to the `"Closed Won"` column stage.

*   **HTTP Method:** `PATCH`
*   **Request URL:** `https://api.hubapi.com/crm/v3/objects/deals/{YOUR_DEAL_ID}`
    *   Replace `{YOUR_DEAL_ID}` with the target deal ID (e.g. `505`).
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_PRIVATE_APP_ACCESS_TOKEN>`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "properties": {
        "dealstage": "closedwon"
      }
    }
    ```

1.  Execute the request.
2.  Confirm that the response returns status code `200 OK` indicating successful update.
3.  Open the CRM sandbox portal. Go to **Sales** -> **Deals**.
4.  Verify that the deal card has automatically migrated from the *Appointment Scheduled* column to the **Closed Won** column.
