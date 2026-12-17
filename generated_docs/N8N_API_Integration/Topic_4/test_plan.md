# Test Plan: N8N Hands-On API Integration Course
## Topic 4: API Authentication and Security

This document outlines the test cases and validation criteria to verify that a trainee can configure reusable credentials, implement Basic Auth, set header-based API/Bearer keys, execute OAuth 2.0 authorization code handshakes, and deconstruct JSON Web Tokens (JWT).

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n editor workspace (local or cloud) and third-party developer consoles (e.g. GitHub or Spotify).
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** Topic 3 is completed. The trainee is logged into the n8n dashboard.
*   **Pre-requisites:**
    *   Trainee has registered a developer application on GitHub or a similar platform to retrieve OAuth Client credentials.

---

### 2. Test Cases

Below is the list of test cases to verify the API Authentication and Security learning objectives.

#### Test Case 1: Generic Basic Auth Credentials Setup
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`, `REQ-002`
*   **Description:** Create and save Basic Auth credentials in the credentials manager.
*   **Steps:**
    1. Navigate to n8n **Credentials** tab.
    2. Click **Add Credential** and choose **Basic Auth**.
    3. Input username `trainee_user` and password `secure_password_123`.
    4. Click **Save**.
*   **Expected Result:** The credentials encrypt and save successfully, appearing in the active credentials list.
*   **Priority:** High

---

#### Test Case 2: Test Basic Authentication Request
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `TR-002`
*   **Description:** Query a secure Basic Auth route and verify Base64 headers format.
*   **Steps:**
    1. Add an HTTP Request node connected to a Manual Trigger.
    2. Set URL to `https://postman-echo.com/basic-auth`.
    3. Select Generic Credential -> Basic Auth, and link the saved `trainee_user` credentials.
    4. Click **Test step**.
*   **Expected Result:** The node executes successfully, returning HTTP status `200 OK` and payload `"authenticated": true`.
*   **Priority:** High

---

#### Test Case 3: Header Token Authentication (Bearer Token)
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `REQ-004`
*   **Description:** Verify that Header Auth credentials transmit token parameters correctly.
*   **Steps:**
    1. Add another HTTP Request node set to GET.
    2. Set URL to `https://postman-echo.com/headers`.
    3. Set Authentication to Generic -> Header Auth. Create credential with Name `Authorization` and Value `Bearer my_secret_token_9988`.
    4. Click **Test step**.
*   **Expected Result:** The response payload echoes back request headers containing the key `"authorization": "Bearer my_secret_token_9988"`.
*   **Priority:** High

---

#### Test Case 4: OAuth 2.0 Client Handshake Verification
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Perform redirect code authorization swaps.
*   **Steps:**
    1. In n8n, select Predefined Credential -> **GitHub OAuth2**.
    2. Copy the displayed Redirect URL.
    3. Set this URL in your GitHub Developer app settings, then copy GitHub's Client ID and Secret back to n8n.
    4. Click **Connect** and authorize via the popup window.
*   **Expected Result:** The GitHub authentication panel closes and the credentials status changes to "Connected" in n8n.
*   **Priority:** High

---

#### Test Case 5: Decrypt and Inspect JWT Token Claims
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify that raw JWT structures decode into human-readable headers and payloads.
*   **Steps:**
    1. Copy a test JWT token string.
    2. Go to `https://jwt.io/` and paste the token.
    3. Inspect the JSON claims payload.
*   **Expected Result:** The JWT splits into Header, Payload, and Signature sections, displaying readable claims properties.
*   **Priority:** Medium

---

#### Test Case 6: Revoked Credentials Execution Failure
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-003`
*   **Description:** Verify that revoking access keys triggers node execution errors.
*   **Steps:**
    1. Delete or revoke the API token/credentials in the external provider's console.
    2. Execute the corresponding HTTP Request node in n8n.
*   **Expected Result:** The node execution fails, returning an HTTP `401 Unauthorized` status error.
*   **Priority:** Medium
