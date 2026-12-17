# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 12: Production Deployment, Monitoring, and Version Control (Step-by-Step Guide)

This step-by-step guide walks you through configuring SSH credentials for Git version control, setting up environment variables for multi-stage deployments, configuring system log pruning, and building a resource monitor workflow in n8n.

---

### Step 1: Connect Git Version Control Integration
To version control your workflows securely, you will connect your n8n workspace to a remote GitHub repository using SSH keys.

1.  Open the terminal on your local system (or n8n hosting server) and generate a secure SSH key pair:
    ```bash
    ssh-keygen -t ed25519 -b 4096 -C "n8n-deploy-key" -f ./n8n_git_ssh_key
    ```
2.  Open the public key file `./n8n_git_ssh_key.pub` and copy its entire contents.
3.  Go to your GitHub private workflows repository:
    *   Navigate to **Settings** -> **Deploy Keys** -> click **Add deploy key**.
    *   Paste the public key, title it `n8n-workspace`, check **Allow write access**, and click **Add key**.
4.  Open the n8n editor dashboard and go to **Settings** (bottom left) -> **Git Integration**:
    *   Toggle **Enable Git Integration** to `On`.
    *   **Repository URL:** Paste the SSH URL of your repository (e.g., `git@github.com:your-user/your-repo.git`).
    *   **Branch:** `main`
    *   **SSH Private Key:** Open the private key file `./n8n_git_ssh_key` in a text editor, copy its contents, and paste it into this field.
5.  Click **Connect and Sync**. n8n will establish a connection and sync your current active workflows database.

---

### Step 2: Decouple Credentials with Host Environment Variables
To keep your API keys secure and separate your staging and production environments, configure local environment variables.

1.  Access the server directory hosting your n8n container and open the `.env` file (create one if it does not exist):
    ```env
    # Host Environment configuration parameters
    CRM_API_ENDPOINT=https://sandbox.mycrm.com/api/v2
    CRM_SECRET_TOKEN=dev_sandbox_secret_token_123
    ```
2.  Restart your n8n instance to apply the changes (e.g. `docker compose down && docker compose up -d`).
3.  Open n8n and create a test workflow. Add an **HTTP Request** node:
    *   **URL:** `{{ $env.CRM_API_ENDPOINT }}/contacts`
    *   **Authentication:** Add a Header Parameter:
        *   **Name:** `Authorization`
        *   **Value:** `Bearer {{ $env.CRM_SECRET_TOKEN }}`
4.  Save and execute the node. n8n will read values dynamically from the host environment, keeping keys out of your workflow canvas configuration.

---

### Step 3: Configure Database Auto-Pruning Log Policies
Prevent hard drive exhaustion and database speed degradation by configuring n8n's background execution logs pruning engine.

1.  Open the host server's `.env` configuration file.
2.  Add the following server-level properties:
    ```env
    # Enable automatic log cleanup
    EXECUTIONS_DATA_PRUNE=true
    
    # Keep execution logs for a maximum of 72 hours (3 days)
    EXECUTIONS_DATA_MAX_AGE_OF_PROCESS_EVERY_X_HOURS=72
    
    # Force log pruning routine to run every 12 hours
    EXECUTIONS_DATA_PRUNE_TIMEOUT=3600
    ```
3.  Save the file and restart n8n.
4.  Check your n8n container logs to verify database pruning activation:
    *   `docker logs n8n-container-id | grep -i "prune"`

---

### Step 4: Build a Server Resource Monitor Workflow
Construct an automated alert monitor workflow that checks server API performance and metrics every hour.

1.  In n8n, click **Create new workflow**. Rename it to: `System_Resource_Monitor`.
2.  Add a **Schedule Trigger** node set to run every 1 Hour.
3.  Add an **HTTP Request** node:
    *   Rename to: `Get_Server_Metrics`.
    *   Set Method to `GET` and URL to the server's metrics endpoint: `http://localhost:5678/metrics`.
4.  Add an **IF** node after the metrics lookup:
    *   **Condition:** Check if response size or system performance flags (like timeouts) exceed thresholds:
        *   `Value 1:` `{{ $json.statusCode }}`
        *   `Operator:` `Not Equal` (Number)
        *   `Value 2:` `200`
5.  **True Branch (Alert Triggered):** Add a **Slack** (or Gmail) node to send an alert:
    ```text
    ⚠️ n8n Server Telemetry Alert ⚠️
    The monitoring system received a non-200 status code from the server metrics endpoint.
    - Status Code: {{ $json.statusCode }}
    Please inspect server memory and network connections immediately.
    ```
6.  Save and activate this workflow.

---

### Step 5: Execute Version Control Push
1.  Open any active workflow in the editor. Make a minor change (such as adding a comment description inside a node).
2.  Look at the left-hand menu sidebar. A new **Git** icon with a status badge will appear.
3.  Click the Git icon:
    *   Select the modified workflow.
    *   Type a Commit Message: `feat: map environment variables to CRM endpoint`.
    *   Click **Commit & Push**.
4.  Verify on GitHub that your files have successfully updated. Check the JSON contents to verify that credentials are safe, holding only reference keys.
