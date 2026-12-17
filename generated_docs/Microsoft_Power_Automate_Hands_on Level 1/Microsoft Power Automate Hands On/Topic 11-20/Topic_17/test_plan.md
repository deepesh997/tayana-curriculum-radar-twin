# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 17: Retry Policies

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 17 - Retry Policies |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Environment Type:** Switch your Power Automate portal to a **Developer Environment** sandbox to authorize the premium HTTP connector.
* **Target Directories:** OneDrive folder `/PowerAutomateWork/` is created.
* **Workflows Status:** The flow `Retry_Policies_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Settings Verification (Exponential Policy Setup)
* **Description:** Verify that the FetchEndpointData card settings compile with the correct retry limits.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `Retry_Policies_Sandbox` in edit mode.
  2. Click the three dots (`...`) on `FetchEndpointData` -> **Settings**.
  3. Inspect the Retry Policy settings.
* **Expected Result:**
  * Retry Policy dropdown displays **Exponential Interval**.
  * Count is `3`.
  * Minimum Interval is `PT10S`.
  * Maximum Interval is `PT1M`.

---

#### Test Case 2: Execution & Output Logging Verification
* **Description:** Verify that when the flow runs, the API is queried successfully and the outputs are logged in OneDrive.
* **Test Steps:**
  1. Trigger a manual run of `Retry_Policies_Sandbox`.
  2. Open the execution trace and check the status of `FetchEndpointData`.
  3. Go to OneDrive and locate `retry_audit.txt`.
* **Expected Result:**
  * The HTTP card displays a green checkmark.
  * The OneDrive file contains: `Response Code: 200` and the mock text body.

---

#### Test Case 3: Permanent Failure Bypass Audit
* **Description:** Verify that permanent errors (like HTTP 404) immediately fail the card, bypassing retry attempts.
* **Test Steps:**
  1. Open `Retry_Policies_Sandbox` in edit mode.
  2. In the `FetchEndpointData` URI field, append an invalid path: `https://jsonplaceholder.typicode.com/posts/2/invalidendpoint` *(Note: this URL will return a permanent HTTP 404 error)*.
  3. Save the flow and click **Test** -> manually trigger.
  4. Expand the run trace. Click on the failed `FetchEndpointData` card.
* **Expected Result:** The card fails immediately. Expand outputs and verify:
  * Status code: `404`
  * Retry Attempts count: `0` (or bypassed) because a 404 is a permanent error.
  * *Remember to restore the URI back to standard path and save.*
