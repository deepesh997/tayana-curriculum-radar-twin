# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 13: HTTP & REST APIs (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **HTTP & REST APIs** in Power Automate. You will practice connecting to external systems by configuring:
1. An **HTTP GET** request to pull data from a public API.
2. An **HTTP POST** request with a custom JSON body and headers to submit data.
3. Logical checks to validate HTTP status codes.

---

### Step 1: Set Up the Developer Sandbox Environment

The **HTTP** connector is a premium action. To follow this lab for free:
1. Go to `https://make.powerapps.com/` (or `https://make.powerautomate.com/`).
2. Log in with your M365 developer or sandbox credentials.
3. In the top-right corner toolbar, click the **Environment** dropdown.
4. If you have not done so, create or switch to a **Developer Environment** (e.g. `Trainee's Environment (Developer)`). Developer environments allow you to create and test flows containing premium actions (like HTTP) without purchasing a paid license.

---

### Step 2: Initialize the API Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal inside your Developer Environment.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `REST_API_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Add HTTP GET Request Action

Query a public API to fetch a mock article record.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **HTTP - HTTP** (represented by a green globe icon with the label "Premium").
   * *Note: Ensure you choose the standard HTTP card, NOT the "HTTP Webhook" card.*
3. Rename this action to: `GetMockArticle`.
4. Configure parameters:
   * **Method:** Select `GET` from the dropdown list.
   * **URI:** Type: `https://jsonplaceholder.typicode.com/posts/1`
5. Click the three dots (`...`) on `GetMockArticle` -> settings. Verify **Retry Policy** is set to Default. Click Done.

---

### Step 4: Add HTTP POST Request Action

Send a custom JSON body to create a mock record on the server.

1. Click **Add an action** below the GET card.
2. Search and select: **HTTP - HTTP** (Premium). Rename this action to: `SubmitPostData`.
3. Configure parameters:
   * **Method:** Select `POST`.
   * **URI:** Type: `https://jsonplaceholder.typicode.com/posts`
   * **Headers:** Enter the key-value pair:
     * Key (**Enter Key**): `Content-Type`
     * Value (**Enter Value**): `application/json`
   * **Body:** Click the text box. Paste this JSON payload:
     ```json
     {
       "title": "Topic 13 Testing",
       "body": "Power Automate HTTP POST integration succeeded.",
       "userId": 101
     }
     ```

---

### Step 5: Add Status Verification and Log Output

Parse the response and write the results to OneDrive.

1. Click **Add an action** below the POST card.
2. Search and select: **Condition - Control**.
3. **Configure Status Verification:**
   * **Choose a value (Left):** Click, select **Expression (fx)** tab -> enter the status key from the POST action:
     `outputs('SubmitPostData')?['statusCode']`
     Click **Add**.
   * **Operator:** Select **is equal to**.
   * **Choose a value (Right):** Type `201` *(The HTTP success code for a POST creation)*.
4. **Configure the True Branch (Yes):**
   * Click **Add an action** inside **If yes**.
   * Search and select: **Create file - OneDrive for Business**. Set parameters:
     * **Folder Path:** Select `/PowerAutomateWork` (or create a new logs folder).
     * **File Name:** `api_success_receipt.txt` (overwrite is enabled).
     * **File Content:** Type:
       ```text
       GET Response Code: [Select Expression fx -> outputs('GetMockArticle')?['statusCode']]
       GET Response Title: [Select Expression fx -> body('GetMockArticle')?['title']]
       
       POST Response Code: [Select Expression fx -> outputs('SubmitPostData')?['statusCode']]
       POST Created Record ID: [Select Expression fx -> body('SubmitPostData')?['id']]
       ```
5. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify REST API Mappings

Perform a manual run to test HTTP communication.

1. **Trigger the Run:**
   * Open `REST_API_Sandbox` -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
2. **Review Run Trace:**
   * Open the successful run trace.
   * Expand the **GetMockArticle** (GET) card. Confirm the status code displays `200` (OK) and the body returns the JSON object representing post 1.
   * Expand the **SubmitPostData** (POST) card. Confirm the status displays `201` (Created) and the outputs body returns the newly created record ID `101`.
   * Confirm the **Condition** evaluated to `True` (Yes).
3. **Verify File Output in OneDrive:**
   * Go to OneDrive and open `api_success_receipt.txt` inside `/PowerAutomateWork/`.
   * Confirm the text details match:
     ```text
     GET Response Code: 200
     GET Response Title: sunt aut facere repellat provident occaecati excepturi optio reprehenderit
     
     POST Response Code: 201
     POST Created Record ID: 101
     ```
   * *This confirms your HTTP requests successfully queried and posted data to REST API endpoints.*

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Premium license warning banner** | Workflow built in default workspace. | Switch environment to your free Power Apps Developer Environment in the top navbar. |
| **HTTP request returns 404 error** | Incorrect endpoint URL. | Verify the URL endpoint matches https://jsonplaceholder.typicode.com/posts/1. |
