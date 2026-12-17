# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 11: Real-World Use Case: Autonomous Support & Lead Gen Agent

This document outlines the test cases and validation criteria to verify that a trainee can successfully construct, secure, optimize, and run a production-ready Autonomous Support and Lead Generation Agent in n8n.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance with outbound API access.
*   **User Role:** Trainee / Employee developer account.
*   **Credentials Configured:** Secure OpenAI or Anthropic API credentials, mock Slack/SMTP credentials, and PostgreSQL connection profiles.
*   **Pre-requisites:** Completion of Topics 1-10. A REST API client (such as Postman or cURL) to trigger webhooks.

---

### 2. Test Cases

Below is the list of test cases to verify the Autonomous Agent learning objectives.

#### Test Case 1: Webhook Intake Verification
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify that the n8n Webhook Trigger node correctly receives incoming JSON payloads.
*   **Steps:**
    1. Activate the workflow in n8n.
    2. Send a POST request to the Webhook Test URL with body: `{"email": "test@lead.com", "message": "I want to buy a plan."}`.
*   **Expected Result:** The n8n canvas captures the payload, showing a green completion circle on the Webhook Trigger node.
*   **Priority:** High

---

#### Test Case 2: Parallel Context Fetching & Latency Check
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-007`, `TR-002`
*   **Description:** Verify that customer tier data and transaction history are queried concurrently.
*   **Steps:**
    1. Inspect the execution logs for `Get_Customer_Tier` and `Get_Recent_Transactions`.
    2. Confirm both nodes have identical starting timestamps (within a few milliseconds).
    3. Check the Merge node output to ensure the data combined correctly.
*   **Expected Result:** Nodes run in parallel and the Merge node combines their attributes before triggering the AI Agent.
*   **Priority:** Medium

---

#### Test Case 3: Autonomous Classification & Lead Insertion (Lead Route)
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`, `REQ-004`, `REQ-003`
*   **Description:** Confirm the agent classifies a sales inquiry as a lead and executes the DB tool.
*   **Steps:**
    1. Send a webhook payload: `{"email": "alex@enterprise.com", "message": "We have a budget of $5000 and want to buy your services."}`.
    2. Verify the execution path and tool calls.
*   **Expected Result:** The AI Agent node invokes `insert_lead_tool` with the correct JSON schema, inserting email, company, and budget into the leads database table.
*   **Priority:** High

---

#### Test Case 4: Support Route and Notification Escalation (Premium User)
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-002`, `REQ-005`
*   **Description:** Validate that a premium support ticket escalates to Slack when unresolved.
*   **Steps:**
    1. Seed the customer database so `vip@premium.com` is mapped as an `Enterprise` plan.
    2. Send webhook payload: `{"email": "vip@premium.com", "message": "My billing system crashed, help!"}`.
    3. Verify tool call outputs.
*   **Expected Result:** The AI Agent reads the premium status, tries to solve it, then invokes the `escalate_to_slack` tool, triggering a channel notification.
*   **Priority:** High

---

#### Test Case 5: Primary Database Down Failover Recovery
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`, `TR-003`
*   **Description:** Verify system reliability when the primary PostgreSQL database connection times out or fails.
*   **Steps:**
    1. Temporarily disable the PostgreSQL credentials or target an invalid IP.
    2. Trigger the webhook.
    3. Check the execution path.
*   **Expected Result:** The Postgres node triggers an error but does not abort the workflow. The `Assign_Fallback_Tier` node is activated, assigning the guest tier, and the agent responds to the user without crashing.
*   **Priority:** High

---

#### Test Case 6: Token Footprint Tracking & Logging
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `TR-005`
*   **Description:** Confirm that LLM execution costs are parsed and logged.
*   **Steps:**
    1. Execute any valid query.
    2. Check the output fields of the final Set node.
*   **Expected Result:** The fields `prompt_tokens`, `completion_tokens`, and `total_tokens` are populated with integer values from the model's metadata output.
*   **Priority:** Medium
