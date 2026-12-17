# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 17: Nodeshub.io Integration (No-Code Node Deployment)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_17/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a Nodeshub.io Account](#step-1-register-a-nodeshubio-account)
*   [Step 2: Extract Developer API Credentials](#step-2-extract-developer-api-credentials)
*   [Step 3: Verify API Health (GET)](#step-3-verify-api-health-get)
*   [Step 4: Trigger Node Deployment (POST)](#step-4-trigger-node-deployment-post)
*   [Step 5: Check Node Deployment Status (GET)](#step-5-check-node-deployment-status-get)
*   [Step 6: Configure Health Monitor Webhooks](#step-6-configure-health-monitor-webhooks)
*   [Step 7: Construct n8n Alerting Pipeline](#step-7-construct-n8n-alerting-pipeline)
*   [Step 8: End-to-End Run Verification](#step-8-end-to-end-run-verification)

---

This step-by-step guide walks you through setting up a Nodeshub.io account, programmatically deploying a node instance, monitoring health metrics, and configuring automated Slack alerts.

---

### Step 1: Register a Nodeshub.io Account
Create your account to access serverless deployment tools:

1.  Open your browser and navigate to the [Nodeshub.io Portal](https://nodeshub.io/).
2.  Sign up using email credentials.
3.  Log in to the dashboard.

---

### Step 2: Extract Developer API Credentials
Locate authorization keys:

1.  Navigate to **Settings** -> **Developer API Keys**.
2.  Click **Create New Token**.
3.  Name it: `Dev-Deploy-Token`.
4.  Copy the generated token and save it in a text file.

---

### Step 3: Verify API Health (GET)
Test API key validation using Postman or cURL:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.nodeshub.io/v1/account`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_NODESHUB_API_TOKEN>`
*   **Expected Response (200 OK):**
    ```json
    {
      "account_id": "acc_991823ab",
      "status": "active",
      "plan": "free-tier"
    }
    ```

---

### Step 4: Trigger Node Deployment (POST)
Trigger a node deployment programmatically using Postman or cURL:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.nodeshub.io/v1/nodes`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_NODESHUB_API_TOKEN>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "node_type": "ethereum-rpc",
      "region": "us-east",
      "plan": "developer"
    }
    ```
*   **cURL Example:**
    ```bash
    curl -X POST "https://api.nodeshub.io/v1/nodes" \
         -H "Authorization: Bearer <YOUR_NODESHUB_API_TOKEN>" \
         -H "Content-Type: application/json" \
         -d '{"node_type": "ethereum-rpc", "region": "us-east", "plan": "developer"}'
    ```
*   **Expected Response (201 Created):**
    ```json
    {
      "node_id": "node_992182ab",
      "status": "deploying",
      "region": "us-east"
    }
    ```
    *Copy the `node_id` for Step 5.*

---

### Step 5: Check Node Deployment Status (GET)
Query the node endpoint to check status and retrieve the connection URL:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.nodeshub.io/v1/nodes/<YOUR_NODE_ID>`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_NODESHUB_API_TOKEN>`
*   **Expected Response (200 OK):**
    ```json
    {
      "node_id": "node_992182ab",
      "status": "active",
      "connection_url": "https://eth-node.nodeshub.io/rpc/v1/acc_123",
      "sync_progress": "100%"
    }
    ```
    *Ensure `status` has transitioned from `deploying` to `active` before using the RPC connection URL.*

---

### Step 6: Configure Health Monitor Webhooks
Set up webhooks to trigger when node health metrics drop:

1.  In the Nodeshub dashboard, navigate to the **Webhooks** tab.
2.  Click **Add Webhook**.
3.  Set the event trigger to **Node Down** (`node.down`).
4.  Paste your n8n public Webhook URL.
5.  Save the webhook configuration.

---

### Step 7: Construct n8n Alerting Pipeline
Link webhook alerts to Slack:

1.  Add a **Webhook Node** listening for POST requests.
2.  Add an **IF Node** to evaluate the alert:
    *   Check: `{{ $json.event }}` is equal to `node.down`.
3.  If **True**: Add a **Slack Node** to notify the DevOps channel:
    `"🚨 Node Alert: Node {{ $json.node_id }} is DOWN. CPU: {{ $json.metrics.cpu_usage }}%."`
4.  Activate the n8n workflow.

---

### Step 8: End-to-End Run Verification
1.  Navigate to your Nodeshub dashboard and click **Stop** on your test node to simulate a node failure.
2.  Verify the webhook triggers the n8n workflow.
3.  Check the Slack channel: confirm the critical alert message is posted.
4.  Restart the node to return it to a healthy state.
