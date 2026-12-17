# Implementation Plan: Tools Hands-On Course
## Topic 4: Notion Integration (Knowledge Base & Database Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_4/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_4/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_4/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Sandbox Notion Workspace via Email on Deck](#step-1-register-a-sandbox-notion-workspace-via-email-on-deck)
*   [Step 2: Create an Internal Integration and Retrieve Token](#step-2-create-an-internal-integration-and-retrieve-token)
*   [Step 3: Design a Target Notion Database and Extract its ID](#step-3-design-a-target-notion-database-and-extract-its-id)
*   [Step 4: Programmatically Create a Database Page (Row)](#step-4-programmatically-create-a-database-page-row)
*   [Step 5: Append Rich Nested Block Children to the Page Body](#step-5-append-rich-nested-block-children-to-the-page-body)
*   [Step 6: Query the Database using Compound Property Filters](#step-6-query-the-database-using-compound-property-filters)

---

This step-by-step configuration guide walks you through registering a dedicated testing Notion workspace using a temporary email address, configuring a developer integration token, designing custom database properties, and running page-creation and database-query API operations.

---

### Step 1: Register a Sandbox Notion Workspace via Email on Deck
To avoid exposing organizational content repositories, register an isolated testing workspace.

1.  Open your browser and navigate to the [Email on Deck App](https://www.emailondeck.com).
2.  Complete the captcha and click **Get Email**. Copy the temporary email address. **Note:** Keep this browser tab open.
3.  In a new browser tab, navigate to [Notion Signup](https://www.notion.so/signup).
4.  Paste the temporary email address and click **Continue with email**.
5.  Return to the **Email on Deck** tab. Under *Inbox*, locate the confirmation email sent by Notion. Copy the signup code.
6.  Paste the code into Notion and complete the profile details:
    *   **Name:** `Trainee Developer`
    *   **Password:** Enter a secure test password.
7.  Under the workspace selection prompt, select **For personal use** (or skip team billing prompts) and complete initialization to load the blank workspace homepage.

---

### Step 2: Create an Internal Integration and Retrieve Token
Provision an integration profile to acquire private workspace token credentials.

1.  In a new browser tab, navigate to the [Notion Integrations Dashboard](https://www.notion.so/my-integrations).
2.  Click the **+ New integration** button.
3.  Configure the settings:
    *   **Associated workspace:** Select your newly created `Trainee Workspace`
    *   **Name:** `WorkspaceConnector`
    *   **Logo/Icon:** Optional (leave blank)
    *   **Type:** Select `Internal` (restricts connection token to this workspace)
4.  Click **Submit**.
5.  Locate the **Internal Integration Secret**. Click **Show** and copy the secret token string (starts with `secret_...`). Store this token securely.

---

### Step 3: Design a Target Notion Database and Extract its ID
Construct the database structure and authorize the integration to access the database page.

1.  Return to the Notion workspace. Click **+ Add a page** in the sidebar.
2.  Name the page `Project Board`.
3.  In the page layout options, select **Table** (under Database). On the right slide-out, click **+ New database**.
4.  Configure the database column properties:
    *   **Primary Column (Title):** Rename the column header from *Name* to `Task Name`.
    *   **Column 2:** Set type to `Select` and name it `Priority`. Add options: `High`, `Medium`, `Low`.
    *   **Column 3:** Set type to `Multi-select` and name it `Tags`. Add options: `API`, `n8n`, `Deployment`.
    *   **Column 4:** Set type to `Date` and name it `Due Date`.
    *   **Column 5:** Set type to `Text` and name it `Notes`.
5.  Share the database with the integration:
    *   Look in the top-right corner of the database page. Click the **...** (three dots) icon.
    *   Scroll to the bottom of the menu and hover over **Add connections** (or search for *Connections*).
    *   Type `WorkspaceConnector` in the search box, select the integration, and click **Confirm** to authorize.
6.  Extract the Database ID from the browser URL:
    *   The URL follows this format: `https://www.notion.so/workspace-name/{32_DIGIT_DATABASE_ID}?v=...`
    *   Copy the 32-character string located after the workspace name slash and before the question mark. (For example, if the URL is `https://www.notion.so/traineewkspace/abcd1234efgh5678ijkl9012mnop3456?v=...`, the Database ID is `abcd1234efgh5678ijkl9012mnop3456`).

---

### Step 4: Programmatically Create a Database Page (Row)
Send a request to insert a page containing matching property fields into the shared database.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.notion.com/v1/pages`
*   **Headers:**
    *   `Authorization`: `Bearer secret_YOUR_INTEGRATION_SECRET`
    *   `Notion-Version`: `2022-06-28`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "parent": {
        "database_id": "YOUR_32_DIGIT_DATABASE_ID"
      },
      "properties": {
        "Task Name": {
          "title": [
            {
              "text": {
                "content": "Configure Webhook Router"
              }
            }
          ]
        },
        "Priority": {
          "select": {
            "name": "High"
          }
        },
        "Tags": {
          "multi_select": [
            {
              "name": "API"
            },
            {
              "name": "n8n"
            }
          ]
        },
        "Due Date": {
          "date": {
            "start": "2026-07-20T08:30:00Z"
          }
        },
        "Notes": {
          "rich_text": [
            {
              "text": {
                "content": "This page was programmatically generated using the internal integration API token."
              }
            }
          ]
        }
      }
    }
    ```

1.  Execute this request in Postman.
2.  Upon completion, the API returns status code `200 OK` containing a JSON body. Locate and copy the page `"id"` (this is the Page UUID).
3.  Open Notion in your browser. Verify that the task `"Configure Webhook Router"` has appeared in your database with all properties filled.

---

### Step 5: Append Rich Nested Block Children to the Page Body
Insert a check-box checklist into the newly created page body content.

*   **HTTP Method:** `PATCH`
*   **Request URL:** `https://api.notion.com/v1/blocks/{YOUR_PAGE_UUID}/children`
*   **Headers:**
    *   `Authorization`: `Bearer secret_YOUR_INTEGRATION_SECRET`
    *   `Notion-Version`: `2022-06-28`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "children": [
        {
          "object": "block",
          "type": "heading_2",
          "heading_2": {
            "rich_text": [
              {
                "type": "text",
                "text": {
                  "content": "API Verification Checklist"
                }
              }
            ]
          }
        },
        {
          "object": "block",
          "type": "to_do",
          "to_do": {
            "rich_text": [
              {
                "type": "text",
                "text": {
                  "content": "Validate signature header check on incoming callbacks"
                }
              }
            ],
            "checked": false
          }
        },
        {
          "object": "block",
          "type": "to_do",
          "to_do": {
            "rich_text": [
              {
                "type": "text",
                "text": {
                  "content": "Confirm webhook response returns under 3000ms"
                }
              }
            ],
            "checked": false
          }
        }
      ]
    }
    ```

1.  Execute the request.
2.  Open Notion, click on the `"Configure Webhook Router"` page row to open it in a preview panel.
3.  Confirm that an `API Verification Checklist` heading and two unchecked to-do items appear inside the page body.

---

### Step 6: Query the Database using Compound Property Filters
Execute a search query using multiple property conditions to isolate specific tasks.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.notion.com/v1/databases/{YOUR_32_DIGIT_DATABASE_ID}/query`
*   **Headers:**
    *   `Authorization`: `Bearer secret_YOUR_INTEGRATION_SECRET`
    *   `Notion-Version`: `2022-06-28`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "filter": {
        "and": [
          {
            "property": "Priority",
            "select": {
              "equals": "High"
            }
          },
          {
            "property": "Tags",
            "multi_select": {
              "contains": "API"
            }
          }
        ]
      }
    }
    ```

1.  Execute the search request.
2.  Verify the JSON output returned:
    *   The status should be `200 OK`.
    *   The `results` array must contain the page you created in Step 4.
    *   Verify that only items matching BOTH `Priority = High` and `Tags contains API` are returned.
