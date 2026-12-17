# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 18: DigitalOcean Integration (Cloud Droplet & Server Deployment)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register a DigitalOcean Account](#step-1-register-a-digitalocean-account)
*   [Step 2: Generate personal API Key Credentials](#step-2-generate-personal-api-key-credentials)
*   [Step 3: Verify API health (GET)](#step-3-verify-api-health-get)
*   [Step 4: Retrieve SSH Key Fingerprint](#step-4-retrieve-ssh-key-fingerprint)
*   [Step 5: Deploy Droplet via API (POST)](#step-5-deploy-droplet-via-api-post)
*   [Step 6: Map DNS A-Record to Public IP](#step-6-map-dns-a-record-to-public-ip)
*   [Step 7: Deploy Docker Compose & Nginx (SSH)](#step-7-deploy-docker-compose--nginx-ssh)
*   [Step 8: Generate Let's Encrypt SSL Certificates](#step-8-generate-lets-encrypt-ssl-certificates)
*   [Step 9: Configure DO Cloud Firewalls](#step-9-configure-do-cloud-firewalls)
*   [Step 10: End-to-End Server Validation](#step-10-end-to-end-server-validation)

---

This step-by-step guide walks you through setting up a DigitalOcean project, deploying an Ubuntu Droplet programmatically, mapping domains, configuring containers with Nginx reverse proxying, and securing the server.

---

### Step 1: Register a DigitalOcean Account
Create your cloud account:

1.  Open your browser and navigate to the [DigitalOcean Portal](https://www.digitalocean.com/).
2.  Sign up using Google or email. Add billing verification to activate resources.

---

### Step 2: Generate Personal API Key Credentials
Locate authorization keys to authenticate API calls:

1.  In the dashboard, click on **API** in the left sidebar menu under the Account settings.
2.  Under the **Personal Access Tokens** tab, click **Generate New Token**.
3.  Name it: `DevOps-Deploy-Token` and check both read and write scopes.
4.  Copy the token value (e.g. `dop_v1_abcd...`). Save it in a text file.

---

### Step 3: Verify API Health (GET)
Test API key validation using Postman or cURL:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.digitalocean.com/v2/account`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_DO_ACCESS_TOKEN>`
*   **Expected Response (200 OK):**
    ```json
    {
      "account": {
        "droplet_limit": 10,
        "email": "trainee@example.com",
        "status": "active"
      }
    }
    ```

---

### Step 4: Retrieve SSH Key Fingerprint
To deploy a Droplet securely, map your SSH public key ID:

1.  Under the **Settings** -> **Security** tab in the dashboard, add your SSH public key.
2.  Use the GET endpoint to retrieve the key's unique ID:
    *   Endpoint: `GET https://api.digitalocean.com/v2/account/keys`
    *   Expected response returns an array containing the key ID (e.g. `123456`). Copy this ID.

---

### Step 5: Deploy Droplet via API (POST)
Trigger the server deployment programmatically using Postman or cURL:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.digitalocean.com/v2/droplets`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_DO_ACCESS_TOKEN>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "name": "n8n-production-server",
      "region": "nyc3",
      "size": "s-1vcpu-1gb",
      "image": "ubuntu-24-04-lts",
      "ssh_keys": [ 123456 ],
      "user_data": "#!/bin/bash\napt-get update\napt-get install -y docker.io docker-compose\nsystemctl enable docker"
    }
    ```
*   **Expected Response (202 Accepted):**
    ```json
    {
      "droplet": {
        "id": 1082910,
        "name": "n8n-production-server",
        "status": "new",
        "networks": {}
      }
    }
    ```
    *Copy the `id` value. Wait 60 seconds, then query GET `https://api.digitalocean.com/v2/droplets/1082910` to retrieve the public IP address.*

---

### Step 6: Map DNS A-Record to Public IP
Point your domain to the new server:

1.  Log in to your domain registrar (GoDaddy, Namecheap, or Cloudflare).
2.  Navigate to the DNS records management tab.
3.  Add an **A-Record**:
    *   Host: `n8n`
    *   Value: Paste the Droplet public IP from Step 5.
    *   TTL: Set to minimum (e.g. 60 seconds).

---

### Step 7: Deploy Docker Compose & Nginx (SSH)
Connect to the server to configure the application:

1.  Open your terminal and SSH into the server: `ssh root@n8n.yourcompany.com` (using your SSH private key).
2.  Create a project directory: `mkdir -p /root/n8n-deploy && cd /root/n8n-deploy`.
3.  Create the `docker-compose.yml` file matching the schema in the Concept Guide, then start the containers:
    ```bash
    docker-compose up -d
    ```
4.  Install Nginx: `apt-get install -y nginx`.
5.  Configure Nginx to proxy traffic to n8n:
    *   Create a config file `/etc/nginx/sites-available/n8n` containing:
        ```nginx
        server {
            listen 80;
            server_name n8n.yourcompany.com;
            location / {
                proxy_pass http://localhost:5678;
                proxy_set_header Host $host;
            }
        }
        ```
    *   Enable the config: `ln -s /etc/nginx/sites-available/n8n /etc/nginx/sites-enabled/` and restart Nginx: `systemctl restart nginx`.

---

### Step 8: Generate Let's Encrypt SSL Certificates
Secure the connection with HTTPS:

1.  Install Certbot: `apt-get install -y certbot python3-certbot-nginx`.
2.  Run Certbot to fetch and apply the SSL certificate:
    ```bash
    certbot --nginx -d n8n.yourcompany.com --non-interactive --agree-tos --email trainee@example.com
    ```
3.  Nginx will automatically reload with the SSL configuration applied.

---

### Step 9: Configure DO Cloud Firewalls
Configure firewalls to block unauthorized access:

1.  In the DO dashboard, navigate to **Networking** -> **Firewalls**.
2.  Click **Create Firewall**. Name it: `Production-Firewall`.
3.  Configure the **Inbound Rules**:
    *   Allow SSH (Port 22) from your IP.
    *   Allow HTTP (Port 80) and HTTPS (Port 443) from all IPs.
    *   Ensure all other ports (like database port 5432) are blocked.
4.  Apply the firewall to your Droplet.

---

### Step 10: End-to-End Server Verification
1.  Open your web browser and navigate to `https://n8n.yourcompany.com`.
2.  Verify the browser displays the secure lock icon (valid SSL certificate).
3.  Set up the admin account credentials in the n8n setup wizard.
4.  Verify that n8n is active and saves workflows successfully to the database.
