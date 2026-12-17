# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 12: Production Deployment, Monitoring, and Version Control

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure Git integration, local environment variables, automated database pruning, and telemetry alerts.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active self-hosted or cloud-provided n8n instance with terminal config access.
*   **User Role:** Trainee / Employee developer account.
*   **Credentials Configured:** Active GitHub repository access with deploy keys and a Slack webhook for alerting.
*   **Pre-requisites:** Completion of Topics 1-11.

---

### 2. Test Cases

Below is the list of test cases to verify the versioning, deployment, and monitoring learning objectives.

#### Test Case 1: Git Repository Handshake & Synchronization
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`, `TR-001`
*   **Description:** Verify that n8n connects to GitHub using the SSH private key deploy key pair.
*   **Steps:**
    1. Navigate to Settings -> Git Integration.
    2. Input credentials and repository URLs.
    3. Click Connect and Sync.
*   **Expected Result:** The connection is established successfully, and the status changes to `Connected`.
*   **Priority:** High

---

#### Test Case 2: Multi-Stage Environment Variable Resolution
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `TR-002`
*   **Description:** Confirm that n8n parses environment variables dynamically inside node parameters.
*   **Steps:**
    1. Define `CRM_API_ENDPOINT` inside the server `.env` file.
    2. Add an HTTP Request node referencing `{{ $env.CRM_API_ENDPOINT }}`.
    3. Execute the node.
*   **Expected Result:** n8n evaluates the expression at runtime, successfully contacting the correct address.
*   **Priority:** High

---

#### Test Case 3: Decoupled Credentials Git Commit Verification
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that git commits strip API keys and credential strings.
*   **Steps:**
    1. Commit and push a workflow containing active database credentials to GitHub.
    2. Open the committed JSON file on GitHub.
*   **Expected Result:** The credentials block contains only reference IDs (such as `id: "5"`), and no plain-text API keys or passwords are committed.
*   **Priority:** High

---

#### Test Case 4: Automated Database Log Pruning Activation
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`, `TR-003`
*   **Description:** Confirm that n8n server logs record automated execution pruning operations.
*   **Steps:**
    1. Set n8n logging mode to debug.
    2. Inspect server container startup logs.
*   **Expected Result:** Startup logs display message: `Pruning execution data: enabled` and detail Max Age boundaries.
*   **Priority:** High

---

#### Test Case 5: Resource Telemetry & Slack Alerts
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `TR-004`
*   **Description:** Verify that the resource monitor node catches exceptions and posts notifications.
*   **Steps:**
    1. Open `System_Resource_Monitor` workflow.
    2. Force the http request node to fetch an invalid endpoint (simulating server offline status).
    3. Run the workflow.
*   **Expected Result:** The execution enters the True branch of the IF node and sends a telemetry warning message to the Slack channel.
*   **Priority:** Medium
