# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 13: HTTP & REST APIs

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 13 - HTTP & REST APIs |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Environment Type:** Switch your Power Automate portal to a **Developer Environment** sandbox to authorize the premium HTTP connector.
* **Target Directories:** OneDrive folder `/PowerAutomateWork/` is created.
* **Workflows Status:** The flow `REST_API_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: HTTP GET Request Verification
* **Description:** Verify that the GET action queries the mock endpoint successfully and returns a status of 200.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `REST_API_Sandbox`.
  2. Click **Test** -> select **Manually** -> click **Test** -> **Run flow**.
  3. Wait for execution to finish. Open the run trace.
  4. Expand the **GetMockArticle** card.
* **Expected Result:** The card displays a status of **Succeeded**. Inspect outputs:
  * HTTP status: `200`
  * Body payload contains key-value pair: `"id": 1`.

---

#### Test Case 2: HTTP POST Request Body Verification
* **Description:** Verify that the POST action successfully sends custom headers and a JSON body, returning status 201.
* **Test Steps:**
  1. Inspect the same run trace from Test Case 1.
  2. Expand the **SubmitPostData** card.
  3. Inspect raw inputs and raw outputs.
* **Expected Result:**
  * Inputs: Header contains `Content-Type: application/json` and Body matches the custom test JSON.
  * Outputs: Status code displays `201` (Created), and body contains a new post ID (`101`).

---

#### Test Case 3: Condition Status Validation
* **Description:** Verify that the condition successfully matches the 201 status code and routes execution to the file-writing action.
* **Test Steps:**
  1. Inspect the run trace.
  2. Expand the **Condition** card.
* **Expected Result:** The condition evaluates to `True` (Yes). The `Create file` action inside the Yes container has a green checkmark.

---

#### Test Case 4: Output File Validation in OneDrive
* **Description:** Verify the parsed API properties write correctly to the final text file.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/`.
  2. Locate and open the file `api_success_receipt.txt`.
  3. Verify the values.
* **Expected Result:** The file contents show:
  * GET Response Code: 200
  * GET Response Title: sunt aut facere repellat provident occaecati excepturi optio reprehenderit
  * POST Response Code: 201
  * POST Created Record ID: 101
