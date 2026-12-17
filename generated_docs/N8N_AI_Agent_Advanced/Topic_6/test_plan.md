# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 6: Building Custom Tools via Workflow, Code, and API Nodes

This document outlines the test cases and validation criteria to verify that a trainee can successfully construct, define, and attach custom JavaScript and HTTP API tools to an n8n AI Agent.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance and configured LLM credentials.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 5 and has a blank canvas ready.
*   **Pre-requisites:**
    *   Active internet connection for external LLM and mock REST API queries.

---

### 2. Test Cases

Below is the list of test cases to verify the Custom Tools learning objectives.

#### Test Case 1: Verification of Multiple Connected Tools
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Confirm that the agent canvas allows mapping two custom tools simultaneously.
*   **Steps:**
    1. Drag and dock the `calculate_age_tool` Code sub-node to the Tools port of the AI Agent.
    2. Drag and dock the `fetch_profile_tool` HTTP sub-node to the same Tools port.
*   **Expected Result:** The canvas shows both tool nodes linked to the single parent agent node tools port block.
*   **Priority:** High

---

#### Test Case 2: Validation of JSON Schema Property Types
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`, `TR-001`
*   **Description:** Verify that parameter definitions restrict inputs to correct types (e.g. integer vs string).
*   **Steps:**
    1. Double-click the `fetch_profile_tool` node.
    2. Verify `customer_id` parameter type is set to **Integer** and required is checked.
    3. Run a test where the model tries to call the tool passing `customer_id: "abc"` (string).
*   **Expected Result:** n8n's validation intercept block rejects the execution or throws a type schema mismatch error before compiling the HTTP request.
*   **Priority:** High

---

#### Test Case 3: JavaScript Code Tool Execution
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-004`, `TR-002`
*   **Description:** Confirm that the JavaScript sandbox executes date maths accurately.
*   **Steps:**
    1. Open the Chat message preview pane.
    2. Input: `"My birthdate is 2000-01-01. Calculate my age."`
    3. Verify that the agent runs the `calculate_age_tool`.
    4. Calculate expected age: `Current Year - 2000` (adjusting for month/day).
*   **Expected Result:** The tool logs show the script returns the correct age value (e.g., `26 years old` if the current year is 2026).
*   **Priority:** High

---

#### Test Case 4: HTTP API Request Tool Handshake
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`, `TR-003`
*   **Description:** Verify that the API tool queries the mock endpoint and retrieves user details.
*   **Steps:**
    1. Open the Chat message preview pane.
    2. Input: `"Find the name of customer ID 1."`
    3. Open the execution history and view the `fetch_profile_tool` output.
*   **Expected Result:** The HTTP Request node outputs a clean string observation: `"Profile found: Name: Leanne Graham, Email: Sincere@april.biz, Company: Romaguera-Crona"`.
*   **Priority:** High

---

#### Test Case 5: Multi-Tool Sequence Reasoning
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Test the agent's ability to chain multiple tools sequentially in a single execution.
*   **Steps:**
    1. Open the Chat message preview pane.
    2. Input: `"Find my profile for customer ID 3, and calculate my age if my birthdate is 1980-05-15."`
    3. Click Send.
    4. View n8n execution history logs.
*   **Expected Result:**
    *   The agent performs a ReAct loop with at least 2 distinct action steps:
        *   Step 1: Calls `fetch_profile_tool` with `customer_id: 3`.
        *   Step 2: Calls `calculate_age_tool` with `birthdate: "1980-05-15"`.
    *   The final response summarizes the retrieved name, company, and calculated age accurately in a polite message.
*   **Priority:** High
