# Test Plan: Tools Hands-On Course
## Topic 18: DigitalOcean Integration (Cloud Droplet & Server Deployment)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's DigitalOcean server deployment is correct, runs dockerized services, routes HTTPS traffic, and enforces firewall protections.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify API key credential checks.
*   **Test Case 2 (TC-002):** Verify Droplet provisioning speed and public IP assignments.
*   **Test Case 3 (TC-003):** Verify Cloud-Init package installation.
*   **Test Case 4 (TC-004):** Verify Docker Compose container services state (n8n & Postgres running).
*   **Test Case 5 (TC-005):** Verify Nginx reverse proxy routes.
*   **Test Case 6 (TC-006):** Verify Let's Encrypt SSL certificate validation.
*   **Test Case 7 (TC-007):** Verify Cloud Firewall port restrictions.
*   **Test Case 8 (TC-008):** Verify DB storage volume persistence.

---

### 2. Detailed Test Cases

#### TC-001: Connection Verification
*   **Description:** Validate that the Personal Access Token successfully accesses the account details.
*   **Preconditions:** API token generated.
*   **Execution Steps:**
    1. Send a GET request to `/v2/account` with token headers.
    2. Inspect response status.
*   **Expected Result:** Status is `200 OK` returning email and status "active".

#### TC-002: Droplet Provisioning Check
*   **Description:** Verify Droplets deploy programmatically.
*   **Preconditions:** SSH key registered in dashboard.
*   **Execution Steps:**
    1. Send a POST request to `/v2/droplets` passing VM specs and key IDs.
    2. Check response status.
*   **Expected Result:** Status is `202 Accepted` returning a droplet ID and status "new".

#### TC-003: Docker Services Check
*   **Description:** Verify containers start up successfully.
*   **Preconditions:** SSH connected.
*   **Execution Steps:**
    1. Run: `docker ps` on the command line.
    2. Verify status of the n8n and postgres containers.
*   **Expected Result:** Both containers show status `Up` with correct port mappings.

#### TC-004: SSL Verification Check
*   **Description:** Verify the SSL configuration is active and valid.
*   **Preconditions:** DNS propagated; Certbot runs completed.
*   **Execution Steps:**
    1. Navigate to the domain in your browser.
    2. Inspect certificate details.
*   **Expected Result:** The connection is secure (HTTPS) with a valid SSL certificate issued by Let's Encrypt.

#### TC-005: Cloud Firewall Check
*   **Description:** Verify the firewall blocks external access to restricted ports.
*   **Preconditions:** DO firewall active.
*   **Execution Steps:**
    1. Try to connect to the database from your local machine: `psql -h n8n.yourcompany.com -U postgres`.
    2. Inspect output error.
*   **Expected Result:** Connection fails/times out, confirming port 5432 is blocked.
