# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 1: Create Your First Cloud Flow

This document details the test scenarios, test cases, and verification criteria used to evaluate a trainee's successful build and execution of the **MyFirstCloudFlow** automated cloud workflow.

---

### 1. Test Environment Setup & Preconditions

To execute these tests, verify the following configuration status:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **Authentication State:** User is signed into the M365 environment using a valid tenant account.
*   **Service Readiness:**
    *   Power Automate service is active (`make.powerautomate.com`).
    *   OneDrive for Business allocation exists and is accessible.
    *   Exchange Online (Outlook Mailbox) is provisioned and online.
*   *Reference:* [Microsoft 365 Environment Setup Guide](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Detailed Test Cases

#### Test Case 1: OneDrive Folder Structure Setup Verification
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-004`, `FR-005`
*   **Priority:** High
*   **Description:** Confirm that the trainee created the correct folder hierarchy on the cloud filesystem.
*   **Steps:**
    1.  Open a web browser and navigate to the M365 Portal: `https://portal.office.com/`.
    2.  Click on the **OneDrive** app.
    3.  In the "My files" directory, verify the existence of a folder named exactly `PowerAutomateWork`.
    4.  Click inside `PowerAutomateWork` and confirm a subfolder named exactly `Emails` is present.
    5.  Copy the path of the folder and confirm it matches `/PowerAutomateWork/Emails`.
*   **Expected Result:** The exact path `/PowerAutomateWork/Emails` exists on the user's OneDrive cloud storage.
*   **Post-Test Cleanup:** Leave folders in place for subsequent actions.

---

#### Test Case 2: Cloud Flow Initialization & Trigger Registration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-001`, `REQ-002`, `FR-001`, `FR-002`, `FR-003`
*   **Priority:** High
*   **Description:** Verify that the automated cloud flow has been successfully created with the correct trigger connector.
*   **Steps:**
    1.  Navigate to `https://make.powerautomate.com/`.
    2.  Click on **My flows** in the left sidebar menu.
    3.  Locate the flow named `MyFirstCloudFlow` and click on its name to load the details pane.
    4.  Verify that the connection statuses for Outlook and OneDrive show as `Connected`.
    5.  Click the **Edit** button in the top toolbar to load the design canvas.
    6.  Confirm the first block on the canvas is the **When a new email arrives (V3) - Office 365 Outlook** trigger.
*   **Expected Result:** The flow `MyFirstCloudFlow` exists, is in edit mode, and initiates via the Office 365 Outlook trigger.
*   *Reference:* [Create your first cloud flow reference](https://learn.microsoft.com/en-us/power-automate/get-started-flow).

---

#### Test Case 3: Trigger Subject Filter Verification
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `FR-004`
*   **Priority:** High
*   **Description:** Validate that the email trigger is filtered to run only on matching subject line headers.
*   **Steps:**
    1.  Inside the flow editor, click on the **When a new email arrives (V3)** trigger card to expand its options.
    2.  Locate the **Subject Filter** parameter input text field.
    3.  Verify the input matches the exact text: `[Automate-Test]`.
    4.  Confirm there are no accidental spaces or character omissions.
*   **Expected Result:** The trigger is restricted to execute only when an incoming email contains the subject text prefix `[Automate-Test]`.
*   *Reference:* [Office 365 Outlook Trigger parameters details](https://learn.microsoft.com/en-us/connectors/office365/#when-a-new-email-arrives-(v3)).

---

#### Test Case 4: OneDrive Create File Parameters & Expression Verification
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`, `REQ-006`, `REQ-007`, `REQ-008`, `TR-002`, `FR-006`, `FR-007`
*   **Priority:** High
*   **Description:** Verify that the Create File action targets the correct path, formats the filename uniquely using expressions, and maps incoming email dynamic data.
*   **Steps:**
    1.  In the designer canvas, locate and click the **Create file** action block (OneDrive for Business connector).
    2.  Verify the **Folder Path** is set to `/PowerAutomateWork/Emails`.
    3.  Click the **File Name** text box, hover over the parameter token, and verify the expression matches: `concat('email_', utcNow('yyyyMMdd-HHmmss'), '.txt')`.
    4.  Check the **File Content** text box. Verify that it contains labels (`From:`, `Subject:`, `Received:`, `Body Content:`) alongside the matching dynamic token placeholder blocks from the Outlook trigger.
*   **Expected Result:** The action is correctly configured to generate unique text files in the target directory, populated with sender, subject, date, and body metadata.
*   *Reference:* [OneDrive for Business Create File details](https://learn.microsoft.com/en-us/connectors/onedriveforbus/#create-file).

---

#### Test Case 5: Outlook Response Notification Setup Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-008`, `REQ-009`, `TR-003`, `FR-008`, `FR-009`
*   **Priority:** High
*   **Description:** Verify that the Send Email V2 action is configured to email confirmations to the sender.
*   **Steps:**
    1.  Inspect the **Send an email (V2)** action block (Office 365 Outlook connector) on the canvas.
    2.  Verify the **To** input box contains the dynamic token: `From` (linked to the trigger step).
    3.  Verify the **Subject** input box displays: `Re: ` followed by the dynamic token: `Subject`.
    4.  Verify the **Body** field contains the text body confirming successful logging in the folder `/PowerAutomateWork/Emails/`.
*   **Expected Result:** The action maps the original sender address dynamically and formats a structured HTML confirmation reply.
*   *Reference:* [Office 365 Outlook Send Email parameters reference](https://learn.microsoft.com/en-us/connectors/office365/#send-an-email-(v2)).

---

#### Test Case 6: Live End-to-End Execution Trace Verification
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-010`, `TR-001`, `FR-010`
*   **Priority:** High
*   **Description:** Execute the automated flow manually with a test email, auditing run traces and output artifacts.
*   **Steps:**
    1.  In the designer top toolbar, click **Test** -> select **Manually** -> click **Test** to enter waiting mode.
    2.  Open **Outlook Web Mail** (`outlook.office.com`).
    3.  Compose a new email addressed to **your own email address**.
    4.  Type the subject: `[Automate-Test] Live Test Run` (matching the prefix exactly).
    5.  In the email body, type: `This is a live lab test body. Please log details.` and click **Send**.
    6.  Return to the Power Automate tab and wait for the execution trace screen to load.
    7.  Confirm all execution cards display a green checkmark indicating a `Succeeded` status.
    8.  Open **OneDrive** at `/PowerAutomateWork/Emails/` and verify that a file named like `email_20260728-xxxxx.txt` exists. Open it and confirm its text matches the test email contents.
    9.  Open **Outlook Inbox** and verify you received the reply email: `Re: [Automate-Test] Live Test Run` containing the confirmation message.
*   **Expected Result:** The flow triggers immediately upon email arrival, runs without errors, creates a log file in OneDrive, and sends an Outlook confirmation reply.
*   *Reference:* [Monitor cloud flow runs](https://learn.microsoft.com/en-us/power-automate/monitor-workflows).

---

### 3. Traceability Reference
*   [Troubleshoot Cloud Flow Run Errors](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures)
*   [Office 365 Outlook Connector Reference](https://learn.microsoft.com/en-us/connectors/office365/)
