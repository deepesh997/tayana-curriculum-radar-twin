> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/AISupportQueuePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 1: Real-Time AI Support & Knowledge Operations Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the AI Support & Knowledge Operations cloud flow.

---

### 1. Preconditions Checklist

Before executing validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `crd6a_knowledgebasearticle` is seeded with test guides (`Billing`, `Technical`, `Account`).
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/Support/SyncLogs/` is created in OneDrive for Business.
3.  **Dataverse Setup:**
    *   Entity `crd6a_supportticket` exists with `EmailBody` set to **Multiple Lines of Text**.
    *   Entity `crd6a_aisupportaudit` exists with columns `TicketID`, `SentimentScore`, `ClassificationCategory`, and `AuditStatus` Choice.
4.  **AI Builder Setup:** Active capacity trial enabled in the active sandbox environment.
5.  **State Variable & Catch Scope:**
    *   String variable `varDraftResponse` is initialized before the condition and populated in each branch.
    *   `Catch_Exception_Scope` has **"is successful" UNCHECKED** in Configure Run After.
6.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Billing KB Match | `crd6a_knowledgebasearticle` seeded. Outlook trigger active. | Send support email with subject matching filter. | Subject: `[Support] Billing dispute on invoice`<br>Body: `I was charged twice on my invoice. Please review my card billing.` | 1. Flow triggers.<br>2. AI Builder categorizes as `Billing` with `Negative` sentiment.<br>3. `SupportTicket` row created with status `New`.<br>4. OData queries Billing guide.<br>5. Variable `varDraftResponse` set to KB response.<br>6. Ticket row updated with status `Drafted` (using Record GUID).<br>7. `AISupportAudit` logs `Processed`.<br>8. Agent receives approval email.<br>9. `Catch_Exception_Scope` is SKIPPED (no error logged). | Pass / Fail |
| **TC-002** | Happy Path: Technical KB Match | `crd6a_knowledgebasearticle` seeded. Outlook trigger active. | Send support email with subject matching filter. | Subject: `[Support] Login error`<br>Body: `My password reset link does not work and throws errors.` | 1. AI Builder categorizes as `Technical` with `Negative` sentiment.<br>2. Dataverse OData queries Technical guide.<br>3. Variable `varDraftResponse` set to KB resolution text.<br>4. Ticket updated to `Drafted`.<br>5. Reviewer email delivered.<br>6. Catch Scope skipped. | Pass / Fail |
| **TC-003** | Boundary Path: KB Category Miss Fallback | Email category has no matching documentation. | Send support email with uncataloged inquiry. | Subject: `[Support] Layout request`<br>Body: `I want to suggest changing the layout of the user dashboard.` | 1. AI Builder classifies Category.<br>2. Dataverse KB query returns 0 rows.<br>3. Logic branches to `If no` Fallback path.<br>4. Variable `varDraftResponse` set to fallback text.<br>5. Ticket updated with status `Drafted`.<br>6. `AISupportAudit` logs `FallbackUsed`.<br>7. Reviewer receives email with fallback text.<br>8. Catch Scope skipped. | Pass / Fail |
| **TC-004** | Exception Handling: Runtime Catch Scope Execution | Deliberately disconnect Dataverse or simulate invalid input to force error. | Trigger flow with invalid condition or simulate connection failure. | N/A | 1. Downstream action fails or times out.<br>2. Flow switches to `Catch_Exception_Scope`.<br>3. Timestamped error line appended to `/PowerAutomateWork/Support/SyncLogs/support_failures.txt`. | Pass / Fail |

---

### 3. Required Test Scenarios

#### 3.1 Verification of Dataverse Support Ticket States
Open the Power Apps Maker Portal > Tables > `SupportTicket` and verify created records:

| Column Name | Logical Name | Expected Value (TC-001) | Notes |
| :--- | :--- | :--- | :--- |
| **TicketID** | `crd6a_ticketid` | `TCK-xxxxxxxx` | Generated 8-character GUID prefix |
| **CustomerEmail** | `crd6a_customeremail` | Sender Email | Sourced from `From` trigger token |
| **EmailSubject** | `crd6a_emailsubject` | `[Support] Billing dispute on invoice` | Sourced from trigger subject |
| **EmailBody** | `crd6a_emailbody` | Sourced from email text | Plain text stripped of HTML tags |
| **Category** | `crd6a_category` | `Billing` | Sourced from AI Builder text classification |
| **Sentiment** | `crd6a_sentiment` | `negative` | Sourced from AI Builder sentiment analysis |
| **DraftReply** | `crd6a_draftreply` | `Hi Customer, regarding your ticket...` | Sourced from `varDraftResponse` |
| **TicketStatus** | `crd6a_ticketstatus` | `Drafted` | Updated after draft composition |

#### 3.2 Verification of Reviewer Email Notifications
1.  Open Outlook and navigate to the reviewer mailbox (`To` address in `SendDraftForApproval`).
2.  Verify that review request emails exist containing:
    *   Correct Ticket ID matching the Dataverse record.
    *   Predicted Sentiment (`negative`) and Category (`Billing`).
    *   Drafted response text incorporating the knowledge guide details (or fallback text).
    *   Confirm no syntax errors or blank draft sections appear.

#### 3.3 Verification of Dataverse Audit Rows (`crd6a_aisupportaudit`)
1.  Open the Power Apps Maker Portal > Tables > `AISupportAudit`.
2.  Verify that audit entries exist with:
    *   **TicketID:** Matches `TicketID` from `GenerateTicketID`.
    *   **SentimentScore:** `negative` (or `positive`/`neutral`).
    *   **ClassificationCategory:** `Billing` (or `Technical`/`Account`).
    *   **AuditStatus:** `Processed` for KB match (TC-001/002) and `FallbackUsed` for unmatched categories (TC-003).

#### 3.4 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/Support/SyncLogs/`.
2.  Open file `support_failures.txt`.
3.  **Confirm Rule:** On successful runs (TC-001, TC-002, TC-003), `support_failures.txt` must **NOT** receive any new entries.
4.  Verify that only intentional failure runs (TC-004) append a timestamped crash entry.

#### 3.5 Compiler Flow Checker Verification
1.  Open the Power Automate flow designer.
2.  Click the **Flow Checker** icon.
3.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
