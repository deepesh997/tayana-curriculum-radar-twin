# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Build a Custom REST API Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Level 2 - Topic 9 - Build a Custom REST API Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Test Objectives

This test plan verifies that the **Custom REST API Integration Workflow** meets all functional and non-functional requirements. Tests confirm that the flow correctly:
*   Polls the API on a scheduled trigger.
*   Passes the API Key from the Environment Variable to the HTTP request header.
*   Parses JSON response data into typed tokens.
*   Inserts all records into the SharePoint `APIRecords` list.
*   Retries on transient failure and logs failures on persistent errors.
*   Sends appropriate success and failure notifications.

---

### 3. Preconditions

Before executing any test case, verify the following setup is complete:

| # | Precondition | Expected State |
| :--- | :--- | :--- |
| 1 | OneDrive folder `/PowerAutomateWork/APILogs/` created | Folder exists; no files inside |
| 2 | SharePoint list `APIRecords` created with required columns | List exists with 5 columns: Title, PostTitle, Body, UserID, SyncTime |
| 3 | Environment Variable `env_APIKey` created (Secret type) | Variable visible in Solutions → Environment Variables |
| 4 | Flow `Custom REST API Integration` saved without errors | Flow appears in **My flows** with no designer errors |
| 5 | M365 account has Power Automate Premium license enabled | HTTP connector available (no premium upsell prompt) |

---

### 4. Test Cases

---

#### TC-001: Verify Recurrence Trigger Configuration

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-001 |
| **Requirement** | FR-001 |
| **Test Type** | Configuration Verification |
| **Objective** | Confirm the Recurrence trigger is set to fire every 1 hour |

**Steps:**
1.  Open the flow in the designer.
2.  Click on the **Recurrence** trigger card.
3.  Inspect the **Interval** and **Frequency** fields.

**Expected Result:** `Interval = 1`, `Frequency = Hour`.

---

#### TC-002: Verify API Key Loaded from Environment Variable

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-002 |
| **Requirement** | FR-002 |
| **Test Type** | Security Verification |
| **Objective** | Confirm the API Key references the Environment Variable and is not hardcoded |

**Steps:**
1.  Open the flow in the designer.
2.  Click on the `Init APIKey Variable` action.
3.  Inspect the **Value** field.
4.  Also click on the `GET Posts from API` HTTP action.
5.  Inspect the `x-api-key` header value.

**Expected Result:**
*   The variable value field shows `parameters('env_APIKey')` (not a literal string).
*   The header value shows the dynamic content reference to `APIKey` variable.
*   In run history, the header value is masked as `***`.

---

#### TC-003: Verify Successful HTTP GET Request

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-003 |
| **Requirement** | FR-003 |
| **Test Type** | Functional Test |
| **Objective** | Confirm the HTTP action connects to the API and receives a 200 response |

**Steps:**
1.  In the flow, click **Test → Manually → Run flow**.
2.  After the run completes, open the **run history** and click on the latest run.
3.  Expand the `GET Posts from API` action.

**Expected Result:**
*   Status code: `200`.
*   Body output: A JSON array with 100 post objects.
*   Duration: Less than 10 seconds.

---

#### TC-004: Verify Retry Policy Configuration

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-004 |
| **Requirement** | FR-004 |
| **Test Type** | Configuration Verification |
| **Objective** | Confirm the HTTP action retry policy is set to Fixed Interval, 3 retries, 60-second interval |

**Steps:**
1.  Open the flow in the designer.
2.  Click on the `GET Posts from API` HTTP action.
3.  Click `...` (three-dot menu) → **Settings**.
4.  Inspect the **Retry Policy** section.

**Expected Result:** `Type = Fixed interval`, `Count = 3`, `Interval = PT60S`.

---

#### TC-005: Verify Parse JSON Action Schema

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-005 |
| **Requirement** | FR-005 |
| **Test Type** | Functional Test |
| **Objective** | Confirm Parse JSON generates tokens for all required fields |

**Steps:**
1.  Open the flow in the designer.
2.  Click on the `Parse API Response` action.
3.  Click inside any downstream action (e.g., `Insert Post to SharePoint`) in the Dynamic Content pane.
4.  Check for the presence of the following tokens from `Parse API Response`: `userId`, `id`, `title`, `body`.

**Expected Result:** All four tokens (`userId`, `id`, `title`, `body`) are visible in the dynamic content picker under `Parse API Response`.

---

#### TC-006: Verify SharePoint Records Inserted

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-006 |
| **Requirement** | FR-006, FR-007 |
| **Test Type** | End-to-End Functional Test |
| **Objective** | Confirm all 100 API records are inserted into the SharePoint APIRecords list |

**Steps:**
1.  Open SharePoint → navigate to the `APIRecords` list.
2.  Before the test run, note the current item count (should be 0 for a fresh list).
3.  Manually trigger the flow via **Test → Manually**.
4.  After the run completes, refresh the `APIRecords` list.

**Expected Result:**
*   100 new items are present in the list.
*   Each item has values populated for: `Title` (Post ID), `PostTitle`, `Body`, `UserID`, `SyncTime`.
*   `SyncTime` reflects the current UTC timestamp.

---

#### TC-007: Verify Success Notification Email

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-007 |
| **Requirement** | FR-010 |
| **Test Type** | Functional Test |
| **Objective** | Confirm a summary email is sent after a successful API sync run |

**Steps:**
1.  Trigger the flow manually.
2.  After the run completes successfully, check the configured email inbox.

**Expected Result:**
*   Email received with subject: `API Sync Completed - Posts Inserted Successfully`.
*   Email body includes the API endpoint and a run timestamp.
*   Email is received within 1 minute of the flow completing.

---

#### TC-008: Verify Error Detection via Configure Run-After

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-008 |
| **Requirement** | FR-008 |
| **Test Type** | Configuration Verification |
| **Objective** | Confirm the Condition action is configured to run after HTTP failure/timeout |

**Steps:**
1.  Open the flow in the designer.
2.  Click on the `Check HTTP Error Code` Condition action.
3.  Click `...` → **Configure run-after**.

**Expected Result:**
*   `is successful` is **unchecked**.
*   `has failed` is **checked**.
*   `has timed out` is **checked**.

---

#### TC-009: Verify Error Log Written on API Failure

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-009 |
| **Requirement** | FR-009 |
| **Test Type** | Negative / Exception Test |
| **Objective** | Confirm the flow writes to the error log file when the API call fails |

**Steps:**
1.  Temporarily change the HTTP URI in the `GET Posts from API` action to an invalid URL (e.g., `https://jsonplaceholder.typicode.com/invalid-endpoint`).
2.  Save the flow and run it manually via **Test → Manually**.
3.  After the run, open OneDrive → `/PowerAutomateWork/APILogs/api_errors.txt`.

**Expected Result:**
*   The flow run shows the HTTP action as **Failed**.
*   The `Check HTTP Error Code` Condition triggers (via configure run-after).
*   The file `api_errors.txt` contains a new entry with: timestamp, HTTP status code (e.g., `404`), endpoint, and error message body.
4.  Restore the correct URI after the test.

---

#### TC-010: Verify Failure Notification Email on API Error

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-010 |
| **Requirement** | FR-008, FR-009 |
| **Test Type** | Negative / Exception Test |
| **Objective** | Confirm a failure alert email is sent when the API call fails |

**Steps:**
1.  Use the same invalid URI setup from TC-009.
2.  Trigger the flow manually.
3.  After the run, check the email inbox.

**Expected Result:**
*   Email received with subject: `API Sync Failed - Action Required`.
*   Email body contains the HTTP status code and a reference to the log file path.
4.  Restore the correct URI after the test.

---

### 5. Test Execution Summary

| Test ID | Requirement | Test Type | Expected Outcome |
| :--- | :--- | :--- | :--- |
| TC-001 | FR-001 | Config Verification | Recurrence: 1 Hour |
| TC-002 | FR-002 | Security Verification | API Key from Environment Variable; masked in run history |
| TC-003 | FR-003 | Functional | HTTP 200 response; 100-record JSON array returned |
| TC-004 | FR-004 | Config Verification | Retry: Fixed, 3 retries, PT60S |
| TC-005 | FR-005 | Functional | Parse JSON tokens: userId, id, title, body |
| TC-006 | FR-006, FR-007 | End-to-End | 100 SharePoint items inserted with all columns populated |
| TC-007 | FR-010 | Functional | Success email received with correct subject and body |
| TC-008 | FR-008 | Config Verification | Run-after: has failed + has timed out checked |
| TC-009 | FR-009 | Negative | Error log entry written to api_errors.txt |
| TC-010 | FR-008, FR-009 | Negative | Failure email received with status code and log path |

---

### 6. References
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure Retry Policy for HTTP Action](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures#configure-retry-policy)
*   [Environment Variables in Power Platform](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [SharePoint Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
