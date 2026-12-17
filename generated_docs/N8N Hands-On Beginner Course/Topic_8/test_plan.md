# Test Plan: N8N Hands-On Beginner Course
## Topic 8: Webhook Trigger

This document outlines the test cases and validation criteria to verify that a trainee can successfully use n8n to configure a Webhook Trigger node to receive external POST requests and capture and process incoming JSON body attributes.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 8 Webhook Trigger Workflow` loaded, consisting of:
    *   Webhook (Trigger) -> Edit Fields (Process Webhook Data).
*   **Testing Tool:** Command Prompt (cmd) or terminal with `curl` installed, or a similar HTTP client tool.

---

### 2. Test Cases

Below is the list of test cases to verify the Webhook Trigger learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`, `REQ-006`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 8 Webhook Trigger Workflow` and save.
*   **Expected Result:** The workflow is saved in the database under the correct name.
*   **Priority:** High

---

#### Test Case 2: Webhook Node Parameter Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the Webhook trigger node is configured with the correct method and path parameters.
*   **Steps:**
    1. Open the configuration of the Webhook Trigger node.
    2. Check the **HTTP Method** parameter.
    3. Check the **Path** parameter.
*   **Expected Result:**
    *   HTTP Method is set to `POST`.
    *   Path is set to `contact-form`.
*   **Priority:** High

---

#### Test Case 3: Test vs. Production URL Check
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify the trainee understands the distinction between Webhook Test and Production URLs.
*   **Steps:**
    1. Open the Webhook node configuration.
    2. Click on the **Test URL** tab and copy the URL. Notice that the path contains `/webhook-test/contact-form`.
    3. Click on the **Production URL** tab and copy the URL. Notice that the path contains `/webhook/contact-form`.
*   **Expected Result:** The trainee correctly uses the **Test URL** for the hands-on exercise and understands that the **Production URL** requires workflow activation.
*   **Priority:** High

---

#### Test Case 4: Webhook Active Listening & Test Event Ingestion
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`, `REQ-006`
*   **Description:** Verify that the Webhook node can be put into active listening mode and successfully receives a mock JSON body payload.
*   **Steps:**
    1. Click the **Listen for test event** button inside the Webhook node configuration panel (starts a 120-second active listener).
    2. From a terminal/command client, send a POST request with a JSON body to the copied Test URL:
       ```bash
       curl -X POST "[YOUR_TEST_WEBHOOK_URL]" -H "Content-Type: application/json" -d "{\"name\": \"Alice Smith\", \"email\": \"alice@example.com\", \"message\": \"Hello from webhook!\"}"
       ```
    3. Verify the Webhook configuration panel displays the received body parameters.
*   **Expected Result:** 
    *   The listening dialog closes on request receipt.
    *   The Webhook output contains:
      ```json
      "body": {
        "name": "Alice Smith",
        "email": "alice@example.com",
        "message": "Hello from webhook!"
      }
      ```
*   **Priority:** High

---

#### Test Case 5: Process Webhook Data Node Configuration
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-004`, `REQ-005`
*   **Description:** Verify that the downstream Edit Fields node maps the webhook body parameters and filters out metadata.
*   **Steps:**
    1. Open the configuration of the `Process Webhook Data` (Edit Fields) node.
    2. Check that **Include Other Input Fields** is set to **Disabled / Off**.
    3. Check the parameters under **Fields to Set**.
*   **Expected Result:**
    *   Three String fields are defined:
        *   `customerName` value expression: `{{ $json.body.name }}`
        *   `customerEmail` value expression: `{{ $json.body.email }}`
        *   `customerMessage` value expression: `{{ $json.body.message }}`
    *   Include Other Input Fields toggle is disabled.
*   **Priority:** High

---

#### Test Case 6: End-to-End Execution & Output Schema Check
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`, `REQ-006`
*   **Description:** Verify that a complete workflow test run generates the correct flat JSON schema without webhook wrapper details.
*   **Steps:**
    1. Click **Listen for test event** (or **Test workflow** if the webhook has cached test data).
    2. Send the test JSON cURL payload to the Test URL again if prompted.
    3. Double-click the `Process Webhook Data` node and view the output JSON panel.
*   **Expected Result:**
    *   All nodes are green.
    *   The output JSON displays exactly:
      ```json
      [
        {
          "customerName": "Alice Smith",
          "customerEmail": "alice@example.com",
          "customerMessage": "Hello from webhook!"
        }
      ]
      ```
    *   No HTTP headers, query parameters, or raw metadata exist in the final output.
*   **Priority:** High
