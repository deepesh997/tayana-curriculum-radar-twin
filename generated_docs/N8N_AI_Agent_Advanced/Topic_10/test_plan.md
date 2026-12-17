# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 10: Agent Orchestration, Alerting, and Human-in-the-Loop

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure safety limits, resume links, interactive web forms, and global exception alerts.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance with local tunnel enabled or cloud hosting (to verify external form postback).
*   **User Role:** Trainee / Employee developer account.
*   **Credentials Configured:** Active LLM connection profiles and Slack or Gmail credential integrations.
*   **Pre-requisites:** Completion of Topics 1-9.

---

### 2. Test Cases

Below is the list of test cases to verify the HITL and safety learning objectives.

#### Test Case 1: Node Timeout Safety Execution
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Confirm that the AI Agent node aborts execution if it exceeds the `15000ms` limit.
*   **Steps:**
    1. Temporarily insert a custom javascript code node inside the execution path that forces a sleep/delay of `20000ms`.
    2. Run the workflow.
*   **Expected Result:** The node execution terminates exactly at `15000ms` throwing an timeout error, instead of running to completion.
*   **Priority:** High

---

#### Test Case 2: Max Token Limit Enforcement
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify that the LLM model node limits generation output size.
*   **Steps:**
    1. Trigger the workflow with prompt: `"Write a 2000 word essay about artificial intelligence."`
    2. Check the output text length and token metadata.
*   **Expected Result:** The LLM cuts off generation early, and the `meta.tokens.completion_tokens` count is equal to or less than the `400` max tokens constraint.
*   **Priority:** High

---

#### Test Case 3: Webhook Wait State Pausing
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify that n8n correctly suspends execution at the Wait node.
*   **Steps:**
    1. Send a trigger request query.
    2. Open the n8n **Executions** tab.
    3. Look at the status of the current run.
*   **Expected Result:** The execution status is marked as `Waiting` (indicated by a orange clock or pause icon), and no memory leaks occur.
*   **Priority:** High

---

#### Test Case 4: Approval URL and Web Form Rendering
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-003`, `REQ-004`, `TR-001`
*   **Description:** Confirm the manager receives a functional, secure callback web link.
*   **Steps:**
    1. Capture the generated approval URL from Slack or execution logs.
    2. Paste it into an incognito browser window.
*   **Expected Result:** The browser displays a form containing a checkbox labeled `"Approve transaction?"` and a text box for comments.
*   **Priority:** High

---

#### Test Case 5: Branching Post-Resume Decision
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-001`, `REQ-003`
*   **Description:** Verify that checking approval routes execution to the correct branch.
*   **Steps:**
    1. **Test Run A (Approved):** Open the form, check the approval box, and submit. Confirm workflow completes the True branch.
    2. **Test Run B (Rejected):** Trigger again. Open the form, leave the box unchecked, add comment `"Out of budget"`, and submit. Confirm workflow completes the False branch.
*   **Expected Result:** Branch execution updates correctly based on the boolean state of `approved`.
*   **Priority:** High

---

#### Test Case 6: Global Error Alert Hooking
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-005`, `TR-002`
*   **Description:** Verify that the global error workflow captures failures and posts them to Slack.
*   **Steps:**
    1. Purposely break an LLM credential in `HITL_Safety_Agent`.
    2. Run the workflow and force a crash.
    3. Check the target Slack channel.
*   **Expected Result:** The `Global_Error_Handler` workflow is triggered instantly, posting the workflow name, execution ID, failed node name, and crash details.
*   **Priority:** High
