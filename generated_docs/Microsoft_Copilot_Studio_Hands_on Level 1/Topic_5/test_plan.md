# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 5: Leave Request & HR Assistant with Adaptive Cards

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 5 - Leave Request & HR Assistant with Adaptive Cards |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Ensure prior to testing:
* The Power Automate flow `HR_Leave_Approval_Flow` is turned **On**.
* Microsoft Teams Approvals service is active in the tenant.
* Test account has permissions to act as both requester and manager for simulation.
* Copilot Studio topic `Submit Leave Request` is active.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-05-01: Date/Time Entity Extraction Accuracy
* **Description:** Verify the system entity recognizes natural language date expressions and converts them to ISO date values.
* **Test Steps:**
  1. Open Test canvas.
  2. Type: `I need to book vacation leave`.
  3. When asked for start date, enter: `next Friday`.
  4. When asked for end date, enter: `next Tuesday`.
* **Expected Result:**
  * The copilot extracts the correct upcoming calendar dates without syntax errors.
  * The variables inspector reflects the parsed date objects.

---

#### Test Case TC-05-02: Negative Test: Date Validation Enforcement
* **Description:** Verify the bot halts execution and warns the user when the end date is earlier than the start date.
* **Test Steps:**
  1. Start the leave booking topic.
  2. Enter Start Date: `December 25, 2026`.
  3. Enter End Date: `December 20, 2026` (5 days earlier).
* **Expected Result:**
  * The condition branch triggers the error route.
  * The copilot displays: *"⚠️ Error: Your leave end date cannot be earlier than your start date..."*
  * The flow is NOT called, preventing false approvals.

---

#### Test Case TC-05-03: Dynamic Adaptive Card UI Rendering
* **Description:** Verify the Adaptive Card schema renders visually with properly formatted FactSet entries.
* **Test Steps:**
  1. Complete valid date entries (e.g. Nov 10 to Nov 14).
  2. Enter manager email: `manager@contoso.com`.
  3. Inspect the chat message pane.
* **Expected Result:**
  * The card renders as an enclosed container with an accent header (*🌴 Leave Request Summary*).
  * The FactSet displays all four entries matching the user's responses.
  * No `${Topic.varName}` raw tokens leak into the UI.

---

#### Test Case TC-05-04: Full Approval Path Execution (Teams)
* **Description:** Verify an approval submitted in Teams returns `Approve` to the copilot thread.
* **Test Steps:**
  1. Click `Submit to Manager`.
  2. Open Microsoft Teams -> click **Approvals** app.
  3. Locate the pending card -> click **Approve** -> enter comment: `Approved. Have fun!`.
  4. Return to the copilot chat.
* **Expected Result:**
  * Copilot resumes and prints:
    *"🎉 Great news! Your manager has APPROVED your leave request. Manager Comments: Approved. Have fun!"*

---

#### Test Case TC-05-05: Rejection Path & Comment Feedback
* **Description:** Verify a rejection decision returns appropriate feedback.
* **Test Steps:**
  1. Submit another leave request.
  2. In Teams Approvals, click **Reject** -> enter comment: `Critical sprint deadline that week, please reschedule.`.
* **Expected Result:**
  * Copilot resumes and outputs:
    *"❌ Your manager was unable to approve this leave request. Manager Notes: Critical sprint deadline that week, please reschedule."*
