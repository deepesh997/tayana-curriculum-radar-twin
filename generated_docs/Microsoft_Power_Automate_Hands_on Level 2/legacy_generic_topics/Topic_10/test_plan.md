# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 10: Build a Parent–Child Flow Architecture

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Level 2 - Topic 10 - Build a Parent–Child Flow Architecture |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Test Objectives

This test plan verifies that the **Parent–Child Flow Architecture** meets all functional and non-functional requirements. Tests confirm that:
*   All five flows reside inside the correct Solution and are discoverable.
*   Each Child Flow correctly accepts inputs, executes its logic, and returns typed outputs.
*   Parent Flows correctly invoke Child Flows, pass parameters, and consume outputs.
*   Conditional branching in the onboarding flow responds correctly to validation results.
*   Errors in Child Flows propagate and surface in Parent Flow run history.

---

### 3. Preconditions

| # | Precondition | Expected State |
| :--- | :--- | :--- |
| 1 | SharePoint list `WorkflowLogs` created with all required columns | List exists with: Title, EventDetails, EventType, TriggeredBy, EventTime |
| 2 | Power Platform Solution `HRAutomationSolution` created | Solution visible in Power Automate → Solutions |
| 3 | All five flows created inside `HRAutomationSolution` | All five flows visible within the solution |
| 4 | M365 account has Power Automate Premium license | Run a Child Flow action is available (no upsell prompt) |
| 5 | All flows saved without designer errors | No red error indicators on any action card |

---

### 4. Test Cases

---

#### TC-001: Verify All Flows Exist in Solution

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-001 |
| **Requirement** | FR-001 |
| **Test Type** | Configuration Verification |
| **Objective** | Confirm all five flows are inside `HRAutomationSolution` |

**Steps:**
1.  Open Power Automate → **Solutions** → open `HRAutomationSolution`.
2.  Click **Cloud flows** in the left filter panel.
3.  Inspect the list of flows.

**Expected Result:** Five flows visible: `CF_SendNotification`, `CF_LogToSharePoint`, `CF_ValidateEmployeeData`, `PF_NewEmployeeOnboarding`, `PF_EmployeeExitProcess`.

---

#### TC-002: Verify CF_SendNotification Inputs and Output

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-002 |
| **Requirement** | FR-002, FR-003, FR-004 |
| **Test Type** | Child Flow Unit Test |
| **Objective** | Confirm CF_SendNotification sends an email and returns `NotificationStatus = Sent` |

**Steps:**
1.  Open `CF_SendNotification` in the designer.
2.  Click **Test → Manually → Run flow**.
3.  Enter inputs:
    *   `RecipientEmail`: Your M365 email address.
    *   `MessageBody`: `This is a test notification from CF_SendNotification.`
4.  Click **Run flow** and wait for completion.
5.  Check the run history output and your email inbox.

**Expected Result:**
*   Flow status: **Succeeded**.
*   `Respond to a Power App or flow` output: `NotificationStatus = Sent`.
*   Email received in inbox with the subject `Automated Notification from HR Workflows` and the test message body.

---

#### TC-003: Verify CF_LogToSharePoint Inputs and Output

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-003 |
| **Requirement** | FR-005, FR-006, FR-007 |
| **Test Type** | Child Flow Unit Test |
| **Objective** | Confirm CF_LogToSharePoint creates a SharePoint item and returns the item ID |

**Steps:**
1.  Open `CF_LogToSharePoint` in the designer.
2.  Click **Test → Manually → Run flow**.
3.  Enter inputs:
    *   `EventTitle`: `Test Log Entry`
    *   `EventDetails`: `Testing the logging child flow.`
    *   `EventType`: `General`
4.  Click **Run flow** and wait for completion.
5.  Open SharePoint → `WorkflowLogs` list.

**Expected Result:**
*   Flow status: **Succeeded**.
*   `Respond to a Power App or flow` output: `LogItemID` = a positive integer (the SharePoint item ID).
*   New item visible in `WorkflowLogs` with correct Title, EventDetails, EventType, and EventTime fields populated.

---

#### TC-004: Verify CF_ValidateEmployeeData — Valid Input

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-004 |
| **Requirement** | FR-008, FR-009, FR-010 |
| **Test Type** | Child Flow Unit Test (Positive) |
| **Objective** | Confirm the validation child flow returns `IsValid = true` for correct employee data |

**Steps:**
1.  Open `CF_ValidateEmployeeData` in the designer.
2.  Click **Test → Manually → Run flow**.
3.  Enter inputs:
    *   `EmployeeName`: `John Smith`
    *   `EmployeeEmail`: `john.smith@company.com`
4.  Click **Run flow** and wait for completion.

**Expected Result:**
*   Flow status: **Succeeded**.
*   Output: `IsValid = true`, `ValidationMessage = Employee data is valid.`

---

#### TC-005: Verify CF_ValidateEmployeeData — Invalid Input (Empty Name)

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-005 |
| **Requirement** | FR-008, FR-009, FR-010 |
| **Test Type** | Child Flow Unit Test (Negative) |
| **Objective** | Confirm the validation child flow returns `IsValid = false` when the name is empty |

**Steps:**
1.  Open `CF_ValidateEmployeeData` in the designer.
2.  Click **Test → Manually → Run flow**.
3.  Enter inputs:
    *   `EmployeeName`: *(leave blank — press space then delete to submit empty)*
    *   `EmployeeEmail`: `invalid-email`
4.  Click **Run flow** and wait for completion.

**Expected Result:**
*   Flow status: **Succeeded**.
*   Output: `IsValid = false`, `ValidationMessage = Validation failed: Name is empty or Email format is invalid.`

---

#### TC-006: Verify PF_NewEmployeeOnboarding — Valid Employee Data (Happy Path)

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-006 |
| **Requirement** | FR-011 |
| **Test Type** | Parent Flow End-to-End Test (Positive) |
| **Objective** | Confirm the onboarding parent flow successfully invokes all three child flows |

**Steps:**
1.  Open `PF_NewEmployeeOnboarding` in the designer.
2.  Click **Test → Manually → Run flow**.
3.  Enter inputs:
    *   `EmployeeName`: `Alice Johnson`
    *   `EmployeeEmail`: `alice.johnson@company.com`
    *   `ManagerEmail`: Your M365 email address.
4.  Click **Run flow** and wait for completion.
5.  Open the run history details.
6.  Check SharePoint `WorkflowLogs` list and your email inbox.

**Expected Result:**
*   Flow status: **Succeeded**.
*   Run history shows: `Validate Employee Data` → **Succeeded**, `Check If Data Is Valid` → **Yes branch executed**, `Log Onboarding Event` → **Succeeded**, `Notify Manager` → **Succeeded**.
*   New `Onboarding` entry visible in `WorkflowLogs` with the employee's name in the Title.
*   Manager notification email received with the employee name and log item ID in the body.

---

#### TC-007: Verify PF_NewEmployeeOnboarding — Invalid Employee Data

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-007 |
| **Requirement** | FR-011 |
| **Test Type** | Parent Flow End-to-End Test (Negative) |
| **Objective** | Confirm the onboarding flow returns a validation error and skips logging/notification when data is invalid |

**Steps:**
1.  Open `PF_NewEmployeeOnboarding` and test manually.
2.  Enter inputs:
    *   `EmployeeName`: *(empty)*
    *   `EmployeeEmail`: `not-an-email`
    *   `ManagerEmail`: Your M365 email.
3.  Click **Run flow**.

**Expected Result:**
*   Flow status: **Succeeded** (the flow handled the invalid path gracefully).
*   Run history shows: `Validate Employee Data` → **Succeeded**, `Check If Data Is Valid` → **No branch executed**, `Return Validation Failure` → **Succeeded**.
*   No new items in `WorkflowLogs`.
*   No email notification sent.

---

#### TC-008: Verify PF_EmployeeExitProcess End-to-End

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-008 |
| **Requirement** | FR-012 |
| **Test Type** | Parent Flow End-to-End Test |
| **Objective** | Confirm the exit parent flow logs the exit event and notifies the HR admin |

**Steps:**
1.  Open `PF_EmployeeExitProcess` and test manually.
2.  Enter inputs:
    *   `EmployeeName`: `Bob Williams`
    *   `EmployeeEmail`: `bob.williams@company.com`
    *   `HRAdminEmail`: Your M365 email.
3.  Click **Run flow**.

**Expected Result:**
*   Flow status: **Succeeded**.
*   Run history shows: `Log Exit Event` → **Succeeded**, `Notify HR Admin` → **Succeeded**.
*   New `Exit` entry in `WorkflowLogs` with Bob Williams' name in the Title.
*   HR admin notification email received with the log item ID in the body.

---

#### TC-009: Verify Child Flow Reuse Across Parent Flows

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-009 |
| **Requirement** | NFR-001 |
| **Test Type** | Architecture Verification |
| **Objective** | Confirm both parent flows use the same child flows without duplicated logic |

**Steps:**
1.  Open `PF_NewEmployeeOnboarding` in the designer.
2.  Click on the `Log Onboarding Event` action → inspect the **Flow** field.
3.  Click on the `Notify Manager` action → inspect the **Flow** field.
4.  Open `PF_EmployeeExitProcess` in the designer.
5.  Click on the `Log Exit Event` action → inspect the **Flow** field.
6.  Click on the `Notify HR Admin` action → inspect the **Flow** field.

**Expected Result:**
*   `Log Onboarding Event` and `Log Exit Event` both reference `CF_LogToSharePoint`.
*   `Notify Manager` and `Notify HR Admin` both reference `CF_SendNotification`.
*   No duplicate action logic exists inside the parent flows — all notification and logging logic is delegated to child flows.

---

#### TC-010: Verify Error Propagation from Child Flow to Parent Flow

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-010 |
| **Requirement** | FR-013 |
| **Test Type** | Error / Exception Test |
| **Objective** | Confirm a Child Flow failure causes the Parent Flow run to reflect a failure |

**Steps:**
1.  Temporarily open `CF_LogToSharePoint` in the designer.
2.  Change the **List Name** in the SharePoint Create item action to a non-existent list name: `InvalidListXYZ`.
3.  Save the child flow.
4.  Open `PF_NewEmployeeOnboarding` and test manually with valid inputs.
5.  After the run, inspect the run history of `PF_NewEmployeeOnboarding`.

**Expected Result:**
*   `PF_NewEmployeeOnboarding` run status: **Failed**.
*   The `Log Onboarding Event` action (which invokes `CF_LogToSharePoint`) is marked as **Failed** in the run history.
*   The error message references the SharePoint list not found error, surfaced from the child flow.
6.  Restore the correct list name in `CF_LogToSharePoint` after the test.

---

### 5. Test Execution Summary

| Test ID | Requirement | Test Type | Expected Outcome |
| :--- | :--- | :--- | :--- |
| TC-001 | FR-001 | Config Verification | All 5 flows visible inside `HRAutomationSolution` |
| TC-002 | FR-002 – FR-004 | Child Flow Unit Test | Email sent; `NotificationStatus = Sent` returned |
| TC-003 | FR-005 – FR-007 | Child Flow Unit Test | SharePoint item created; `LogItemID` returned |
| TC-004 | FR-008 – FR-010 | Child Flow Unit Test (Positive) | `IsValid = true`, `ValidationMessage = valid` |
| TC-005 | FR-008 – FR-010 | Child Flow Unit Test (Negative) | `IsValid = false`, failure message returned |
| TC-006 | FR-011 | Parent Flow E2E (Positive) | All 3 child calls succeed; log + email verified |
| TC-007 | FR-011 | Parent Flow E2E (Negative) | No branch; no log or email; validation message returned |
| TC-008 | FR-012 | Parent Flow E2E | Exit log created; HR admin email received |
| TC-009 | NFR-001 | Architecture Verification | Both parent flows call the same child flows |
| TC-010 | FR-013 | Exception Test | Child failure surfaces as parent flow failure |

---

### 6. References
*   [Run a Child Flow – Power Automate Documentation](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [Respond to a Power App or flow action](https://learn.microsoft.com/en-us/power-automate/flow-run-actions#respond-to-a-power-app-or-flow)
*   [Power Platform Solutions Overview](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [SharePoint Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
